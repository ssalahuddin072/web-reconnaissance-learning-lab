# Ghauri SQL Injection Remediation Report

Date: 27 November 2026
Assessment: Controlled Educational Lab
Target: http://127.0.0.1:8003/item
Database: MariaDB
Tool: Ghauri v1.4.3

## 1. Finding

Title: Boolean-based Blind SQL Injection
Parameter: id (GET)
Initial Status: Confirmed in Local Lab

## 2. Root Cause

User-controlled input was directly concatenated
into a SQL query.

Vulnerable query:

SELECT id, name FROM products WHERE id = {item_id}

## 3. Detection

Manual verification:
- id=1 AND 1=1 returned one product.
- id=1 AND 1=2 returned zero products.

Ghauri confirmed:
- Boolean-based Blind SQL Injection
- MySQL-compatible database backend

## 4. Remediation

Implemented parameterized SQL execution:

query = "SELECT id, name FROM products WHERE id = %s"
cursor.execute(query, (int(item_id),))

Added validation accepting only ASCII decimal
product IDs of permitted length.

Database access used a dedicated account
with SELECT permission on the training database.

## 5. Manual Retest

- id=1: HTTP 200, one product
- id=1 AND 1=1: HTTP 400
- id=1 AND 1=2: HTTP 400

## 6. Automated Retest

Ghauri was run with a fresh session.

Result:
GET parameter 'id' does not seem to be injectable.
All tested parameters did not appear injectable.

The previous SQLi finding was not reproduced.

## 7. Limitations

This was an isolated educational application.

Testing focused on Boolean-based SQL Injection
in one GET parameter.

A negative scan does not establish complete
application security.

## 8. Evidence

- ghauri-before.txt
- ghauri-after.txt
- ghauri_lab-before-fix.py
- ghauri_lab.py

No credentials or private DB configuration
should be included in public evidence.

## 9. Conclusion

The previously confirmed SQL Injection behavior
was successfully prevented in this local lab.

Workflow:
Detect -> Verify -> Remediate -> Retest -> Report
