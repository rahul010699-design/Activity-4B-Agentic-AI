
# Stage 1: Build dependencies
FROM python:3.14-slim AS builder

WORKDIR /build

ENV VIRTUAL_ENV=/opt/venv
RUN python -m venv $VIRTUAL_ENV

ENV PATH="$VIRTUAL_ENV/bin:$PATH"

COPY requirements.txt .

# Pin pip and setuptools versions
RUN pip install --no-cache-dir --upgrade pip==26.3.1 setuptools==84.2.1 && \
    pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir --upgrade setuptools==84.2.1


# Stage 2: Production runtime
FROM python:3.14-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PATH="/opt/venv/bin:$PATH"

WORKDIR /app

# Copy installed dependencies from builder
COPY --from=builder /opt/venv /opt/venv

# Apply available security updates
RUN apt-get update && \
    apt-get upgrade -y && \
    rm -rf /var/lib/apt/lists/*

# Copy application source
COPY app/ ./app/
COPY docs/ ./docs/

# Remove stale embedded pip SBOM files
RUN rm -f /usr/local/lib/python3.14/site-packages/pip/_vendor/bom.cdx.json \
    /opt/venv/lib/python3.14/site-packages/pip/_vendor/bom.cdx.json

# Create an unprivileged user with a fixed numeric UID/GID
RUN groupadd --system --gid 10001 appgroup && \
    useradd --system --uid 10001 --gid 10001 --create-home appuser && \
    chown -R appuser:appgroup /app

USER 10001:10001

EXPOSE 8080

# Container health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health', timeout=3)"]

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
