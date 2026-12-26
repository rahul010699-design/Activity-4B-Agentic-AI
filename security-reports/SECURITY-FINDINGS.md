
# Activity 4B - Docker Security Scan Findings

**Last migration review:** 26 December 2026

**Previously scanned image:** `activity-4b-agent:1.8`

**Current AI provider:** Groq

**Current model:** `openai/gpt-oss-120b`

**Security scanners:** Trivy 0.77.0 and OWASP ZAP Baseline

## 1. Previous Docker Image Security Scan - 1.8

**Base image:** `python:3.14.11-alpine`

**Report:** `trivy-1.8.json`

Recorded results:

- HIGH vulnerabilities: 0
- CRITICAL vulnerabilities: 0

The Trivy vulnerability scan found no HIGH or CRITICAL vulnerabilities in the scanned Alpine OS packages and Python dependencies.

**Result: PASS**

Important: Image 1.8 was scanned before the Groq migration. Its results do not establish the security status of a newly built Groq application image.

A fresh Docker build and Trivy scan are required after migration.

## 2. Previous OWASP ZAP Baseline Scan - 1.8

**Target:** `http://host.docker.internal:8084`

**Reports:**
- `zap-baseline-1.8.json`
- `zap-baseline-1.8.html`

Recorded results:

- Passive checks passed: 67
- New failures: 0
- In-progress failures: 0
- New warning categories: 1

### Warning: Non-Storable Content [10049]

- Risk: Informational (Medium)
- Instances: 2
- Affected URLs:
  - `/` - HTTP 404
  - `/robots.txt` - HTTP 404

The application sends:

`Cache-Control: no-store, no-cache, must-revalidate, private`

ZAP identifies these responses as non-storable.

This behavior is consistent with the application's response-cache prevention policy. The warning is documented rather than suppressed.

The ZAP spider also reported that the root URL returned HTTP 404 instead of the expected HTTP 200.

**Result: PASS - 0 failures, with 1 documented warning category.**

Important: This scan was performed before the Groq migration. A fresh baseline scan should be performed against the updated application image.

## 3. Historical Image Security Findings

### Image 1.7

The application was updated with response-cache prevention headers.

The ZAP baseline scan identified the Non-Storable Content warning on three URLs, including the root, robots.txt, and sitemap.xml endpoints.

### Image 1.6 - Alpine

**Report:** `trivy-1.6.json`

- HIGH vulnerabilities: 0
- CRITICAL vulnerabilities: 0

**Result: PASS**

### Image 1.5 - Debian

**Report:** `trivy-1.5.json`

- HIGH vulnerabilities: 53
- CRITICAL vulnerabilities: 0
- Findings were associated with Debian OS packages.
- Python dependencies had no HIGH or CRITICAL findings.

**Result: BLOCKED**

### Image 1.4 - Debian

**Report:** `trivy-1.4.json`

- HIGH vulnerabilities: 51
- CRITICAL vulnerabilities: 0

**Python dependency report:** `trivy-python-1.4.json`

- HIGH vulnerabilities: 0
- CRITICAL vulnerabilities: 0

**Result: BLOCKED**

## 4. Security Remediation and Improvements

The following improvements were implemented:

- Switched the Docker base image to `python:3.14.11-alpine`.
- Applied available Alpine package updates using `apk upgrade --no-cache`.
- Upgraded setuptools to version `84.2.1`.
- Retained the multi-stage Docker build.
- Retained the non-root runtime user with UID/GID `10001:10001`.
- Added response-cache prevention headers.
- Updated exception logging to avoid logging sensitive exception messages.
- Added a regression test to verify that exception details are not logged.
- Implemented bounded agent tool-use execution.
- Restricted tool execution to the calculator and document lookup.
- Added prompt-injection regression tests.
- Moved API credentials to environment variables.
- Migrated the AI provider integration from Anthropic to Groq.

New Groq application changes still require a fresh Docker security assessment.

## 5. Current Groq Application Validation

### AI integration

- Provider: Groq
- Model: `openai/gpt-oss-120b`
- SDK: Groq Python SDK
- API credential variable: `GROQ_API_KEY`
- Model configuration variable: `GROQ_MODEL`

The application uses Groq Chat Completions with local function calling.

### Available tools

- Calculator using safe AST-based expression evaluation.
- Local-document lookup.

Tool execution is restricted to the application's permitted tools.

### Local automated testing after migration

Latest recorded local verification:

- Pytest: 27 passed.
- Total coverage: 93%.
- Agent tests: 17 passed.
- API tests: 5 passed.
- Tool tests: 5 passed.
- Ruff: All checks passed.

The test suite uses mocked Groq responses. These results validate application logic but do not establish successful live Groq API communication.

### Live API verification

**Status: Pending**

The updated Groq application has not yet completed a verified live `/chat` request.

A successful calculator tool-call test and document lookup test against the live provider are still required.

## 6. Previous Render Deployment Validation

The earlier Anthropic-based application deployment was launched successfully on Render.

Previously verified:

- Render service reached Live status.
- Docker application started successfully.
- Public Swagger documentation was accessible.
- `/health` returned HTTP 200.
- The previous Anthropic `/chat` request returned HTTP 502.

The Groq migration has passed local automated tests, but its updated code still needs to be committed, deployed, and tested on Render.

**Current Groq deployment status: Pending**

Render hosting is an alternative to the pending GCP deployment and does not establish successful GCP Cloud Run provisioning.

## 7. GCP Infrastructure Status

Terraform configuration is prepared.

However, GCP resources have not been provisioned because the configured Google Cloud Billing account is closed.

Pending tasks:

- Active Cloud Billing account.
- Artifact Registry provisioning.
- Secret Manager integration.
- Runtime service account and IAM configuration.
- Cloud Run provisioning.
- Live cloud health and chat tests.
- Monitoring and budget alerts.

No successful GCP deployment is claimed.

## 8. Evidence Files

### Previously scanned Docker image 1.8

- `trivy-1.8.json`
- `zap-baseline-1.8.json`
- `zap-baseline-1.8.html`

### Historical image reports

- `trivy-1.4.json`
- `trivy-1.5.json`
- `trivy-1.6.json`
- `trivy-python-1.4.json`

### Historical ZAP reports

- `zap-baseline-1.7.json`
- `zap-baseline-1.7.html`

### Additional reports

- `bandit-report.txt`
- `pip-audit-report.json`
- `gitleaks-report.json`

### Submission screenshots

The `submission-evidence/` directory contains previously captured evidence for:

1. GitHub Actions success.
2. Pytest coverage.
3. Docker health.
4. Trivy security scan.
5. OWASP ZAP baseline scan.

New evidence should be captured after the Groq migration and successful live deployment.

## 9. Outstanding Security Activities

The following activities remain pending:

- Build a fresh Groq Docker image.
- Run a fresh Trivy vulnerability scan.
- Run a fresh OWASP ZAP baseline scan.
- Run Bandit and pip-audit against the updated dependencies.
- Run Gitleaks against the migration changes.
- Verify the latest GitHub Actions pipeline.
- Verify live Groq API access.
- Test calculator function calling against the live model.
- Test local-document lookup against the live model.
- Capture updated deployment and security evidence.

## 10. Final Assessment

The previous Anthropic-based application had completed local development, testing, Docker validation, security scanning, and an initial Render deployment.

The AI provider has now been migrated to Groq.

The updated Groq implementation has passed:

- 27 automated tests.
- 93% code coverage.
- Ruff code quality checks.

The updated application still requires CI/CD verification, fresh Docker security scans, Render redeployment, and successful live Groq API testing.

GCP deployment remains pending due to the inactive Cloud Billing account.

No unverified live deployment or security result is claimed.
