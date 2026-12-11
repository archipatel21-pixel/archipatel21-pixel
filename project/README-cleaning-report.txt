SWYNEX DATA ANALYST INTERNSHIP — TASK 01
CLEAN TRANSACTION RECORDS
=====================================

Purpose
-------
Clean the supplied fictional retail transaction records according to the SWYNEX Task Brief and Learning Guide.

Supplied inputs used
--------------------
- retail-sales-raw.csv (525 rows, 8 fields)
- data-dictionary.xlsx (field meanings and units)
- validation-template.csv (test structure)
- Task Brief, Learning Guide and Submission Checklist PDFs

No external data, live accounts, production systems, or real customer data were used.
The only synthetic input is the isolated validation test row SYN-TEST-001; it is not included in the cleaned retail dataset.

Tools
-----
Python with pandas and NumPy. The original raw CSV was read only and not overwritten.

Cleaning workflow and observed results
---------------------------------------
1. Read the original source: 525 rows.
2. Removed 25 exact duplicate rows, keeping the first copy.
3. After deduplication: 500 rows.
4. Strictly parsed dates using YYYY-MM-DD. 10 rows had invalid dates.
5. Found 8 rows with missing unit_price.
6. Quarantined 17 rows with invalid dates and/or missing unit_price.
7. Accepted 483 rows into the clean output.
8. Normalized category labels by trimming whitespace and standardizing capitalization.
9. Calculated net_sales = quantity × unit_price for accepted, non-returned records. Returned records have net_sales = 0.00.
10. Final accepted non-returned records: 444; accepted returned records: 39.
11. Total net_sales across accepted, non-returned records: 699180.00 (currency unit not specified in the supplied dictionary).

Reconciliation
--------------
Input rows = exact duplicates removed + quarantined rows + accepted rows
525 = 25 + 17 + 483

Assumptions and decisions
-------------------------
- A duplicate means an exact match across all 8 original fields. Keep the first occurrence only.
- Repeated order IDs were reviewed. In this supplied dataset, after exact duplicate removal, accepted order IDs are unique.
- Dates must strictly match YYYY-MM-DD. Invalid dates are not guessed or corrected.
- Rows with missing unit_price are quarantined; no price is imputed.
- If a row has both an invalid date and missing price, it is quarantined once and both reasons are recorded.
- Category labels are cleaned only by trimming surrounding whitespace and applying title case.
- Returned rows are retained if otherwise valid, but excluded from net sales by setting net_sales to 0.00.
- The source has no currency field, so no currency symbol or currency conversion is applied.

Validation
----------
See validation-results.csv. It records expected result, observed result, pass/fail and evidence for:
- Normal supplied input
- Empty input
- Synthetic constraint violation
- Clean-output integrity

Limitations
-----------
- This is a fictional practice dataset, not a real client dataset.
- The supplied data dictionary defines field meanings but does not specify currency.
- No missing prices or invalid dates were repaired because the source does not provide authoritative replacement values.
- Exact duplicate removal does not determine whether non-identical records with a repeated order ID should be merged; none remain in the accepted output after the documented exact-deduplication step.

Reproducibility
---------------
Run:
    python clean_transactions.py retail-sales-raw.csv

The script writes the clean CSV, quarantine CSV, exact-duplicates CSV, quality log and validation results in the same directory.
