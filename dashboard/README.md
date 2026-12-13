# Retail Sales – Management KPI Dashboard (Task 03)

## Project overview
This is a simulated retail profitability project for the Data Analyst Internship. It uses the supplied practice dataset and creates a local interactive dashboard with region/month filters, KPI cards, monthly trend, category profitability and regional comparison.

## Files
- `input/retail-sales-raw-original.csv` – unchanged supplied source (525 rows, 8 columns).
- `input/data-dictionary.csv` – supplied field dictionary.
- `input/validation-template-original.csv` and `input/dashboard-validation-template-original.xlsx` – supplied blank templates.
- `output/retail-sales-working.csv` – normalized working data with calculation columns and quality flags.
- `output/management-kpi-dashboard.html` – interactive dashboard; open in a modern browser. No installation or internet connection is required.
- `output/KPI_Reconciliation.xlsx` – KPI totals, monthly/region/category summaries, filter combinations, validation and data quality.
- `output/validation-results.csv` and `output/validation-template-completed.csv` – completed validation records.
- `output/data-quality-report.csv` – source quality findings and treatments.
- `evidence/` – static chart evidence for the report.
- `documentation/Project_Report.pdf` – printable project report.

## KPI definitions and assumptions
1. Net Sales = sum(quantity × unit_price) for non-returned rows (`returned = 0`) where unit_price is present.
2. Cost of Goods Sold = sum(quantity × unit_cost) for the same eligible non-returned rows.
3. Gross Profit = Net Sales − Cost of Goods Sold.
4. Margin % = Gross Profit ÷ Net Sales × 100 (0 when net sales is zero).
5. Return Rate = returned rows (`returned = 1`) ÷ all filtered source rows × 100.
6. Currency is displayed as INR (₹), consistent with the project being prepared for an Indian context; the source itself does not specify a currency code, so this is a presentation convention and should be confirmed by the reviewer.

## Data preparation
- All 525 source records are retained.
- Region and category labels are trimmed and title-cased (e.g. `home ` → `Home`).
- Dates are parsed; invalid dates are retained as `Unknown date` and excluded from monthly trend/date-range calculations.
- Missing unit prices are retained and counted, but excluded from monetary KPI calculations because revenue cannot be calculated reliably.
- Returned rows are excluded from net sales and COGS. They remain in the return-rate numerator and denominator.
- Duplicate order IDs are not removed because the input does not establish that order_id is a unique row key; repeated IDs may represent multiple lines/records.

## How to run
1. Extract the submission ZIP or open the folder.
2. Open `output/management-kpi-dashboard.html` in Chrome, Edge or Firefox.
3. Use the Region and Month dropdowns. Select Reset filters to restore the full dataset.
4. Open `output/KPI_Reconciliation.xlsx` in Excel or LibreOffice to review calculated totals and validation sheets.

## Reconciliation note
The supplied files include a blank Task 03 dashboard-validation workbook, but no Task 02 output/results. Therefore, the workbook reconciles dashboard figures to independently recomputed totals from the supplied raw CSV. It does not claim a Task 02-to-Task 03 comparison. Insert Task 02 approved totals if your instructor provides them.

## Validation
See `output/validation-results.csv` and the `Validation` sheet in the workbook. The tests cover a normal all-data case, a manually reproducible North/January 2026 subset, a no-data filter state and an unsupported region constraint. The no-data and invalid-filter tests are handled in the dashboard logic and selector options.

## Limitations
- Source file does not specify currency; ₹ is a stated display convention, not a source fact.
- No Task 02 totals were supplied, so cross-task reconciliation is pending those figures.
- The source contains invalid dates and missing unit prices; the documented treatments affect date charts and monetary totals.
- The dashboard is a local HTML deliverable, not a hosted Power BI/Tableau report.

## Original-to-output workflow
See `documentation/workflow.md`.
