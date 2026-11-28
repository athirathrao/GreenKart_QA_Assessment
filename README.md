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

## Module 2: Product Listing and Quantity Management

### Manual Testing Summary

| Metric | Count |
|---|---:|
| Total Test Cases | 15 |
| Passed | 12 |
| Failed | 3 |
| Blocked | 0 |
| Potential Defects | 3 |
| Manual Pass Rate | 80% |

### Automated Test Cases

| Test Case ID | Test Scenario | Result |
|---|---|---|
| TC_PL_002 | Verify default quantity | Pass |
| TC_PL_003 | Increase product quantity | Pass |
| TC_PL_006 | Add multiple products to cart | Pass |
| TC_PL_007 | Verify correct cart quantities | Pass |

### Automation Summary

- Automated Test Cases: 4
- Passed: 4
- Failed: 0
- Automation Pass Rate: 100%
- Automation Coverage: 26.67%

### Potential Defects

- DEF_PL_001: Zero and negative quantities accepted,
  resulting in invalid cart prices.
- DEF_PL_002: Blank quantity accepted, resulting
  in NaN price.
- DEF_PL_003: Inconsistent decimal quantity and
  price calculations inside and outside the cart.

All three defects have proposed High severity and
High priority. Checkout impact remains unverified.

## Installation

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

## Test Execution

## Test Execution

### Module 1: Product Search

```bash
python -m pytest tests/test_product_search.py -v
```

### Module 2: Product Listing and Quantity Management

```bash
python -m pytest tests/test_product_listing.py -v
```

### Execute All Modules

```bash
python -m pytest tests/ -v
```
## HTML Report Generation

## HTML Report Generation

### Module 1: Product Search

```bash
python -m pytest tests/test_product_search.py -v --html=reports/module_1_search_report.html --self-contained-html
```

### Module 2: Product Listing and Quantity Management

```bash
python -m pytest tests/test_product_listing.py -v --html=reports/module_2_listing_report.html --self-contained-html
```

## Potential Defects

- DEF_PS_001: Improper whitespace handling in search.
- DEF_PS_002: Advertisement obstructs the search field.

These issues are pending clarification or investigation.

## Project Status

## Project Status

- Module 1: Product Search - Completed
- Module 2: Product Listing and Quantity Management - Completed
- Module 3: Pending
- Module 4: Pending
- Module 5: Pending
- Module 6: Pending

Outstanding defects and blocked scenarios remain
subject to further investigation.