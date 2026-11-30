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

Further testing in Module 5 confirmed that successful
order confirmation is displayed for these invalid
quantities. Refer to DEF_CO_004.

Backend order creation remains unverified.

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
- Module 5 confirmed that successful order confirmation
  is displayed for empty carts and invalid quantities.
- Refer to DEF_CO_003 and DEF_CO_004 for final
  order submission validation defects.

Backend order creation remains unverified.

Defect severity and priority classifications are proposed
and subject to business confirmation.

---

## Module 4: Promo Code and Discount

### Manual Testing Summary

| Metric | Count |
|---|---:|
| Total Test Cases | 16 |
| Passed | 15 |
| Failed | 1 |
| Blocked | 0 |
| Potential Defects | 1 |
| Manual Pass Rate | 93.75% |

### Test Category Summary

| Test Type | Total | Passed | Failed |
|---|---:|---:|---:|
| Positive | 6 | 6 | 0 |
| Negative | 4 | 4 | 0 |
| Boundary | 3 | 3 | 0 |
| Exploratory | 3 | 2 | 1 |
| Total | 16 | 15 | 1 |

### Automated Test Cases

| Test Case ID | Test Scenario | Result |
|---|---|---|
| TC_PC_003 | Verify valid promo code | Pass |
| TC_PC_004 | Verify invalid promo code | Pass |
| TC_PC_005 | Verify discount calculation | Pass |
| TC_PC_006 | Verify duplicate discount prevention | Pass |

### Automation Summary

- Automated Test Cases: 4
- Passed: 4
- Failed: 0
- Automation Pass Rate: 100%
- Automation Coverage: 25%

### Potential Defects

| Defect ID | Description | Severity | Priority |
|---|---|---|---|
| DEF_PC_001 | Duplicate success messages displayed during rapid promo code application | Low | Medium |

Rapid repeated clicks on the Apply button result
in multiple success messages being appended.

The discount percentage and discounted total remain
correct. The defect affects the user interface
without affecting the payable amount.

The proposed severity is Low and priority is Medium.
The defect remains open for investigation.

### Additional Observations

- The valid promo code `rahulshettyacademy`
  successfully provides a 10% discount.
- Invalid, empty, whitespace-only and special-character
  promo codes are rejected without providing discounts.
- Long invalid promo code input is handled without
  unexpected application errors. The maximum accepted
  input length remains unverified.
- Discount calculation is accurate for both single
  and multiple product purchases.
- Discount calculation for the lowest-priced available
  product was verified successfully.
- Promo code validation is case-sensitive in the
  tested scenarios.
- Promo codes containing leading or trailing spaces
  are rejected.
- Valid promo codes can be applied on an empty
  checkout, but the payable amount remains zero.
  This observation is related to DEF_SC_002.
- Users can recover from invalid promo code entries
  by replacing them with a valid promo code.
- Applying an invalid promo code after a valid
  promo code removes the previous discount and
  restores the original total.
- Sequential and rapid repeated promo code
  applications do not result in duplicate
  monetary discounts.
- Rapid repeated applications produce duplicate
  success messages, as documented in DEF_PC_001.
- Module 5 successfully verified the checkout workflow
  after applying a valid promo code.

Promo code eligibility on empty carts, case sensitivity,
whitespace normalization and discount replacement
behaviour require business clarification.

---

## Module 5: Checkout and Order Placement

### Manual Testing Summary

| Metric | Count |
|---|---:|
| Total Test Cases | 16 |
| Passed | 12 |
| Failed | 4 |
| Blocked | 0 |
| Potential Defects | 5 |
| Manual Pass Rate | 75% |
| Business Requirements Covered | 6/6 (100%) |

### Test Category Summary

| Test Type | Total | Passed | Failed |
|---|---:|---:|---:|
| Positive | 8 | 8 | 0 |
| Negative | 2 | 1 | 1 |
| Boundary | 3 | 1 | 2 |
| Exploratory | 3 | 2 | 1 |
| Total | 16 | 12 | 4 |

### Automated Test Cases

| Test Case ID | Test Scenario | Result |
|---|---|---|
| TC_CO_001 | Proceed to checkout | Pass |
| TC_CO_003 | Verify checkout quantities and amounts | Pass |
| TC_CO_007 | Verify mandatory terms acceptance | Pass |
| TC_CO_009 | Verify successful order placement | Pass |

### Automation Summary

- Automated Test Cases: 4
- Passed: 4
- Failed: 0
- Automation Pass Rate: 100%
- Automation Coverage: 25%

Module 5 automation results are based on individual
test completion confirmations and are pending
verification against the final HTML report.

### Potential Defects

| Defect ID | Description | Severity | Priority |
|---|---|---|---|
| DEF_CO_001 | Incorrect spelling of Quantity column header (Quantiry) | Low | Low |
| DEF_CO_002 | Order placement permitted without country selection | High | High |
| DEF_CO_003 | Successful order confirmation displayed for an empty cart | High | High |
| DEF_CO_004 | Order placement permitted with invalid quantities and incorrect monetary amounts | High | High |
| DEF_CO_005 | Terms and conditions page displays placeholder content | Medium | Medium |

### Defect Severity Summary

| Severity | Count |
|---|---:|
| High | 3 |
| Medium | 1 |
| Low | 1 |
| Total | 5 |

All five defect records remain open.

Severity and priority classifications are proposed.
Mandatory country selection and the requirement for
actual terms and conditions content are subject to
business clarification, particularly because GreenKart
is a demo application.

DEF_CO_001 was identified during a passing test case.
Therefore, five defect records were documented across
four failed test cases and one passing test case.

DEF_CO_004 was reproduced manually, but supporting
screenshots or recordings were not captured.

### Additional Observations

- Users can successfully proceed from the shopping
  cart to the checkout page.
- Selected products, quantities and monetary amounts
  are displayed correctly during normal checkout.
- Country selection and changing the selected country
  work as expected.
- The terms and conditions checkbox is unchecked
  by default.
- Proceeding without accepting the terms and conditions
  displays the validation message:
  `Please accept Terms & Conditions - Required`.
- Valid order placement displays the confirmation:
  `Thank you, your order has been placed successfully`.
- The application automatically redirects to the home
  page after successful order confirmation.
- Valid promo code checkout was verified with an
  original total of 528, a 10% discount and a
  final total of 475.20.
- Successful order confirmation is displayed without
  selecting a country.
- Successful order confirmation is displayed even
  when the shopping cart is empty.
- Zero, negative, blank and decimal quantities all
  produced successful order confirmations.
- The checkout totals for zero, negative, blank
  and decimal quantities of Brocolli were 0, -120,
  NaN and 120 respectively.
- Decimal quantity eligibility requires business
  clarification. If fractional quantities are supported,
  the observed decimal quantity calculation is
  inconsistent.
- Order placement with the minimum valid quantity
  of 1 and a total of 16 was verified successfully.
- The Terms & Conditions hyperlink opens in a new
  browser tab but displays placeholder content instead
  of actual terms and conditions.
- The Home hyperlink on the Terms & Conditions
  page works correctly.
- The original checkout page remains accessible
  and retains the selected country.
- Browser Back navigation retains products,
  quantities and monetary amounts.
- Country selection and terms acceptance reset
  when the order placement page is reopened.
- The Proceed button disappears immediately after
  the first click, preventing repeated clicks.
- A single successful order confirmation message
  is displayed during rapid submission testing.
- The shopping cart is empty after automatic
  redirection to the home page.

### Cross-Module Defect Analysis

| Related Defects | Description |
|---|---|
| DEF_SC_002 and DEF_CO_003 | Empty cart validation is missing during checkout navigation and final order submission. |
| DEF_PL_001, DEF_PL_002, DEF_PL_003, DEF_SC_003 and DEF_CO_004 | Invalid quantities are accepted during product selection, cart management, checkout navigation and final order submission. |

Potential business impacts include:

- Incorrect order values and revenue calculations.
- Invalid product quantities.
- Inventory management inconsistencies.
- Order fulfilment issues.
- Financial data integrity risks.
- Missing delivery-related information.
- Users accepting terms without reviewing their content.

These are potential production impacts.

Testing verifies user interface behaviour only.
Backend order creation, financial transactions,
persisted discount amounts and duplicate-order
prevention remain unverified.

---

## Overall Assessment Summary

### Manual Testing

| Module | Total | Passed | Failed | Blocked | Defect Records |
|---|---:|---:|---:|---:|---:|
| Module 1 | 34 | 31 | 2 | 1 | 2 |
| Module 2 | 15 | 12 | 3 | 0 | 3 |
| Module 3 | 14 | 11 | 3 | 0 | 3 |
| Module 4 | 16 | 15 | 1 | 0 | 1 |
| Module 5 | 16 | 12 | 4 | 0 | 5 |
| Total | 95 | 81 | 13 | 1 | 14 |

- Total Manual Test Cases: 95
- Passed: 81
- Failed: 13
- Blocked: 1
- Overall Manual Pass Rate: 85.26%
- Overall Manual Failure Rate: 13.68%
- Overall Blocked Rate: 1.05%
- Total Defect Records: 14

Manual pass rate is calculated using the total number
of documented manual test cases, including blocked
test cases.

Defect records include related cross-module issues
and do not necessarily represent distinct root causes.

### Automation Testing

| Module | Automated | Passed | Failed |
|---|---:|---:|---:|
| Module 1 | 6 | 6 | 0 |
| Module 2 | 4 | 4 | 0 |
| Module 3 | 4 | 4 | 0 |
| Module 4 | 4 | 4 | 0 |
| Module 5 | 4 | 4 | 0 |
| Total | 22 | 22 | 0 |

- Total Automated Test Cases: 22
- Automation Passed: 22
- Automation Failed: 0
- Overall Automation Pass Rate: 100%
- Overall Automation Coverage: 23.16%

The cumulative automation pass figures assume all
four Module 5 tests pass in the final HTML report.
Final report verification is required before treating
these results as final.

### Module-wise Automation Coverage

| Module | Manual Test Cases | Automated Test Cases | Coverage |
|---|---:|---:|---:|
| Module 1 | 34 | 6 | 17.65% |
| Module 2 | 15 | 4 | 26.67% |
| Module 3 | 14 | 4 | 28.57% |
| Module 4 | 16 | 4 | 25% |
| Module 5 | 16 | 4 | 25% |
| Overall | 95 | 22 | 23.16% |

Automation coverage represents the percentage of
manual test cases selected for automation.

The automation suite focuses on selected critical
business scenarios. A 100% automation pass rate
does not indicate that the entire application
is defect-free.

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

### Module 4: Promo Code and Discount

```bash
python -m pytest tests/test_promo_code.py -v
```

### Module 5: Checkout and Order Placement

```bash
python -m pytest tests/test_checkout.py -v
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

### Module 4: Promo Code and Discount

```bash
python -m pytest tests/test_promo_code.py -v --html=reports/module_4_promo_report.html --self-contained-html
```

### Module 5: Checkout and Order Placement

```bash
python -m pytest tests/test_checkout.py -v --html=reports/module_5_checkout_report.html --self-contained-html
```

### Combined Automation Report

```bash
python -m pytest tests/ -v --html=reports/combined_report.html --self-contained-html
```

### View Module 5 HTML Report

Run the following command in Windows PowerShell:

```powershell
start reports/module_5_checkout_report.html
```

### View Combined HTML Report

```powershell
start reports/combined_report.html
```

---

## Project Deliverables

| Module | Test Documentation | Automation Script | HTML Report |
|---|---|---|---|
| Module 1 | [Excel](documentation/COPART_MODULE_1.xlsx) | [Python](tests/test_product_search.py) | [Report](reports/module_1_search_report.html) |
| Module 2 | [Excel](documentation/COPART_MODULE_2.xlsx) | [Python](tests/test_product_listing.py) | [Report](reports/module_2_listing_report.html) |
| Module 3 | [Excel](documentation/COPART_MODULE_3.xlsx) | [Python](tests/test_shopping_cart.py) | [Report](reports/module_3_cart_report.html) |
| Module 4 | [Excel](documentation/COPART_MODULE_4.xlsx) | [Python](tests/test_promo_code.py) | [Report](reports/module_4_promo_report.html) |
| Module 5 | [Excel](documentation/COPART_MODULE_5.xlsx) | [Python](tests/test_checkout.py) | [Report](reports/module_5_checkout_report.html) |

Defect screenshots and recordings, where captured,
are maintained in the evidence directory.

Manual reproduction steps and observations are
documented even when visual evidence is unavailable.

---

## Testing Limitations and Assumptions

- Testing is performed on the GreenKart demo
  application.
- Defect severity and priority classifications
  are proposed based on potential business impact.
- Requirements that are not explicitly defined
  are documented as assumptions.
- Mandatory country selection requires business
  confirmation.
- Decimal quantity eligibility requires business
  clarification.
- Cart persistence and promo code eligibility
  rules require business clarification.
- Backend database records and API responses
  are outside the verified testing scope.
- Successful order confirmation does not
  independently establish backend order creation.
- Actual financial transactions and duplicate
  backend order creation remain unverified.
- Automated testing covers selected business-critical
  scenarios rather than every documented test case.

---

## Project Status

| Module | Status |
|---|---|
| Module 1: Product Search | Completed |
| Module 2: Product Listing and Quantity Management | Completed |
| Module 3: Shopping Cart | Completed |
| Module 4: Promo Code and Discount | Completed |
| Module 5: Checkout and Order Placement | Completed (final report verification pending) |
| Module 6 | Pending |

**Overall Module Completion: 83.33% (5/6)**

Module 5 manual testing and automation implementation
are complete. Final HTML report verification is pending.

Outstanding defects, blocked scenarios and business
assumptions remain subject to further investigation.