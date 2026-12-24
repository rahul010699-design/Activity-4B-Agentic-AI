

# Activity 4B - Secure Agentic AI Application



A security-focused Agentic AI application built using FastAPI and Anthropic tool use.



\## 1. Architecture



- FastAPI REST API

- Anthropic Messages API and tool-use agent

- Safe AST-based calculator

- Local-document lookup

- Pytest with mocked model calls

- Multi-stage Docker build with non-root runtime

- Terraform infrastructure configuration

- GitHub Actions CI pipeline



\## 2. Project Structure



- `app/` - Application source code

- `tests/` - Automated tests

- `docs/` - Local knowledge documents

- `security-reports/` - Security scan evidence

- `terraform/` - Infrastructure configuration

- `.github/workflows/` - CI pipeline

- `Dockerfile` - Container configuration

- `requirements.txt` - Python dependencies



\## 3. Local Setup (Windows CMD)



Create and activate the environment:



```cmd

python -m venv venv

venv\\Scripts\\activate

```



Install dependencies:



```cmd

python -m pip install --upgrade pip

pip install -r requirements.txt

```



Create environment file:



```cmd

copy .env.example .env

```



Add your own Anthropic API key to `.env`. Never commit credentials.



\## 4. Run Application



```cmd

uvicorn app.main:app --reload --port 8000

```



Health endpoint:



`http://127.0.0.1:8000/health`



API documentation:



`http://127.0.0.1:8000/docs`



Example chat request:



```cmd

curl -X POST http://127.0.0.1:8000/chat -H "Content-Type: application/json" -d "{\\"message\\":\\"What is 125 \* 8?\\"}"

```



\## 5. Security Guardrails



- Maximum input length: 2,000 characters.

- Anthropic client timeout: 20 seconds.

- API request timeout: 25 seconds.

- Maximum agent tool-use rounds: 4.

- Rate limit: 10 requests per 60 seconds per client.

- Safe AST-based calculator.

- Restricted tool execution.

- Logs record latency, token usage and tool-call counts without full user messages or credentials.



The rate limiter is process-local. Production multi-instance deployment requires a shared store.



\## 6. Automated Testing



Run:



```cmd

python -m pytest --cov=app --cov-report=term-missing --cov-report=html

```



Latest locally verified results:



- 26 tests passed.

- Total coverage: 93%.

- Agent-specific tests: 16 passed.

- Prompt-injection test cases included.

- Model calls mocked during testing.



Ruff:



```cmd

python -m ruff check app tests

```



\## 7. Docker



Build:



```cmd

docker build --pull -t activity-4b-agent:1.8 .

```



Run:



```cmd

docker run -d --name activity-4b-agent-demo -p 8085:8080 activity-4b-agent:1.8

```



Health check:



```cmd

curl http://127.0.0.1:8085/health

```



The image uses a multi-stage build and non-root runtime UID/GID `10001:10001`.



\## 8. Security Validation



Tools used:



- Ruff - Code linting

- Bandit - Python security analysis

- pip-audit - Dependency vulnerability scanning

- Gitleaks - Secret detection

- Hadolint - Dockerfile linting

- Trivy - Container vulnerability scanning



Latest recorded results:



- Bandit: No findings at configured severity.

- pip-audit: No known dependency vulnerabilities.

- Gitleaks: No detected secrets.

- Hadolint: Passed.

- Trivy Python dependency scan: 0 HIGH/CRITICAL findings.

- Trivy image 1.8: 0 HIGH and 0 CRITICAL findings.
- OWASP ZAP baseline image 1.8: 67 passive checks passed, 0 failures, and 1 documented warning category.



Image 1.8 uses the Alpine base image. The configured Trivy scan found zero HIGH and CRITICAL vulnerabilities. The OWASP ZAP baseline scan recorded zero failures and one documented Non-Storable Content warning category. Historical scan reports are retained in security-reports/.



See `security-reports/SECURITY-FINDINGS.md`.



\## 9. Terraform Infrastructure



Terraform configuration is available in `terraform/`.



Configured resources:



- Artifact Registry repository.

- Secret Manager secret.

- Dedicated runtime service account.

- Least-privilege secret access IAM binding.

- Cloud Run service with resource limits and maximum instance count.



Local validation:



```cmd

cd terraform

terraform init -backend=false

terraform fmt -check -recursive

terraform validate

```



Terraform formatting and validation have passed locally.



\## 10. GitHub Actions CI Pipeline



Workflow: `.github/workflows/ci-cd.yml`



Configured checks:



- Ruff

- Pytest with 85% coverage threshold

- Bandit

- pip-audit

- Gitleaks

- Hadolint

- Terraform formatting and validation

- Docker build

- Trivy HIGH/CRITICAL vulnerability gate

- Test and security report artifacts



GitHub Actions run #4 completed successfully. The latest local application and security-report changes still need to be committed and pushed for a new CI run.



\## 11. Cloud Deployment Status



Terraform configuration is prepared, but GCP resources have not been provisioned.



Deployment is pending restoration of an eligible active Google Cloud Billing account.



Pending cloud tasks:



- Artifact Registry provisioning.

- Secret Manager runtime integration.

- Cloud Run deployment.

- Live cloud smoke tests.

- Monitoring dashboard.

- Cloud Billing budget alert.



No successful cloud deployment is claimed.



\## 12. Security Evidence



Reports are maintained in `security-reports/`:



- `bandit-report.txt`

- `pip-audit-report.json`

- `gitleaks-report.json`

- `trivy-1.4.json` - Historical image 1.4 scan.
- `trivy-1.5.json` - Historical image 1.5 scan.
- 	rivy-1.8.json - Current image 1.8 scan.
- zap-baseline-1.8.json - OWASP ZAP JSON report.
- zap-baseline-1.8.html - OWASP ZAP HTML report.
- 	rivy-1.6.json - Historical image 1.6 scan.

- `trivy-python-1.4.json`

- `SECURITY-FINDINGS.md`



Review unresolved HIGH vulnerabilities before production release.



\## 13. Project Status



The application, automated tests, Docker build, security analysis and Terraform local validation are completed.



The previous GitHub Actions run succeeded. Verification of the latest revision, cloud provisioning, deployment, monitoring and final submission evidence remain pending.
