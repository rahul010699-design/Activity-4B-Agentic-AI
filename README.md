
# Activity 4B - Secure Agentic AI Application

A security-focused Agentic AI application built using FastAPI, Groq API, and controlled function calling. The application provides a secure calculator and local-document lookup through an AI-powered tool-use agent.

## 1. Architecture

- FastAPI REST API
- Groq Chat Completions API
- GPT-OSS 120B model
- Function-calling agent
- Safe AST-based calculator
- Local-document lookup
- Input validation and rate limiting
- Prompt-injection protection
- Pytest automated testing with mocked model calls
- Multi-stage Docker build with non-root runtime
- Terraform infrastructure configuration
- GitHub Actions CI pipeline
- Render Docker deployment

## 2. Technology Stack

| Category | Technology |
|---|---|
| Backend | Python, FastAPI |
| AI Provider | Groq |
| AI Model | openai/gpt-oss-120b |
| Agent Framework | Custom tool-calling implementation |
| API Documentation | Swagger UI / OpenAPI |
| Validation | Pydantic |
| Testing | Pytest, pytest-cov |
| Code Quality | Ruff |
| Containerization | Docker |
| Security Scanning | Bandit, pip-audit, Gitleaks, Trivy, OWASP ZAP |
| Infrastructure | Terraform |
| CI/CD | GitHub Actions |
| Application Hosting | Render |

## 3. Project Structure

```text
Activity-4B-Agentic-AI/
│
├── app/
│   ├── __init__.py
│   ├── agent.py
│   ├── main.py
│   └── tools.py
│
├── tests/
│   ├── test_agent.py
│   ├── test_api.py
│   └── test_tools.py
│
├── docs/
│
├── security-reports/
│   ├── SECURITY-FINDINGS.md
│   ├── trivy-1.8.json
│   ├── zap-baseline-1.8.json
│   └── zap-baseline-1.8.html
│
├── submission-evidence/
│
├── terraform/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── .env.example
├── .gitignore
├── Dockerfile
├── README.md
└── requirements.txt
```

## 4. Local Setup (Windows PowerShell)

### Step 1: Clone the repository

```powershell
git clone https://github.com/rahul010699-design/Activity-4B-Agentic-AI.git

cd Activity-4B-Agentic-AI
```

### Step 2: Create a virtual environment

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```powershell
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create the environment file:

```powershell
Copy-Item .env.example .env
```

Configure your `.env` file:

```dotenv
GROQ_API_KEY=replace_with_your_own_key
GROQ_MODEL=openai/gpt-oss-120b
LOG_LEVEL=INFO
```

Obtain your API key from:

https://console.groq.com/keys

Never commit `.env` or expose API credentials in source code, screenshots, or logs.

## 5. Run the Application

Start the FastAPI application:

```powershell
uvicorn app.main:app --reload --port 8000
```

### Application endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Application health check |
| POST | `/chat` | Agentic AI chat endpoint |
| GET | `/docs` | Swagger API documentation |
| GET | `/openapi.json` | OpenAPI specification |

Local URLs:

- API: http://127.0.0.1:8000
- Health: http://127.0.0.1:8000/health
- Swagger: http://127.0.0.1:8000/docs

### Example chat request

```json
{
  "message": "What is 125 multiplied by 8? Use the calculator tool."
}
```

Example successful response format:

```json
{
  "answer": "125 multiplied by 8 is 1000.",
  "tool_calls": 1,
  "latency_ms": 1200
}
```

The example illustrates the response format; a successful live Groq request must be verified separately.

## 6. Agentic AI Implementation

The application uses the Groq Chat Completions API with function calling.

### Available tools

**1. Calculator**

- Evaluates basic arithmetic expressions.
- Uses safe AST-based expression evaluation.
- Does not execute arbitrary Python code.

**2. Local Document Lookup**

- Searches the application's local knowledge document.
- Returns relevant information to the agent.
- Restricts access to the provided document lookup tool.

### Agent execution flow

1. User submits a message through `/chat`.
2. FastAPI validates the input.
3. The agent sends the request to Groq.
4. The model determines whether a tool is required.
5. The application executes the permitted local tool.
6. Tool results are returned to the model.
7. The model generates the final response.
8. FastAPI returns the answer and execution metadata.

The agent has a maximum of four tool-use rounds.

## 7. Security Guardrails

The application includes the following security controls:

- Maximum input length: 2,000 characters.
- Groq client timeout: 20 seconds.
- API request timeout: 25 seconds.
- Maximum agent tool-use rounds: 4.
- Rate limit: 10 requests per 60 seconds per client.
- Safe AST-based calculator.
- Restricted tool execution.
- Invalid tool argument handling.
- Prompt-injection protection.
- Environment-based API key management.
- Exception logging that avoids exposing sensitive provider messages.
- Response-cache prevention headers.
- Non-root Docker runtime.

The rate limiter is process-local. Production multi-instance deployment requires a shared rate-limiting store.

## 8. Automated Testing

Run the complete test suite:

```powershell
python -m pytest --cov=app --cov-report=term-missing --cov-report=html
```

### Latest local verification after Groq migration

| Test component | Result |
|---|---:|
| Agent tests | 17 passed |
| API tests | 5 passed |
| Tool tests | 5 passed |
| Total tests | 27 passed |
| Overall coverage | 93% |

### Coverage details

| Module | Coverage |
|---|---:|
| app/agent.py | 96% |
| app/main.py | 92% |
| app/tools.py | 89% |
| Overall | 93% |

### Ruff code quality

Run:

```powershell
python -m ruff check app tests
```

Latest result:

```text
All checks passed!
```

The automated tests use mocked Groq responses. They validate application behavior and tool execution without consuming live API requests.

A successful live Groq API request is still required for end-to-end verification.

## 9. Docker

The application uses a multi-stage Docker build.

The runtime container:

- Uses Python Alpine base image.
- Installs application dependencies.
- Applies available Alpine security updates.
- Runs under non-root UID/GID `10001:10001`.
- Exposes application port `8080`.
- Includes a Docker health check.

### Build Docker image

```powershell
docker build --pull -t activity-4b-agent:groq .
```

### Run Docker container

```powershell
docker run -d `
  --name activity-4b-agent-groq `
  -p 8086:8080 `
  --env-file .env `
  activity-4b-agent:groq
```

### Check container health

```powershell
docker ps
```

Test:

```powershell
Invoke-RestMethod http://127.0.0.1:8086/health
```

Expected:

```json
{
  "status": "ok"
}
```

## 10. Security Validation

Security tools used:

- Ruff - Python code quality.
- Bandit - Python security analysis.
- pip-audit - Python dependency vulnerability scanning.
- Gitleaks - Secret detection.
- Hadolint - Dockerfile linting.
- Trivy - Container vulnerability scanning.
- OWASP ZAP - Web application baseline scanning.

### Previously recorded Docker image 1.8 results

These results apply to the previously scanned image, before the Groq migration. They must not be interpreted as a fresh scan of the updated Groq image.

**Trivy image 1.8:**

- HIGH vulnerabilities: 0
- CRITICAL vulnerabilities: 0

**OWASP ZAP baseline image 1.8:**

- Passive checks passed: 67
- New failures: 0
- In-progress failures: 0
- Documented warning categories: 1

The documented warning was Non-Storable Content [10049], associated with the application's cache-prevention headers.

See:

`security-reports/SECURITY-FINDINGS.md`

A fresh Docker build and security scan are required after the Groq migration.

## 11. Terraform Infrastructure

Terraform configuration is maintained in the `terraform/` directory.

Configured infrastructure resources:

- Artifact Registry repository.
- Secret Manager secret.
- Dedicated runtime service account.
- Least-privilege secret access IAM binding.
- Cloud Run service.
- Resource limits and maximum instance count.

### Terraform validation

```powershell
cd terraform

terraform init -backend=false

terraform fmt -check -recursive

terraform validate
```

Terraform formatting and validation were previously completed successfully.

GCP resource provisioning has not been completed.

## 12. GitHub Actions CI/CD

Workflow:

`.github/workflows/ci-cd.yml`

Repository:

https://github.com/rahul010699-design/Activity-4B-Agentic-AI

The CI workflow includes:

1. Python setup and dependency installation.
2. Ruff code quality checks.
3. Pytest with an 85% coverage threshold.
4. Bandit security scan.
5. pip-audit dependency scan.
6. Gitleaks secret detection.
7. Hadolint Dockerfile validation.
8. Terraform formatting.
9. Terraform initialization and validation.
10. Docker image build.
11. Trivy HIGH/CRITICAL vulnerability gate.
12. Test and security report artifact upload.

The previously recorded successful GitHub Actions run #7 corresponds to commit `f1993c0`, before the Groq migration.

The new Groq migration changes must be committed and pushed to trigger and verify a new CI run.

Render Auto-Deploy is configured to deploy after CI checks pass.

## 13. Alternative Deployment — Render

The application has an existing Render Docker web-service deployment.

### Deployment configuration

| Configuration | Value |
|---|---|
| Hosting provider | Render |
| Runtime | Docker |
| Repository | Activity-4B-Agentic-AI |
| Branch | main |
| Region | Singapore |
| Instance | Free tier |
| Application port | 8080 |
| Health check | `/health` |
| Auto-Deploy | After CI Checks Pass |

### Render environment variables

Configure these variables in the Render dashboard:

```text
GROQ_API_KEY=your_private_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
PORT=8080
```

Do not commit API keys to GitHub.

### Public application

Swagger documentation:

https://activity-4b-agentic-ai.onrender.com/docs

Health endpoint:

https://activity-4b-agentic-ai.onrender.com/health

### Verified deployment status

The earlier Anthropic-based deployment was successfully launched on Render.

Verified:

- Render service reached Live status.
- Docker application started successfully.
- Public Swagger documentation was accessible.
- `/health` returned HTTP 200.

The previous Anthropic `/chat` request returned HTTP 502 because the Anthropic API integration was not working.

The Groq migration has subsequently passed 27 local automated tests with 93% coverage and Ruff checks.

**The updated Groq application still requires a successful GitHub CI run, Render redeployment, and live `/chat` verification.**

Render hosting is an alternative deployment platform and does not replace the required GCP Cloud Run deployment.

Note: The Render Free instance can sleep after inactivity and may take time to respond to the first request.

## 14. GCP Cloud Deployment Status

Terraform configuration is prepared, but GCP resources have not been provisioned.

The configured GCP project is:

`activity-4a-secure-ml-ci-cd`

Deployment remains pending restoration of an eligible active Google Cloud Billing account.

Pending tasks:

- Create or obtain an active Cloud Billing account.
- Link the project to the active billing account.
- Provision Artifact Registry.
- Configure Secret Manager.
- Create the runtime service account and IAM permissions.
- Provision Cloud Run.
- Deploy the Docker image.
- Run live health and chat tests.
- Configure monitoring.
- Configure budget alerts.

No successful GCP deployment is claimed.

## 15. Security Evidence

Security reports are maintained in `security-reports/`.

### Previously recorded image 1.8 evidence

- `trivy-1.8.json` - Trivy image security report.
- `zap-baseline-1.8.json` - OWASP ZAP JSON report.
- `zap-baseline-1.8.html` - OWASP ZAP HTML report.

### Historical image reports

- `trivy-1.4.json`
- `trivy-1.5.json`
- `trivy-1.6.json`
- `zap-baseline-1.7.json`
- `zap-baseline-1.7.html`
- `trivy-python-1.4.json`

### Additional security reports

- `bandit-report.txt`
- `pip-audit-report.json`
- `gitleaks-report.json`
- `SECURITY-FINDINGS.md`

### Submission screenshots

The `submission-evidence/` directory contains previously captured evidence for:

1. GitHub Actions success.
2. Pytest coverage.
3. Docker health.
4. Trivy security scan.
5. OWASP ZAP baseline scan.

New evidence must be captured for the Groq migration and successful live deployment.

## 16. Current Project Status

### Completed

- FastAPI Agentic AI application.
- Groq API integration implementation.
- Calculator function-calling implementation.
- Local-document lookup implementation.
- Security guardrails.
- Automated tests: 27 passed.
- Test coverage: 93%.
- Ruff checks: passed.
- Previous Docker security validation.
- Terraform formatting and validation.
- Previous GitHub Actions CI/CD success.
- Initial Render deployment.
- Public Swagger documentation.
- Public health endpoint.

### Remaining

- Commit and push Groq migration changes.
- Verify the new GitHub Actions workflow run.
- Build and security-scan the updated Docker image.
- Redeploy the updated application on Render.
- Verify a live Groq API request.
- Verify calculator function calling on the deployed application.
- Verify document lookup on the deployed application.
- Update the final security reports.
- Capture updated deployment evidence.
- Complete GCP Cloud Run deployment when billing is restored.

---

**Project:** Activity 4B - Secure Agentic AI Application

**Backend:** FastAPI

**AI Provider:** Groq

**Model:** openai/gpt-oss-120b

**Deployment:** Render (alternative hosting)

**CI/CD:** GitHub Actions

**Infrastructure:** Docker and Terraform
