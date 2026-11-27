# SQL Injection Remediation Report

Date: 27 November 2026
Assessment Type: Controlled Educational Lab
Target: http://127.0.0.1:8002/item
Database: SQLite
Tool: SQLMap

## 1. Finding

Title: Boolean-based Blind SQL Injection
Affected Parameter: id (GET)
Status Before Remediation: Confirmed in Lab

## 2. Root Cause

The application directly inserted user-controlled
input into an SQL query using string formatting.

Vulnerable code:

query = f"SELECT id, name FROM products WHERE id = {item_id}"
rows = db.execute(query).fetchall()

## 3. Manual Verification

Before remediation:

- id=1 returned one product.
- id=1 AND 1=1 returned one product.
- id=1 AND 1=2 returned zero products.

SQLMap confirmed Boolean-based Blind SQL Injection
and identified SQLite as the backend database.

## 4. Remediation

The query was changed to use a parameterized
SQLite statement.

Secure code:

query = "SELECT id, name FROM products WHERE id = ?"
rows = db.execute(query, (item_id,)).fetchall()

## 5. Manual Retest

After remediation:

- id=1 returned one product.
- id=1 AND 1=1 returned zero products.
- id=1 AND 1=2 returned zero products.

Normal application functionality was preserved.

## 6. Automated Retest

SQLMap was executed with a fresh session.

Result:
GET parameter 'id' does not seem to be injectable.

The previously confirmed Boolean-based Injection
was not reproduced after remediation.

## 7. Limitations

Testing was restricted to a local educational lab.

The automated retest focused on Boolean-based SQLi
using low-level, low-risk SQLMap settings.

The negative result does not establish that the
whole application is free of vulnerabilities.

## 8. Evidence

- sqlmap-before.txt
- sqlmap-after.txt
- sqli_lab-before-fix.py
- sqli_lab.py

## 9. Conclusion

The previously demonstrated SQL Injection behavior
was successfully prevented by parameterized queries
in the tested local application.

Workflow:
Detect -> Verify -> Remediate -> Retest -> Report
