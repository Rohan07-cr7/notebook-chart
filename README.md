# Task 5: Data Analysis on CSV Files (VS Code)

**Objective**: Analyze sales data using Pandas (groupby, sum) and plot charts.

## Quick Start (Notebook)
1. Install Python 3.10+ and VS Code.
2. Install VS Code extensions: **Python** and **Jupyter**.
3. Create/activate a virtual env (recommended):
   - Windows: `py -m venv .venv` then `.\.venv\Scripts\Activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. `pip install -r requirements.txt`
5. Open `Sales_Analysis_VSCode.ipynb` in VS Code **Notebook** mode (not text).
6. Run cells from top to bottom. If your CSV is missing, the notebook auto-uses the sample.

## Quick Start (Python Script)
1. `pip install -r requirements.txt`
2. Run with your file (or the sample):
   - `python analyze_sales.py --csv sales_sample.csv`
3. See printed summaries in the terminal, and charts saved to `./charts`.

## Expected CSV Columns
`order_id, date, region, category, product, units_sold, unit_price, discount_pct, revenue`
- `date` must be parseable like `YYYY-MM-DD`.
- If `revenue` is missing, it is computed automatically.

## Outputs
- Charts: `charts/revenue_by_month.png`, `charts/revenue_by_region.png`, `charts/top_products_by_revenue.png`
- Tables: `summary_revenue_by_region.csv`, `summary_revenue_by_month.csv`, `summary_top10_products.csv`
