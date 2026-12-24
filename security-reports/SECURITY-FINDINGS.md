# Activity 4B - Docker Security Scan Findings

**Last reviewed:** 24 December 2026

**Current image:** `activity-4b-agent:1.6`

**Scanner:** Trivy 0.77.0

## 1. Current Image Security Scan - 1.6

**Base image:** `python:3.14.11-alpine`

**Report:** `trivy-1.6.json`

- HIGH vulnerabilities: 0
- CRITICAL vulnerabilities: 0

The scan found no HIGH or CRITICAL vulnerabilities in the Alpine OS packages or Python dependencies.

**Result: PASS**

Note: This result applies to the HIGH and CRITICAL severity levels configured for the scan. It does not claim that the image has zero vulnerabilities at every severity level.

## 2. Previous Image Security Findings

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

## 3. Remediation

The following changes were made for image 1.6:

- Switched the base image to `python:3.14.11-alpine`.
- Applied available Alpine package updates using `apk upgrade --no-cache`.
- Upgraded setuptools to version `84.2.1`.
- Retained the multi-stage Docker build.
- Retained the non-root runtime user with UID/GID `10001:10001`.
- Rebuilt the image and performed a fresh Trivy scan.
- Verified that the HIGH and CRITICAL findings were zero.
- Did not suppress or ignore vulnerabilities to obtain a passing result.

## 4. Runtime Validation

The image was also checked for:

- Successful Python runtime imports.
- Successful FastAPI application import.
- Successful `/health` endpoint response.
- Non-root container execution.

## 5. Evidence

Current scan:
- `trivy-1.6.json`

Historical scans:
- `trivy-1.5.json`
- `trivy-1.4.json`
- `trivy-python-1.4.json`

Other security evidence:
- `bandit-report.txt`
- `pip-audit-report.json`
- `gitleaks-report.json`
