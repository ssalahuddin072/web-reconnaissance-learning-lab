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

## 9. Additional Practical Results

### HTTP Verification
- ProjectDiscovery httpx verified four local pages.
- All four pages returned HTTP 200.
- SimpleHTTP/0.6 and Python 3.14.10 were detected.

### Visual Evidence
- Gowitness captured four local page screenshots.
- The gorod browser driver resolved a screenshot timeout.

### Content Discovery
- ffuf identified five matching root-level paths.
- Feroxbuster demonstrated recursive discovery.
- Dirsearch identified nested directories and files.
- The local /admin directory redirected to /admin/.

### JavaScript Reconnaissance
- Katana discovered the JavaScript asset.
- Two paths were extracted from JavaScript:
  /api/status.json
  /admin/reports/2026.html

### Parameter Discovery
- Arjun reported three candidate parameters.
- category and q were manually verified.
- security was confirmed as a false positive
  in the local educational API.

## 10. Assessment Limitations

These results demonstrate reconnaissance techniques
and manual verification in an isolated local lab.

No exploitable security vulnerability was confirmed.

The findings must not be presented as a completed
production penetration test.

## 11. DNS Validation Cross-check

Environment: Isolated local DNS lab
DNS Resolver: 127.0.0.1:53535
Domain: recon.test

Tools:
- Puredns
- ProjectDiscovery dnsx v1.3.1

Results:
- Six candidate subdomains tested.
- Four hostnames returned A records.
- All four resolved to 127.0.0.1.
- Two candidates had no A record.
- Puredns and dnsx results matched exactly.

Verified hostnames:
- www.recon.test
- admin.recon.test
- api.recon.test
- dev.recon.test

Conclusion:
Both DNS validation tools produced matching results
in the isolated educational lab.

DNS resolution does not establish that a
web application is running on a hostname.
