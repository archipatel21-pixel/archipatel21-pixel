# Retail Sales & Margin Analysis — Task 02

## Deliverables
- `Retail_Sales_Analysis.xlsx` — workbook with executive summary, monthly/category/region summaries, detailed cross-tabs, cleaned data, raw input, audit, validation and methodology.
- `Findings_Report.docx` — written findings and reproducibility notes.
- `retail-sales-raw_original.csv` — original supplied input (unchanged).
- `retail-sales-raw_working-copy.csv` — separate working copy of input.
- `retail-sales-cleaned.csv` — cleaned analysis rows and calculated measures.
- `data-dictionary.csv` — supplied field definitions.
- `data-quality-audit.csv` — exclusions and treatments.
- `validation-results.csv` — three validation cases.
- `analysis.py` — reproducible analysis script.

## Results
- Raw rows: 525
- Exact duplicate rows removed: 25
- Additional rows excluded after deduplication: 17
- Valid analyzed rows: 483
- Net sales: 699,180.00
- Gross profit: 244,662.88
- Gross margin: 34.99%
- Return rate: 8.07%

## Method
1. Remove exact duplicate rows, keeping the first.
2. Standardize region/category by trimming whitespace and title-casing.
3. Exclude unparseable dates, missing unit_price, missing key labels/IDs, and rows violating numeric/return-flag constraints.
4. For returned=0, calculate quantity × unit_price and quantity × unit_cost. For returned=1, both contributions are zero.
5. Gross profit = net sales − cost. Margin = gross profit/net sales (N/A if denominator is zero).
6. Return rate = returned valid transactions / all valid transactions.
7. Aggregate by month, category, region and combinations.

## Limitations and assumptions
- Fictional practice data only.
- Missing unit_price is not imputed.
- Exact duplicate records are treated as accidental duplicates.
- Currency is not identified in the source; currency formatting in the workbook is illustrative only.
- Tax, discounts, shipping, and inventory timing are not provided.

## Run
Install dependencies: `pip install pandas numpy openpyxl python-docx`
Then run: `python analysis.py`
