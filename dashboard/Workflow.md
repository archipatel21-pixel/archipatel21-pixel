# Original-to-output workflow

1. **Receive inputs:** retail-sales-raw.csv, data-dictionary.csv, validation-template.csv and dashboard-validation.xlsx.
2. **Preserve originals:** copy the supplied source files unchanged into `input/`.
3. **Profile:** inspect row/column counts, missing values, invalid dates, repeated identifiers, region/category labels and return flags.
4. **Prepare:** parse dates; trim and title-case region/category labels; convert numeric fields; retain every source row; create a month field and calculation columns.
5. **Calculate:** calculate net sales, COGS, gross profit, margin and return rate using the documented definitions.
6. **Reconcile:** independently aggregate the full dataset and each region/month combination; store results in the Excel workbook.
7. **Build dashboard:** embed the practice data in a local HTML dashboard with region/month selectors, four KPI cards, monthly trend, category profit and regional comparison.
8. **Validate:** compare the dashboard calculations to independent calculations for normal, filtered, no-data and unsupported-filter cases.
9. **Document:** record assumptions, data-quality treatments, setup, limitations and evidence.
