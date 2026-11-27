# Security Testing & Remediation Summary

Date: 27 November 2026
Project: Web Reconnaissance Learning Lab
Assessment: Authorized Local Educational Testing

## 1. Executive Summary

Three controlled security testing exercises were
completed using purpose-built local applications.

Each exercise followed this workflow:

Detect -> Verify -> Remediate -> Retest -> Report

## 2. Scope

All testing was performed on localhost.

- SQLite SQLi Lab: 127.0.0.1:8002
- MariaDB SQLi Lab: 127.0.0.1:8003
- Reflected XSS Lab: 127.0.0.1:8004

No public production system was assessed.

## 3. Findings Summary

| Tool | Finding | Before | After |
|------|---------|--------|-------|
| SQLMap | Boolean-based Blind SQLi | Detected | Not detected |
| Ghauri | Boolean-based Blind SQLi | Detected | Not detected |
| Dalfox | Reflected XSS | 1 finding | 0 findings |

The results refer only to the tested endpoints
and configurations.

## 4. SQLMap Case Study

Database: SQLite
Parameter: id
Root Cause: SQL string interpolation

Remediation:
Parameterized SQLite query.

Verification:
Manual Boolean tests and fresh SQLMap retest.

Report: sqli-remediation-report.md

## 5. Ghauri Case Study

Database: MariaDB
Parameter: id
Root Cause: SQL string interpolation

Remediation:
Parameterized query and numeric input validation.

Verification:
Manual testing and fresh Ghauri retest.

Database application account:
Restricted to SELECT access.

Report: ghauri-remediation-report.md

## 6. Dalfox Case Study

Parameter: q
Root Cause: Unescaped HTML output

Initial Finding:
High-confidence reflected XSS PoC reported.

Remediation:
Context-appropriate HTML output encoding.

Verification:
Manual HTTP response comparison and Dalfox retest.

Browser execution was not separately demonstrated.

Report: xss-remediation-report.md

## 7. Security Lessons

- Automated findings require verification.
- Parameterized queries prevent SQL data
  from being interpreted as SQL syntax.
- Input validation is an additional control.
- HTML escaping is context-dependent.
- Negative scans do not prove complete security.
- Remediation should always be retested.

## 8. Evidence

- evidence/sqlmap/
- evidence/ghauri/
- evidence/dalfox/
- labs/
- report/

## 9. Limitations

These were intentionally vulnerable educational
applications running only on localhost.

Testing covered specific endpoints and selected
SQL injection or XSS techniques.

The results are not a production penetration test
or a comprehensive security certification.

## 10. Conclusion

Three controlled security testing exercises
successfully demonstrated detection,
remediation, and retesting of known weaknesses.

The previously demonstrated vulnerabilities
were not reproduced after the fixes under
the selected verification procedures.
