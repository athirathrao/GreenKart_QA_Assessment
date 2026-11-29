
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

The assessment also focuses on identifying potential
defects, documenting assumptions, prioritising test
cases based on business risk and automating critical
business scenarios.

## Tools and Technologies

- Python
- Selenium WebDriver
- Pytest
- Pytest HTML
- Microsoft Excel
- Visual Studio Code
- Google Chrome
- Git and GitHub

---

## Module 1: Product Search

### Manual Testing Summary

| Metric | Count |
|---|---:|
| Total Test Cases | 34 |
| Passed | 31 |
| Failed | 2 |
| Blocked | 1 |
| Potential Defects | 2 |
| Manual Pass Rate | 91.18% |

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

### Potential Defects

- DEF_PS_001: Improper whitespace handling in search.
- DEF_PS_002: Advertisement obstructs the search field
  during responsive testing.

These issues are pending clarification or investigation.

---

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
High priority.

Further testing in Module 3 confirmed that checkout
navigation is permitted with these invalid quantities.
Successful final order placement remains unverified.

---

## Module 3: Shopping Cart

### Manual Testing Summary

| Metric | Count |
|---|---:|
| Total Test Cases | 14 |
| Passed | 11 |
| Failed | 3 |
| Blocked | 0 |
| Potential Defects | 3 |
| Manual Pass Rate | 78.57% |

### Test Category Summary

| Test Type | Total | Passed | Failed |
|---|---:|---:|---:|
| Positive | 7 | 6 | 1 |
| Negative | 2 | 0 | 2 |
| Boundary | 2 | 2 | 0 |
| Exploratory | 3 | 3 | 0 |
| Total | 14 | 11 | 3 |

### Automated Test Cases

| Test Case ID | Test Scenario | Result |
|---|---|---|
| TC_SC_004 | Remove a product from the cart | Pass |
| TC_SC_005 | Verify cart total amount | Pass |
| TC_SC_006 | Verify cart quantity updates | Pass |
| TC_SC_007 | Proceed to checkout | Pass |

### Automation Summary

- Automated Test Cases: 4
- Passed: 4
- Failed: 0
- Automation Pass Rate: 100%
- Automation Coverage: 28.57%

### Potential Defects

| Defect ID | Description | Severity | Priority |
|---|---|---|---|
| DEF_SC_001 | Incorrect product quantities during rapid product addition | High | High |
| DEF_SC_002 | Empty cart allows checkout navigation after clicking twice | Medium | High |
| DEF_SC_003 | Checkout navigation allowed with invalid quantities | High | High |

### Additional Observations

- Incorrect quantities during rapid product addition
  were reproduced in five out of five attempts.
- Zero, negative, blank and decimal quantities allow
  navigation to the checkout page.
- DEF_SC_003 is related to DEF_PL_001, DEF_PL_002
  and DEF_PL_003 from Module 2.
- Cart contents reset after refreshing the webpage.
  Expected persistence behaviour requires business
  clarification.
- Final order placement with invalid quantities
  remains untested.

Defect severity and priority classifications are proposed
and subject to business confirmation.

---

## Overall Assessment Summary

### Manual Testing

| Module | Total | Passed | Failed | Blocked | Defect Records |
|---|---:|---:|---:|---:|---:|
| Module 1 | 34 | 31 | 2 | 1 | 2 |
| Module 2 | 15 | 12 | 3 | 0 | 3 |
| Module 3 | 14 | 11 | 3 | 0 | 3 |
| Total | 63 | 54 | 8 | 1 | 8 |

- Total Manual Test Cases: 63
- Overall Manual Pass Rate: 85.71%
- Total Defect Records: 8

### Automation Testing

| Module | Automated | Passed | Failed |
|---|---:|---:|---:|
| Module 1 | 6 | 6 | 0 |
| Module 2 | 4 | 4 | 0 |
| Module 3 | 4 | 4 | 0 |
| Total | 14 | 14 | 0 |

- Overall Automation Pass Rate: 100%
- Overall Automation Coverage: 22.22%

Automation coverage represents the percentage of
manual test cases selected for automation.

---

## Installation

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

## Test Execution

### Module 1: Product Search

```bash
python -m pytest tests/test_product_search.py -v
```

### Module 2: Product Listing and Quantity Management

```bash
python -m pytest tests/test_product_listing.py -v
```

### Module 3: Shopping Cart

```bash
python -m pytest tests/test_shopping_cart.py -v
```

### Execute All Implemented Modules

```bash
python -m pytest tests/ -v
```

---

## HTML Report Generation

### Module 1: Product Search

```bash
python -m pytest tests/test_product_search.py -v --html=reports/module_1_search_report.html --self-contained-html
```

### Module 2: Product Listing and Quantity Management

```bash
python -m pytest tests/test_product_listing.py -v --html=reports/module_2_listing_report.html --self-contained-html
```

### Module 3: Shopping Cart

```bash
python -m pytest tests/test_shopping_cart.py -v --html=reports/module_3_cart_report.html --self-contained-html
```

### Combined Automation Report

```bash
python -m pytest tests/ -v --html=reports/combined_report.html --self-contained-html
```

---

## Project Deliverables

| Module | Test Documentation | Automation Script | HTML Report |
|---|---|---|---|
| Module 1 | [Excel](documentation/COPART_MODULE_1.xlsx) | [Python](tests/test_product_search.py) | [Report](reports/module_1_search_report.html) |
| Module 2 | [Excel](documentation/COPART_MODULE_2.xlsx) | [Python](tests/test_product_listing.py) | [Report](reports/module_2_listing_report.html) |
| Module 3 | [Excel](documentation/COPART_MODULE_3.xlsx) | [Python](tests/test_shopping_cart.py) | [Report](reports/module_3_cart_report.html) |

Defect screenshots and recordings are maintained
in the evidence directory.

---

## Project Status

| Module | Status |
|---|---|
| Module 1: Product Search | Completed |
| Module 2: Product Listing and Quantity Management | Completed |
| Module 3: Shopping Cart | Completed |
| Module 4 | Pending |
| Module 5 | Pending |
| Module 6 | Pending |

**Overall Module Completion: 50% (3/6)**

Outstanding defects, blocked scenarios and business
assumptions remain subject to further investigation.
