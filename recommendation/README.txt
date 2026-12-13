RETAIL SALES & MARGIN PROJECT — TASK 04
================================================

Purpose
Present three ranked, quantified margin-improvement recommendations using the supplied fictional retail practice dataset.

Files
- Decision_Memo.pdf / Decision_Memo.docx: decision-ready summary and assumptions.
- Retail_Margin_Presentation.pptx: presentation for review.
- KPI_Dashboard.xlsx: KPI summary, category/region/monthly analyses, recommendations, validation, and cleaned data.
- original_retail_sales_raw.csv: unchanged supplied raw data copy.
- cleaned_retail_sales.csv: exact duplicates removed, category/region labels standardized, derived revenue/cost/gross profit/margin fields added.
- data_dictionary.csv: supplied field definitions.
- validation_evidence.csv and validation_template_completed.csv: three completed validation cases.
- category_performance.csv, region_performance.csv, monthly_performance.csv, ranked_recommendations.csv: flat analysis outputs.
- *_chart.png: charts used in the report/presentation.
- analysis.py: reproducible analysis pipeline.
- requirements.txt: Python packages used.

Data preparation
1. Input contains 525 rows and 8 fields.
2. Removed 25 exact duplicate rows, leaving 500 unique records.
3. Standardized category and region text by trimming whitespace and title-casing.
4. Parsed dates; 10 dates were invalid and are excluded only from monthly trend analysis.
5. 8 unique rows have missing unit_price. These rows are not imputed and are excluded from financial KPIs.
6. Financial KPI calculations use 492 records with valid unit_price.

Core formulas
Revenue = quantity × unit_price
Cost = quantity × unit_cost
Gross profit = revenue − cost
Gross margin % = gross profit ÷ revenue × 100
Return rate = returned records ÷ financially usable records × 100

Observed baseline
Revenue: $774,330.00
Cost: $501,545.52
Gross profit: $272,784.48
Gross margin: 35.23%
Returned records: 40 (8.13%)

Ranked illustrative scenarios
1. Reduce avoidable returns: $5,339.08; assumes 25% of gross profit associated with returned records can be recovered.
2. Reduce non-returned variable costs by 1%: $4,651.12; assumes volumes and prices unchanged.
3. Improve Office category price realization by 2% on non-returned sales: $3,546.40; assumes no volume loss.

Limitations
- The dataset is fictional and not a real client engagement.
- A returned flag is supplied, but refund amount, reason, reverse-logistics expense and timing are not. Return savings are therefore a scenario proxy, not measured realized savings.
- No elasticity, competitor price, supplier contract, labor, overhead or implementation-cost data is supplied.
- Price and cost scenarios assume no change in sales volume; validate with controlled pilots before action.
- Exact repeated rows were treated as duplicate records and removed; if they represented legitimate repeated line items, this assumption should be revisited.
- Gross profit is not net profit; excludes overhead, tax, shipping and other operating expenses.

Reproduction
Run: python analysis.py
Install: pip install -r requirements.txt
All calculations use local files only. No external account or production system is accessed.
