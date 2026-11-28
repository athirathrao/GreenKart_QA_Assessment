# GreenKart QA Assessment

## Project Overview

This project focuses on manual and automated testing
of the GreenKart grocery e-commerce application.

## Application URL

https://rahulshettyacademy.com/seleniumPractise/#/

## Objective

Analyse the application, understand its functionality
and prepare comprehensive test cases covering positive,
negative, boundary and exploratory scenarios.

## Tools and Technologies

- Python
- Selenium WebDriver
- Pytest
- Pytest HTML
- Microsoft Excel
- Visual Studio Code
- Google Chrome
- Git and GitHub

## Module 1: Product Search

### Manual Testing Summary

| Metric | Count |
|---|---:|
| Total Test Cases | 34 |
| Passed | 31 |
| Failed | 2 |
| Blocked | 1 |
| Potential Defects | 2 |

### Automated Test Cases

| Test Case ID | Test Scenario | Result |
|---|---|---|
| TC_PS_001 | Search field availability | Pass |
| TC_PS_002 | Full product name search | Pass |
| TC_PS_004 | Multiple matching products | Pass |
| TC_PS_007 | Search keyword replacement | Pass |
| TC_PS_009 | Clear search and search again | Pass |
| TC_PS_013 | Nonexistent product search | Pass |

### Automation Summary

- Automated Test Cases: 6
- Passed: 6
- Failed: 0
- Automation Pass Rate: 100%
- Automation Coverage: 17.65%

## Installation

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

## Test Execution

Execute all Product Search automation test cases:

```bash
python -m pytest tests/test_product_search.py -v
```

## HTML Report Generation

```bash
python -m pytest tests/test_product_search.py -v --html=reports/module_1_search_report.html --self-contained-html
```

## Potential Defects

- DEF_PS_001: Improper whitespace handling in search.
- DEF_PS_002: Advertisement obstructs the search field.

These issues are pending clarification or investigation.

## Project Status

Module 1 manual test assessment and selected automation
completed. Responsive testing remains blocked.

Remaining modules are pending.