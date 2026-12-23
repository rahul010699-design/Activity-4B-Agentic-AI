

# Activity 4B - Docker Security Scan Findings



**Last reviewed:** 22 December 2026



**Image:** `activity-4b-agent:1.4`



**Scanner:** Trivy 0.77.0



## 1. Python Dependency Scan



Report: `trivy-python-1.4.json`



- HIGH vulnerabilities: 0

- CRITICAL vulnerabilities: 0

- Total vulnerabilities: 0



**Result: PASS**



## 2. Debian OS Package Scan



Report: `trivy-1.4.json`



- HIGH vulnerabilities: 51

- CRITICAL vulnerabilities: 0

- Fixed versions reported by Trivy: None



**Result: BLOCKED** - unresolved upstream Debian OS package findings.



## 3. Remediation and Risk Handling



- Built the multi-stage Docker image `activity-4b-agent:1.4`.

- Configured the runtime to use non-root UID/GID `10001:10001`.

- Verified the container health endpoint.

- Verified setuptools version 84.2.1.

- Removed embedded pip SBOM files containing stale package metadata.

- Scanned Python dependencies separately and confirmed zero HIGH/CRITICAL findings.

- Checked Debian package updates; no applicable upgrades were available during the investigation.

- Did not suppress or ignore unresolved OS vulnerabilities.



## 4. Follow-up



Rebuild and rescan when applicable Debian security fixes become available. Review all HIGH findings before production release.



The Docker image security gate remains blocked until the unresolved findings are addressed or appropriately assessed.



## 5. Evidence



- `trivy-1.4.json`

- `trivy-python-1.4.json`

- `SECURITY-FINDINGS.md`
