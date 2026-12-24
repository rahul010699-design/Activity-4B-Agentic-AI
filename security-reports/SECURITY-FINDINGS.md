# Activity 4B - Docker Security Scan Findings

**Last reviewed:** 24 December 2026

**Current image:** `activity-4b-agent:1.8`

**Scanners:** Trivy 0.77.0 and OWASP ZAP Baseline

## 1. Current Image Security Scan - 1.8

**Base image:** `python:3.14.11-alpine`

**Report:** `trivy-1.8.json`

- HIGH vulnerabilities: 0
- CRITICAL vulnerabilities: 0

The Trivy vulnerability scan found no HIGH or CRITICAL vulnerabilities in the scanned Alpine OS packages and Python dependencies.

**Result: PASS**

Note: This result applies only to the HIGH and CRITICAL severity levels configured for the scan. It does not establish that the image has zero vulnerabilities at every severity level.

## 2. OWASP ZAP Baseline Scan - 1.8

**Target:** `http://host.docker.internal:8084`

**Reports:**
- `zap-baseline-1.8.json`
- `zap-baseline-1.8.html`

Results:

- Passive checks passed: 67
- New failures: 0
- In-progress failures: 0
- New warning categories: 1
- Informational findings: 0

### Warning: Non-Storable Content [10049]

- Risk: Informational (Medium)
- Instances: 2
- Affected URLs:
  - `/` - HTTP 404
  - `/robots.txt` - HTTP 404

The application sends `Cache-Control: no-store, no-cache, must-revalidate, private` headers. ZAP therefore identifies these responses as non-storable.

This is consistent with the application's response-cache prevention policy. The warning is documented rather than suppressed.

The ZAP spider also reported that the root URL returned HTTP 404 instead of the expected HTTP 200. This is a crawl warning, not a ZAP scan failure.

**Result: PASS - 0 failures, with 1 documented warning category.**

## 3. Previous Image Security Findings

### Image 1.7

The application was updated with response-cache prevention headers.

The ZAP baseline scan identified the `Non-Storable Content` warning on three URLs, including the root, `robots.txt`, and `sitemap.xml` endpoints.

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

## 4. Remediation and Security Improvements

The following improvements were implemented:

- Switched the base image to `python:3.14.11-alpine`.
- Applied available Alpine package updates using `apk upgrade --no-cache`.
- Upgraded setuptools to version `84.2.1`.
- Retained the multi-stage Docker build.
- Retained the non-root runtime user with UID/GID `10001:10001`.
- Added response-cache prevention headers.
- Updated exception logging to avoid logging exception messages that could contain sensitive details.
- Added a regression test to verify that exception details are not logged.
- Rebuilt the Docker image and performed fresh security scans.
- Did not suppress or ignore vulnerabilities to obtain a passing result.

## 5. Runtime and Application Validation

Image 1.8 was checked for:

- Successful Python runtime and FastAPI application imports.
- Successful `/health` endpoint response.
- Healthy Docker container status.
- Non-root container execution.
- Cache-prevention response headers.
- API input validation.
- Rate-limiting behavior through a mocked application test.

Local automated testing:

- Pytest: 26 passed.
- Total test coverage: 93%.
- Ruff: All checks passed.

A live Anthropic API chat request was not verified because the container did not have an `ANTHROPIC_API_KEY` configured.

## 6. Evidence Files

### Current image 1.8

- `trivy-1.8.json`
- `zap-baseline-1.8.json`
- `zap-baseline-1.8.html`

### Previous image scans

- `trivy-1.6.json`
- `trivy-1.5.json`
- `trivy-1.4.json`
- `trivy-python-1.4.json`

### Previous ZAP evidence

- `zap-baseline-1.7.json`
- `zap-baseline-1.7.html`

### Other security evidence

- `bandit-report.txt`
- `pip-audit-report.json`
- `gitleaks-report.json`
