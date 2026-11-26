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
