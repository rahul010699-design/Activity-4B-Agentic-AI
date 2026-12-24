import asyncio
import logging
import os
import time
from collections import defaultdict, deque
from threading import Lock

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

load_dotenv()

from app.agent import run_agent

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
logger = logging.getLogger("agent-api")

app = FastAPI(title="Secure Agentic AI API", version="1.0.0")
@app.middleware("http")
async def prevent_response_caching(request: Request, call_next):
    response = await call_next(request)

    response.headers["Cache-Control"] = (
        "no-store, no-cache, must-revalidate, private"
    )
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"

    return response
MAX_INPUT_CHARS = 2000
RATE_LIMIT_REQUESTS = 10
RATE_LIMIT_WINDOW_SECONDS = 60
_client_hits = defaultdict(deque)
_rate_lock = Lock()

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=MAX_INPUT_CHARS)

class ChatResponse(BaseModel):
    answer: str
    tool_calls: int
    latency_ms: int

def _check_rate_limit(client_id: str) -> bool:
    now = time.monotonic()
    with _rate_lock:
        hits = _client_hits[client_id]
        while hits and now - hits[0] > RATE_LIMIT_WINDOW_SECONDS:
            hits.popleft()
        if len(hits) >= RATE_LIMIT_REQUESTS:
            return False
        hits.append(now)
        return True

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest, request: Request):
    client_id = request.client.host if request.client else "unknown"
    if not _check_rate_limit(client_id):
        raise HTTPException(status_code=429, detail="Rate limit exceeded. Try again shortly.")

    started = time.perf_counter()
    try:
        result = await asyncio.wait_for(
            asyncio.to_thread(run_agent, payload.message),
            timeout=25.0,
        )
    except TimeoutError:
        logger.warning("agent_request_timeout")
        raise HTTPException(status_code=504, detail="Agent request timed out.")
    except RuntimeError as exc:
        # Do not log exception text; it may contain provider details.
        logger.error("agent_configuration_error")
        raise HTTPException(status_code=503, detail="Agent is not configured.") from exc
    except Exception as exc:
        logger.error("agent_request_failed type=%s", type(exc).__name__)
        raise HTTPException(status_code=502, detail="Agent request failed.") from exc

    latency_ms = int((time.perf_counter() - started) * 1000)
    logger.info(
        "agent_request_complete latency_ms=%d tool_calls=%d input_tokens=%d output_tokens=%d",
        latency_ms, result["tool_calls"], result["input_tokens"], result["output_tokens"],
    )
    return ChatResponse(
        answer=result["answer"],
        tool_calls=result["tool_calls"],
        latency_ms=latency_ms,
    )
