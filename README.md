# BEAR Security Audit Demo

A lightweight Python prototype built for the **OpenSSF BEAR Mentorship** application that correlates repository security postures with ecosystem vulnerability telemetry.

- **OpenSSF Scorecard API:** Fetches overall security scores and check-level metrics (`api.securityscorecards.dev`).
- **OSV API:** Queries known vulnerability counts per package ecosystem (`api.osv.dev`).
- **Output:** Writes structured JSON audit results to `sample_audit_output.json` using only Python's standard library.
