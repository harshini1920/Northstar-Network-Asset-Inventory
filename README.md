# Northstar Network Asset Inventory

**Network Planning | Reconnaissance Evidence Analysis | URL Inventory | Attack Surface Mapping**

## Overview

Northstar Network Asset Inventory is a cybersecurity assessment project focused on organizing network information, analyzing reconnaissance evidence, and identifying application entry points within a defined scope.

The project demonstrates a structured approach to network asset identification, evidence validation, URL normalization, and attack surface documentation.

All data used in this project is fictional training evidence provided for the December Batch Practical Assessment.

## Project Objectives

- Design an IPv4 subnet allocation plan based on host requirements.
- Analyze passive reconnaissance records and determine scope eligibility.
- Interpret supplied DNS and HTTP observations.
- Normalize, deduplicate, and classify URL records.
- Map approved hosts and application routes.
- Document findings, limitations, and recommended follow-up activities.

## Project Workflow

| Phase | Task | Description |
|---|---|---|
| 01 | Subnet Design | Calculate and allocate IPv4 subnets using VLSM. |
| 02 | Passive Reconnaissance | Consolidate hostname evidence and assess scope. |
| 03 | Active Recon Evidence | Interpret supplied DNS and HTTP observations. |
| 04 | URL Inventory | Normalize URLs, remove duplicates, and classify exclusions. |
| 05 | Attack Surface Mapping | Map hosts, routes, evidence, and review priorities. |
| 06 | Evidence Reporting | Compile findings into a traceable assessment report. |

## Repository Structure

```
Northstar-Asset-Inventory/
│
├── Task-1-Subnet-Design/
│   ├── subnet_plan.csv
│   ├── calculations.md
│   └── verification.py
│
├── Task-2-Passive-Recon/
│   ├── passive_inventory.csv
│   └── methodology.md
│
├── Task-3-Active-Recon/
│   ├── active_evidence.csv
│   ├── activity_labels.md
│   └── validation_records.csv
│
├── Task-4-URL-Inventory/
│   ├── raw_urls.csv
│   ├── urls_clean.csv
│   ├── rejected_urls.csv
│   ├── counts.md
│   └── verification.py
│
├── Task-5-Attack-Surface/
│   ├── surface_map.csv
│   ├── priorities.md
│   └── attack_surface_diagram.md
│
├── Task-6-Evidence-Report/
│   ├── report.docx
│   └── generate_report.py
│
└── screenshots/
    ├── Task-1/
    ├── Task-2/
    ├── Task-3/
    ├── Task-4/
    ├── Task-5/
    └── Task-6/
```

## Tools and Technologies

- **Operating System:** Kali Linux
- **Programming:** Python 3
- **Version Control:** Git and GitHub
- **Data Handling:** CSV, Python standard library
- **Documentation:** Markdown
- **Diagrams:** Mermaid
- **Report Generation:** Python-docx

## Verification

Python verification scripts are included for the subnet design and URL inventory.

Run the scripts from the repository root:

python3 Task-1-Subnet-Design/verification.py

python3 Task-4-URL-Inventory/verification.py


## Scope and Safety

This project uses fictional, offline assessment data.

- Only the five explicitly approved assessment hostnames were considered in scope.
- External and unapproved hostnames were documented separately.
- No live DNS resolution, HTTP requests, crawling, vulnerability scanning, exploitation, or brute-force activity was performed.
- Proposed validation activities are documented for a future authorized lab session and were not executed.

## Key Outcomes

- Designed three non-overlapping IPv4 subnets.
- Consolidated nine unique passive reconnaissance candidates.
- Interpreted the supplied DNS and HTTP evidence.
- Processed 14 raw URL records into nine unique approved canonical URLs.
- Identified eight distinct approved host-and-path routes.
- Created an evidence-based attack surface map and a two-page assessment report.

## Project Status

All six task deliverables and supporting screenshots are organized in this repository.
