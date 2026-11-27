# Directory Listing Misconfiguration — Lab Report

Date: 27 November 2026
Assessment Type: Educational Security Misconfiguration
Environment: Isolated Local Web Application Lab
Target: http://127.0.0.1:8000/exposed-listing-lab/

## 1. Finding

Title: Directory Listing Enabled
Severity: Low (Educational Lab Classification)
Tool: ProjectDiscovery Nuclei v3.11.1

## 2. Description

A directory without an index page allowed the
Python HTTP server to display a file listing.

Directory listing can expose filenames and
directory structure. The security impact depends
on the contents exposed.

## 3. Initial Detection

Custom Template: local-directory-listing-demo

Initial Nuclei Scan:
- Target: /exposed-listing-lab/
- Findings: 1
- Detection: Directory listing response

## 4. Remediation

An index.html file was added to the directory.

This suppressed the automatic directory listing
in the local Python HTTP server.

## 5. Retesting

The same Nuclei template was executed again.

Retest Results:
- Target: /exposed-listing-lab/
- Findings: 0
- Directory listing signature: Not detected

## 6. Limitations

An index page is not an access control mechanism.

Known file paths may remain directly accessible.

This custom template checks a specific directory
listing signature and is not a comprehensive
security assessment.

## 7. Final Assessment

The demonstrated directory listing behavior was
successfully suppressed in the controlled lab.

No broader claim of application security is made.

## 8. Evidence

- nuclei-dirlisting-before.txt
- nuclei-dirlisting-after.txt
- directory-listing-lab.yaml

## 9. Learning Outcome

Practiced the complete workflow:

Detect -> Verify -> Remediate -> Retest -> Report
