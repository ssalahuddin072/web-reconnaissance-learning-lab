# Web Application Reconnaissance Learning Lab

An educational cybersecurity project demonstrating
web application reconnaissance, URL discovery,
DNS validation, and evidence-based reporting.

## Project Overview

This project documents practical reconnaissance
exercises completed as part of my cybersecurity
learning journey at Arena Web Security.

The project focuses on understanding reconnaissance
methodology rather than simply running tools.

## Tools Practiced

- WHOIS and Dig
- Nmap and WhatWeb
- Subfinder and Amass
- dnsmasq and Puredns
- Katana and Hakrawler
- GAU and Waybackurls

## Lab Environment

- Kali Linux
- Python HTTP Server
- Local Website: 127.0.0.1:8000
- Isolated DNS Domain: recon.test

Public reference data from example.com was used
for passive DNS and historical URL research.

## Methodology

1. Passive reconnaissance and DNS research
2. Technology fingerprinting
3. Subdomain enumeration
4. Local DNS validation
5. Website crawling
6. Query parameter discovery
7. Historical URL collection and filtering
8. Evidence documentation

## Key Results

- Four HTML pages created for the local lab.
- Katana discovered six normalized URLs.
- Hakrawler discovered the same six URLs.
- Two URLs contained the category parameter.
- Four local subdomain names resolved via dnsmasq.
- Waybackurls returned 20 archived URLs.
- Twelve unique historical paths identified.

## Project Structure

- site/ : Local HTML practice website
- evidence/ : Selected reconnaissance results
- report/ : Educational reconnaissance summary

## Limitations

- GAU experienced a Wayback provider timeout.
- Some external services did not complete.
- Historical URLs were not actively validated.
- Passive subdomain results were not considered
  proof of active services.
- No exploitable vulnerabilities were confirmed.

## Learning Outcomes

This project helped me understand:

- Passive vs. active reconnaissance
- DNS resolution and hostname verification
- Web crawling and URL deduplication
- Query parameter identification
- Historical URL analysis
- Evidence-based security reporting

## Ethical Disclaimer

All active testing was performed within an
isolated local lab.

Public reference data was used for passive
educational research only.

Security testing should only be conducted on
systems with explicit authorization.

## Disclaimer

This is an educational reconnaissance project,
not a completed professional penetration test.

## Advanced Reconnaissance Practice

The lab was extended with additional practical exercises.

### HTTP Probing
- ProjectDiscovery httpx
- HTTP status and technology verification
- Multi-page service validation

### Visual Reconnaissance
- Gowitness with Chromium
- Screenshot collection for four local pages
- JSONL evidence collection

### Content Discovery
- ffuf for wordlist-based discovery
- Feroxbuster for recursive discovery
- Dirsearch for recursive directory enumeration
- HTTP redirect and response verification

### JavaScript Analysis
- JavaScript asset identification using Katana
- API endpoint discovery
- Static JavaScript reference analysis

### Parameter Discovery
- Arjun automated GET parameter detection
- Python dynamic API for controlled testing
- Manual verification of parameter findings
- False-positive identification

## Running the Local Lab

Start the static website:

    cd site
    python3 -m http.server 8000 --bind 127.0.0.1

Start the dynamic API from the repository root
in another terminal:

    python3 api/dynamic_lab.py

Both services are restricted to loopback interfaces.

## Additional Evidence

The evidence directory contains selected outputs
from httpx, ffuf, Feroxbuster, Dirsearch, Katana,
and Gowitness.

The report directory includes manual Arjun
parameter verification results.

All findings are educational and limited
to the controlled lab environment.

## Vulnerability Detection and Remediation Lab

A controlled directory listing misconfiguration
was created and tested using Nuclei.

### Detection
- Custom Nuclei YAML template
- Initial finding: 1
- Educational severity classification: Low

### Remediation
- Added an index.html file
- Suppressed automatic directory listing

### Retesting
- Nuclei findings after remediation: 0
- Directory HTTP status: 200
- Direct access to known training-note.txt: 200

### Important Limitation
Adding an index page does not implement access
control. Known file paths may remain accessible.

### Evidence
- evidence/nuclei/
- templates/
- report/directory-listing-report.md

Workflow:
Detect -> Verify -> Remediate -> Retest -> Report

## Security Testing Case Studies

Three intentionally vulnerable localhost applications
were used for detection, remediation and retesting.

| Tool | Database / Issue | Outcome |
|------|------------------|---------|
| SQLMap | SQLite SQL Injection | Fixed and retested |
| Ghauri | MariaDB SQL Injection | Fixed and retested |
| Dalfox | Reflected XSS | Fixed and retested |

### Documentation

- [Security Testing Summary](report/security-testing-summary.md)
- [SQLMap Case Study](report/sqli-remediation-report.md)
- [Ghauri Case Study](report/ghauri-remediation-report.md)
- [Dalfox XSS Case Study](report/xss-remediation-report.md)

### Lab Source Code

- labs/sqlmap-sqlite/
- labs/ghauri-mariadb/
- labs/dalfox-xss/

All applications bind to localhost.

The MariaDB lab requires a separately configured
local database and private credentials.

No production application was tested.

These educational results are not a complete
penetration test or security certification.
