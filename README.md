# GreenKart QA Assessment

## Project Overview

This project focuses on comprehensive manual and
automated testing of the GreenKart grocery
e-commerce application.

The assessment covers six functional modules,
including product search, product listing,
quantity management, shopping cart, promo code
validation, checkout, order placement and
offers page functionality.

## Application URL

https://rahulshettyacademy.com/seleniumPractise/#/

## Objective

Analyse the application, understand its functionality
and prepare comprehensive test cases covering positive,
negative, boundary and exploratory scenarios.

The assessment also focuses on:

- Exploring the application independently.
- Identifying potential functional and UI defects.
- Documenting assumptions wherever requirements
  are unclear.
- Exploring functionality beyond the listed
  business requirements.
- Prioritising test cases based on business risk.
- Automating selected business-critical scenarios.
- Maintaining test documentation, automation scripts,
  execution reports and available defect evidence
  in a GitHub repository.

## Tools and Technologies

- Python
- Selenium WebDriver
- Pytest
- Pytest HTML
- Microsoft Excel
- Visual Studio Code
- Google Chrome
- Git and GitHub

## Test Environment

| Component | Details |
|---|---|
| Operating System | Windows 11 |
| Browser | Google Chrome |
| Programming Language | Python 3.14.4 |
| Automation Tool | Selenium WebDriver |
| Testing Framework | Pytest 9.2.0 |
| Reporting Tool | Pytest HTML 4.2.0 |
| IDE | Visual Studio Code |
| Version Control | Git and GitHub |
| Application | GreenKart Demo Application |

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

### Additional Observations

- Full and partial product name searches work
  correctly.
- Search results update according to the entered
  keyword.
- Users can clear the search field and search again.
- Nonexistent product searches display an appropriate
  no-results message.
- Leading and trailing whitespace affects search
  results.
- Responsive testing was blocked in one scenario
  because an advertisement obstructed the search field.

These issues remain subject to further investigation
and business clarification.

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

| Defect ID | Description | Severity | Priority |
|---|---|---|---|
| DEF_PL_001 | Zero and negative quantities accepted, resulting in invalid cart prices | High | High |
| DEF_PL_002 | Blank quantity accepted, resulting in NaN price | High | High |
| DEF_PL_003 | Inconsistent decimal quantity and price calculations inside and outside the cart | High | High |

### Additional Observations

- Default product quantity is displayed correctly.
- Quantity increment and decrement operations work
  for valid quantities.
- Multiple products can be added to the shopping cart.
- Adding the same product multiple times updates
  the accumulated cart quantity under normal
  interaction conditions.
- Zero and negative quantities are accepted.
- Blank quantities result in NaN monetary values.
- Decimal quantities produce inconsistent quantity
  and monetary calculations.
- Large quantities are accepted in the tested
  scenarios. Maximum quantity limits require
  business clarification.

Further testing in Module 3 confirmed that checkout
navigation is permitted with these invalid quantities.

Further testing in Module 5 confirmed that successful
order confirmation is displayed for invalid quantities.

Refer to DEF_SC_003 and DEF_CO_004 for related
cross-module defects.

Actual backend order creation remains unverified.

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

- Product removal works correctly.
- Shopping cart totals are calculated correctly
  for valid product quantities.
- Cart quantity updates work correctly under
  normal interaction conditions.
- Incorrect quantities during rapid product
  addition were reproduced in five out of
  five attempts.
- Zero, negative, blank and decimal quantities
  allow navigation to the checkout page.
- DEF_SC_003 is related to DEF_PL_001, DEF_PL_002
  and DEF_PL_003 from Module 2.
- Cart contents reset after refreshing the webpage.
- Expected cart persistence behaviour requires
  business clarification.
- Module 5 confirmed that successful order
  confirmation is displayed for empty carts
  and invalid quantities.
- Refer to DEF_CO_003 and DEF_CO_004 for final
  order submission validation defects.

Defect severity and priority classifications are
proposed and subject to business confirmation.

Backend order creation remains unverified.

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
  unexpected application errors.
- Maximum accepted promo code input length remains
  unverified.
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
- This observation is related to DEF_SC_002.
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
- Module 5 successfully verified the checkout
  workflow after applying a valid promo code.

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
- Country selection and changing the selected
  country work as expected.
- The terms and conditions checkbox is unchecked
  by default.
- Proceeding without accepting the terms and
  conditions displays the validation message:

  `Please accept Terms & Conditions - Required`

- Valid order placement displays the confirmation:

  `Thank you, your order has been placed successfully`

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

### Invalid Quantity Testing Results

| Product | Quantity | Checkout Total | Order Confirmation |
|---|---|---:|---|
| Brocolli | 0 | 0 | Successful |
| Brocolli | -1 | -120 | Successful |
| Brocolli | Blank | NaN | Successful |
| Brocolli | 1.5 | 120 | Successful |

Decimal quantity eligibility requires business
clarification.

If fractional quantities are supported, the expected
amount for 1.5 units of Brocolli at a unit price of
120 should be 180 rather than the observed 120.

### Additional Exploratory Findings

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

Testing verifies user interface behaviour only.

Backend order creation, financial transactions,
persisted discount amounts and duplicate-order
prevention remain unverified.

---

## Module 6: Offers and Product Sorting

### Business Requirements

- Users should be able to navigate to the Offers page.
- The Offers page should display product names
  and prices.
- Users should be able to search for products.
- Users should be able to sort products alphabetically.
- Users should be able to sort products by price.
- Search and sorting should work together correctly.

### Manual Testing Summary

| Metric | Count |
|---|---:|
| Total Test Cases | 10 |
| Passed | 9 |
| Failed | 1 |
| Blocked | 0 |
| Potential Defects | 1 |
| Manual Pass Rate | 90% |
| Business Requirements Covered | 6/6 (100%) |

### Test Category Summary

| Test Type | Total | Passed | Failed |
|---|---:|---:|---:|
| Positive | 6 | 5 | 1 |
| Negative | 1 | 1 | 0 |
| Boundary | 1 | 1 | 0 |
| Exploratory | 2 | 2 | 0 |
| Total | 10 | 9 | 1 |

### Manual Test Execution Results

| Test Case ID | Test Scenario | Result |
|---|---|---|
| TC_OF_001 | Verify navigation to Offers page | Pass |
| TC_OF_002 | Verify product names, prices and discount prices | Fail |
| TC_OF_003 | Search using full and partial product names | Pass |
| TC_OF_004 | Verify alphabetical sorting in both directions | Pass |
| TC_OF_005 | Verify original and discount price sorting | Pass |
| TC_OF_006 | Verify combined search and sorting | Pass |
| TC_OF_007 | Search for a nonexistent product | Pass |
| TC_OF_008 | Verify sorting with a single search result | Pass |
| TC_OF_009 | Explore pagination and page size selection | Pass |
| TC_OF_010 | Explore clearing search after applying sorting | Pass |

### Automated Test Cases

| Test Case ID | Test Scenario | Result |
|---|---|---|
| TC_OF_003 | Verify product search | Pass |
| TC_OF_004 | Verify alphabetical sorting | Pass |
| TC_OF_006 | Verify combined search and sorting | Pass |

### Automation Summary

- Automated Test Cases: 3
- Passed: 3
- Failed: 0
- Automation Pass Rate: 100%
- Automation Coverage: 30%

### Potential Defects

| Defect ID | Description | Severity | Priority |
|---|---|---|---|
| DEF_OF_001 | Discount prices exceed original product prices | Medium | High |

### Defect Test Data

| Product | Original Price | Discount Price | Excess Amount |
|---|---:|---:|---:|
| Rice | 37 | 46 | 9 |
| Brinjal | 37 | 44 | 7 |

### Expected Behaviour

Discount prices should be less than or equal to
the original product prices.

### Actual Behaviour

The discount prices of Rice and Brinjal exceed
their respective original prices.

This may provide misleading discount information
to users and affect purchasing decisions.

The defect is documented against assumption
ASM_OF_005 and remains open for investigation.

The proposed severity is Medium and priority is High.

Actual checkout pricing impact remains unverified.

### Additional Observations

- The Top Deals hyperlink successfully opens
  the Offers page in a new browser tab.
- Product names, original prices and discount prices
  are displayed.
- Full and partial product name searches work
  correctly.
- Product search is case-insensitive in the
  tested scenarios.
- Clearing the search field restores the complete
  product list.
- Alphabetical sorting works correctly in both
  ascending and descending order.
- Original price sorting works correctly in
  ascending and descending order.
- Discount price sorting is available as an
  additional functionality and works correctly
  in both directions.
- Sorting applies to the entire product list,
  rather than only the current page.
- Sorting remains consistent when changing the
  page size.
- Search and sorting work together correctly.
- Sorting filtered products does not remove
  the search keyword.
- Searching for a nonexistent product displays
  the message `No data`.
- Clearing a nonexistent product search restores
  the complete product list.
- Sorting with a single matching product does not
  change the product information.
- Pagination controls work correctly.
- All available page size options work correctly.
- No missing or duplicate records were observed
  during pagination testing.
- Clearing the search field retains the previously
  applied sorting order.
- Discount prices exceed original product prices
  for Rice and Brinjal, as documented in DEF_OF_001.

### Automation Implementation Observations

- Selenium window switching was implemented because
  the Offers page opens in a new browser tab.
- Product information was retrieved using HTML
  table rows and column locators.
- Selenium Select was used to change the page size.
- Python sorted() was used to calculate expected
  ascending and descending sorting results.
- Alphabetical, original price and discount price
  sorting were verified within filtered results.
- Keyboard-based clearing using Ctrl+A and Backspace
  was implemented after Selenium clear() did not
  restore the product list during automation.
- All three automated test cases passed after
  implementation and debugging.

The initial automation clearing issue was resolved
through keyboard interaction and was not recorded
as a separate application defect.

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
| Module 6 | 10 | 9 | 1 | 0 | 1 |
| Total | 105 | 90 | 14 | 1 | 15 |

- Total Manual Test Cases: 105
- Passed: 90
- Failed: 14
- Blocked: 1
- Pending: 0
- Overall Manual Pass Rate: 85.71%
- Overall Manual Failure Rate: 13.33%
- Overall Blocked Rate: 0.95%
- Total Defect Records: 15
- Manual Testing Completion: 100%

Manual pass rate is calculated using the total
number of documented manual test cases, including
blocked test cases.

Manual testing completion indicates that all planned
test cases were attempted and assigned a result.
One scenario remains blocked.

Defect records include related cross-module issues
and do not necessarily represent distinct root causes.

### Module-wise Manual Pass Rate

| Module | Manual Pass Rate |
|---|---:|
| Module 1: Product Search | 91.18% |
| Module 2: Product Listing and Quantity Management | 80% |
| Module 3: Shopping Cart | 78.57% |
| Module 4: Promo Code and Discount | 93.75% |
| Module 5: Checkout and Order Placement | 75% |
| Module 6: Offers and Product Sorting | 90% |
| Overall | 85.71% |

### Automation Testing

| Module | Automated | Passed | Failed |
|---|---:|---:|---:|
| Module 1 | 6 | 6 | 0 |
| Module 2 | 4 | 4 | 0 |
| Module 3 | 4 | 4 | 0 |
| Module 4 | 4 | 4 | 0 |
| Module 5 | 4 | 4 | 0 |
| Module 6 | 3 | 3 | 0 |
| Total | 25 | 25 | 0 |

- Total Automated Test Cases: 25
- Automation Passed: 25
- Automation Failed: 0
- Overall Automation Pass Rate: 100%
- Overall Automation Coverage: 23.81%
- Planned Automation Completion: 100%

All 25 automated test cases passed successfully
during the final combined test execution.

Individual module HTML reports and the combined
HTML report were generated and verified.

### Module-wise Automation Coverage

| Module | Manual Test Cases | Automated Test Cases | Coverage |
|---|---:|---:|---:|
| Module 1 | 34 | 6 | 17.65% |
| Module 2 | 15 | 4 | 26.67% |
| Module 3 | 14 | 4 | 28.57% |
| Module 4 | 16 | 4 | 25% |
| Module 5 | 16 | 4 | 25% |
| Module 6 | 10 | 3 | 30% |
| Overall | 105 | 25 | 23.81% |

Automation coverage represents the percentage
of documented manual test cases selected
for automation.

The automation suite focuses on selected critical
business scenarios.

A 100% automation pass rate does not indicate
that the entire application is defect-free.

---

## Overall Defect Summary

| Defect ID | Module | Description |
|---|---|---|
| DEF_PS_001 | Module 1 | Improper whitespace handling in search |
| DEF_PS_002 | Module 1 | Advertisement obstructs search field during responsive testing |
| DEF_PL_001 | Module 2 | Zero and negative quantities accepted |
| DEF_PL_002 | Module 2 | Blank quantity accepted, resulting in NaN price |
| DEF_PL_003 | Module 2 | Inconsistent decimal quantity and price calculations |
| DEF_SC_001 | Module 3 | Incorrect quantities during rapid product addition |
| DEF_SC_002 | Module 3 | Empty cart permits checkout navigation |
| DEF_SC_003 | Module 3 | Invalid quantities permit checkout navigation |
| DEF_PC_001 | Module 4 | Duplicate promo code success messages |
| DEF_CO_001 | Module 5 | Incorrect spelling of Quantity column header |
| DEF_CO_002 | Module 5 | Order placement permitted without country selection |
| DEF_CO_003 | Module 5 | Successful order confirmation displayed for an empty cart |
| DEF_CO_004 | Module 5 | Successful order confirmation displayed for invalid quantities |
| DEF_CO_005 | Module 5 | Actual terms and conditions content is missing |
| DEF_OF_001 | Module 6 | Discount prices exceed original product prices |

### Module-wise Defect Distribution

| Module | Defect Records |
|---|---:|
| Module 1 | 2 |
| Module 2 | 3 |
| Module 3 | 3 |
| Module 4 | 1 |
| Module 5 | 5 |
| Module 6 | 1 |
| Total | 15 |

### Cross-Module Defect Analysis

Several defects are related across different
stages of the shopping workflow.

| Related Defects | Description |
|---|---|
| DEF_PL_001, DEF_PL_002, DEF_PL_003 | Invalid quantities and inconsistent monetary calculations during product selection |
| DEF_SC_003 | Invalid quantities are permitted during checkout navigation |
| DEF_CO_004 | Successful order confirmation is displayed for invalid quantities |
| DEF_SC_002 and DEF_CO_003 | Missing empty cart validation during checkout navigation and final order submission |

The invalid quantity issue affects multiple stages:

1. Product Listing and Quantity Management
2. Shopping Cart
3. Checkout and Order Placement

The findings indicate that quantity and monetary
validation should be consistently enforced throughout
the complete shopping workflow.

Related defect records are maintained separately
because they affect different functional stages.

They do not necessarily represent independent
technical root causes.

---

## Business Risk Analysis

The following areas were identified as requiring
further investigation based on potential business impact.

| Risk Area | Potential Business Impact | Recommended Priority |
|---|---|---|
| Invalid quantity validation | Incorrect order quantities and monetary values | High |
| Empty cart order placement | Invalid or incomplete orders | High |
| Missing country validation | Missing delivery-related information | High |
| Rapid product addition | Incorrect shopping cart quantities | High |
| Incorrect discount prices | Misleading pricing information | High |
| Missing terms and conditions content | Users unable to review terms before acceptance | Medium |
| Duplicate promo code messages | User interface inconsistency | Medium |
| Incorrect column header spelling | Reduced interface quality | Low |

Potential production impacts include:

- Incorrect revenue calculations.
- Invalid order quantities.
- Inventory management inconsistencies.
- Order fulfilment issues.
- Financial data integrity risks.
- Misleading product pricing.
- Missing delivery-related information.
- Reduced customer confidence.
- Poor user experience.

These are potential business impacts inferred
from the observed application behaviour.

Actual production impact, financial transactions
and backend data integrity were not independently
verified.

---

## Testing Methodology

### Positive Testing

Positive test cases were designed to verify
that the application functions correctly when
valid inputs and expected user interactions
are provided.

### Negative Testing

Negative test cases were designed to verify
application behaviour when invalid inputs,
invalid quantities, nonexistent products,
missing selections or other invalid conditions
are provided.

### Boundary Testing

Boundary test cases focused on minimum quantities,
zero quantities, large inputs, single search results
and other boundary conditions.

### Exploratory Testing

Exploratory testing was performed beyond the
explicit business requirements to identify
additional functionality and potential defects.

Exploratory scenarios included:

- Rapid product addition.
- Responsive search behaviour.
- Cart persistence after refresh.
- Rapid repeated promo code application.
- Empty cart order submission.
- Invalid quantity order submission.
- Terms and conditions navigation.
- Browser Back navigation.
- Repeated order submission.
- Pagination and page size selection.
- Discount price sorting.
- Sorting persistence after clearing search.

### Risk-Based Testing

Test scenarios were prioritised based on
potential business impact.

High-priority scenarios focused on critical
shopping workflows, quantity validation,
monetary calculations, cart operations,
discounts and order placement.

Medium and Low priority scenarios focused on
additional functionality, usability, navigation
and user interface consistency.

---

## Automation Framework

The automation suite was developed using Python,
Selenium WebDriver and Pytest.

The framework includes:

- Module-wise Python test scripts.
- Pytest fixtures for browser setup and teardown.
- Selenium WebDriver for browser interaction.
- Explicit waits for dynamic web elements.
- Selenium locators using ID, class name,
  CSS selector, XPath and link text.
- Selenium Select for dropdown interaction.
- Selenium window handling for new browser tabs.
- Keyboard actions for search field interaction.
- Python assertions for result validation.
- Reusable helper functions where required.
- HTML reports generated using Pytest HTML.

The automation scripts are organised by module
to support independent test execution and
combined regression testing.

---

## Project Structure

```text
GreenKart_QA_Assessment/
|
|-- documentation/
|   |-- COPART_MODULE_1.xlsx
|   |-- COPART_MODULE_2.xlsx
|   |-- COPART_MODULE_3.xlsx
|   |-- COPART_MODULE_4.xlsx
|   |-- COPART_MODULE_5.xlsx
|   |-- COPART_MODULE_6.xlsx
|
|-- tests/
|   |-- test_product_search.py
|   |-- test_product_listing.py
|   |-- test_shopping_cart.py
|   |-- test_promo_code.py
|   |-- test_checkout.py
|   |-- test_offers_sorting.py
|
|-- reports/
|   |-- module_1_search_report.html
|   |-- module_2_listing_report.html
|   |-- module_3_cart_report.html
|   |-- module_4_promo_report.html
|   |-- module_5_checkout_report.html
|   |-- module_6_offers_report.html
|   |-- combined_report.html
|
|-- evidence/
|
|-- requirements.txt
|-- README.md
|-- .gitignore
```

The evidence directory contains available defect
screenshots and screen recordings.

Visual evidence was not captured for every
documented defect.

---

## Test Documentation

Module-wise Excel workbooks contain test
documentation, including:

- Overview
- Requirements
- Assumptions
- Test Cases
- Exploration Log
- Potential Defects
- Defect Log

Test documentation includes:

- Unique test case identifiers.
- Business requirement mapping.
- Test scenarios.
- Test categories.
- Test priorities.
- Preconditions.
- Test data.
- Execution steps.
- Expected results.
- Actual results.
- Execution status.
- Execution dates.
- Automation status.
- Remarks.
- Defect references where applicable.

---

## Installation

### Prerequisites

- Python installed.
- Google Chrome installed.
- Git installed.
- Internet connectivity to access the application.

### Clone the Repository

```bash
git clone https://github.com/athirathrao/GreenKart_QA_Assessment.git
```

Navigate to the project directory:

```bash
cd GreenKart_QA_Assessment
```

Repository access is required if the repository
is private.

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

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

### Module 6: Offers and Product Sorting

```bash
python -m pytest tests/test_offers_sorting.py -v
```

### Execute All Six Modules

```bash
python -m pytest tests/ -v
```

### Execute All Tests with Console Output

```bash
python -m pytest tests/ -v -s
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

### Module 6: Offers and Product Sorting

```bash
python -m pytest tests/test_offers_sorting.py -v --html=reports/module_6_offers_report.html --self-contained-html
```

### Combined Automation Report

Execute all automated test cases and generate
a single self-contained HTML report:

```bash
python -m pytest tests/ -v --html=reports/combined_report.html --self-contained-html
```

### View Module 6 HTML Report

Run the following command in Windows PowerShell:

```powershell
start reports/module_6_offers_report.html
```

### View Combined HTML Report

```powershell
start reports/combined_report.html
```

### Final Combined Execution Result

| Metric | Result |
|---|---:|
| Total Tests | 25 |
| Passed | 25 |
| Failed | 0 |
| Automation Pass Rate | 100% |
| Combined HTML Report | Generated and Verified |

The combined automation report contains the
final execution results of all six modules.

---

## Project Deliverables

| Module | Test Documentation | Automation Script | HTML Report |
|---|---|---|---|
| Module 1 | [Excel](documentation/COPART_MODULE_1.xlsx) | [Python](tests/test_product_search.py) | [Report](reports/module_1_search_report.html) |
| Module 2 | [Excel](documentation/COPART_MODULE_2.xlsx) | [Python](tests/test_product_listing.py) | [Report](reports/module_2_listing_report.html) |
| Module 3 | [Excel](documentation/COPART_MODULE_3.xlsx) | [Python](tests/test_shopping_cart.py) | [Report](reports/module_3_cart_report.html) |
| Module 4 | [Excel](documentation/COPART_MODULE_4.xlsx) | [Python](tests/test_promo_code.py) | [Report](reports/module_4_promo_report.html) |
| Module 5 | [Excel](documentation/COPART_MODULE_5.xlsx) | [Python](tests/test_checkout.py) | [Report](reports/module_5_checkout_report.html) |
| Module 6 | [Excel](documentation/COPART_MODULE_6.xlsx) | [Python](tests/test_offers_sorting.py) | [Report](reports/module_6_offers_report.html) |

### Additional Deliverables

- [Combined Automation Report](reports/combined_report.html)
- [Python Dependencies](requirements.txt)
- [Defect Evidence Directory](evidence/)
- [Git Ignore Configuration](.gitignore)

Defect screenshots and recordings, where captured,
are maintained in the evidence directory.

Manual reproduction steps and observations are
documented even when visual evidence is unavailable.

---

## Testing Limitations and Assumptions

- Testing was performed on the GreenKart demo
  application.
- Testing was primarily focused on functional
  and user interface behaviour.
- Defect severity and priority classifications
  are proposed based on potential business impact.
- Requirements that are not explicitly defined
  are documented as assumptions.
- Mandatory country selection requires business
  confirmation.
- Decimal quantity eligibility requires business
  clarification.
- Maximum permitted quantity limits require
  business clarification.
- Cart persistence behaviour requires business
  clarification.
- Promo code eligibility on empty carts requires
  business clarification.
- Promo code case sensitivity and whitespace
  normalization require business clarification.
- Discount prices are expected not to exceed
  original prices based on documented assumptions.
- Actual checkout pricing impact of the Offers
  page pricing defect remains unverified.
- Backend database records and API responses
  are outside the verified testing scope.
- Successful order confirmation does not
  independently establish backend order creation.
- Actual financial transactions and duplicate
  backend order creation remain unverified.
- Backend persistence of applied discount
  amounts remains unverified.
- Responsive testing was blocked in one scenario
  due to an advertisement.
- Visual defect evidence was not captured
  for every documented issue.
- Automated testing covers selected business-critical
  scenarios rather than every documented test case.
- Comprehensive performance, security and
  cross-browser testing were outside the verified scope.

---

## Recommendations

Based on the assessment findings, the following
improvements are recommended:

1. Implement consistent quantity validation
   throughout product selection, cart management
   and order placement.

2. Prevent checkout and order submission when
   the shopping cart is empty.

3. Validate monetary values before final
   order submission.

4. Reject negative and invalid monetary amounts,
   including NaN values.

5. Define and enforce supported decimal
   quantity rules.

6. Confirm and enforce mandatory country
   selection where required.

7. Improve cart quantity consistency during
   rapid product addition.

8. Validate discount prices to prevent them
   from exceeding original product prices
   where applicable.

9. Prevent duplicate promo code success messages.

10. Provide meaningful terms and conditions
    content where required.

11. Correct identified spelling and user
    interface inconsistencies.

12. Improve responsive application accessibility
    by preventing advertisements from obstructing
    critical functionality.

13. Perform backend and API validation to verify
    order creation, monetary calculations and
    duplicate-order prevention.

14. Perform defect retesting and regression
    testing after identified issues are resolved.

---

## Final Assessment Conclusion

The GreenKart QA Assessment was successfully
completed across all six functional modules.

A total of 105 manual test cases were designed
and executed or attempted, covering positive,
negative, boundary and exploratory scenarios.

Out of 105 manual test cases:

- 90 test cases passed.
- 14 test cases failed.
- 1 test case was blocked.

The overall manual pass rate was 85.71%.

A total of 15 potential defect records were
documented across different application modules.

The major findings include invalid quantity
handling, empty cart order submission, missing
country validation, inconsistent monetary values,
incorrect discount pricing and user interface
issues.

Selected business-critical scenarios were
automated using Python, Selenium WebDriver
and Pytest.

All 25 automated test cases passed successfully
during the final combined execution, achieving
a 100% automation pass rate and 23.81%
automation coverage.

Module-wise Excel documentation, automation
scripts, individual HTML reports and a combined
HTML report were prepared.

Available defect evidence was maintained
alongside the documented reproduction steps
and observations.

The application supports normal grocery
shopping workflows, including product search,
quantity management, shopping cart operations,
promo code application, checkout, order
confirmation and offers page functionality.

However, validation and data consistency issues
require further investigation, particularly
during final order submission.

The successful automation results demonstrate
that the selected automated scenarios work
as expected under the tested conditions.

They do not establish that the entire
application is defect-free or production-ready.

The assessment provides a structured foundation
for defect investigation, application improvement,
retesting and future regression testing.

---

## Final Project Status

| Module | Manual Testing | Automation Testing | Status |
|---|---|---|---|
| Module 1: Product Search | Completed | 6/6 Passed | Completed |
| Module 2: Product Listing and Quantity Management | Completed | 4/4 Passed | Completed |
| Module 3: Shopping Cart | Completed | 4/4 Passed | Completed |
| Module 4: Promo Code and Discount | Completed | 4/4 Passed | Completed |
| Module 5: Checkout and Order Placement | Completed | 4/4 Passed | Completed |
| Module 6: Offers and Product Sorting | Completed | 3/3 Passed | Completed |

## Final Assessment Statistics

| Metric | Final Result |
|---|---:|
| Total Modules | 6 |
| Modules Completed | 6 |
| Overall Assessment Completion | 100% |
| Total Manual Test Cases | 105 |
| Manual Passed | 90 |
| Manual Failed | 14 |
| Manual Blocked | 1 |
| Manual Pass Rate | 85.71% |
| Total Defect Records | 15 |
| Total Automated Test Cases | 25 |
| Automation Passed | 25 |
| Automation Failed | 0 |
| Automation Pass Rate | 100% |
| Automation Coverage | 23.81% |
| Module-wise Excel Workbooks | 6 |
| Module-wise HTML Reports | 6 |
| Combined HTML Report | 1 |

**Overall Module Completion: 100% (6/6)**

**Assessment Status: Completed**

All planned manual testing, automation implementation,
automation execution, test documentation and report
generation activities have been completed.

Outstanding defects, the blocked responsive testing
scenario and documented business assumptions remain
subject to further investigation.

**Assessment Completion Date: 30 November 2026**