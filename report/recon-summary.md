# Web Application Reconnaissance Report

Date: 26 November 2026
Project: Arena Web Security - Recon Practice
Report Type: Educational Reconnaissance

## 1. Scope

Local Lab:
- http://127.0.0.1:8000
- recon.test (isolated local DNS lab)

Public Reference:
- example.com (passive DNS and historical URL research only)

## 2. Tools Used

- WHOIS, Dig
- Nmap, WhatWeb
- Subfinder, Amass
- dnsmasq, Puredns
- Katana, Hakrawler
- GAU, Waybackurls

## 3. Confirmed Local Lab Results

- Local HTTP service returned HTTP 200.
- Four HTML files were created.
- Katana discovered 6 normalized URLs.
- Hakrawler discovered the same 6 URLs.
- Two query URLs used the parameter "category".
- Four local recon.test names resolved via dnsmasq.

## 4. Public Historical URL Results

Reference domain: example.com

- Waybackurls returned 20 unique archived URLs.
- 9 URLs used example.com.
- 11 URLs used www.example.com.
- 12 unique paths were identified.
- No archived query parameters were found.

## 5. Tool Limitations

- GAU Wayback provider timed out.
- DNSDumpster did not complete for example.com.
- Historical URLs were not actively validated.
- Passive subdomain names were not assumed active.

## 6. Security Assessment

No exploitable vulnerabilities were confirmed.

The results demonstrate reconnaissance,
URL discovery and evidence collection only.

## 7. Evidence Files

- nmap-service.txt
- whatweb.txt
- subfinder.txt
- amass-passive.txt
- puredns-validated.txt
- katana-normalized.txt
- hakrawler-urls.txt
- waybackurls-example.txt
- wayback-paths.txt

## 8. Conclusion

The local reconnaissance exercise successfully
demonstrated web crawling, parameter discovery,
DNS validation and archived URL analysis.

Further testing requires explicit authorization
and appropriate scope validation.
