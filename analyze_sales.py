# analyze_sales.py
# Run: python analyze_sales.py --csv sales_sample.csv
# Prints summaries and saves charts to ./charts/
import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

def load_data(csv_path: Path, fallback: Path) -> pd.DataFrame:
    if csv_path and csv_path.exists():
        df = pd.read_csv(csv_path, parse_dates=['date'])
        if not df.empty:
            print(f"✅ Loaded: {csv_path} (rows={len(df)})")
            return df
        else:
            print("⚠ Provided CSV is empty — using fallback sample")
    else:
        print("⚠ CSV not found — using fallback sample")
    df = pd.read_csv(fallback, parse_dates=['date'])
    print(f"✅ Loaded fallback sample: {fallback} (rows={len(df)})")
    return df

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", type=str, default="sales_sample.csv", help="Path to your CSV file")
    args = parser.parse_args()

    csv = Path(args.csv)
    fallback = Path(r"/mnt/data/vscode_sales_analysis/sales_sample.csv")
    df = load_data(csv, fallback)

    # Clean/prepare
    df = df.dropna(subset=['date','region','product','units_sold','unit_price'])
    df['units_sold'] = pd.to_numeric(df['units_sold'], errors='coerce').fillna(0).astype(int)
    df['unit_price'] = pd.to_numeric(df['unit_price'], errors='coerce')
    df['discount_pct'] = pd.to_numeric(df.get('discount_pct', 0), errors='coerce').fillna(0.0)
    if 'revenue' not in df.columns:
        df['revenue'] = df['units_sold'] * df['unit_price'] * (1 - df['discount_pct'])
    df['month'] = pd.to_datetime(df['date']).dt.to_period('M').dt.to_timestamp()

    # Aggregations
    rev_by_region = df.groupby('region', as_index=False)['revenue'].sum().sort_values('revenue', ascending=False)
    rev_by_month = df.groupby('month', as_index=False)['revenue'].sum().sort_values('month')
    rev_by_product = df.groupby('product', as_index=False)['revenue'].sum().sort_values('revenue', ascending=False).head(10)

    # Print tables
    print("\n=== Revenue by Region ===")
    print(rev_by_region.to_string(index=False))
    print("\n=== Revenue by Month ===")
    print(rev_by_month.to_string(index=False))
    print("\n=== Top 10 Products by Revenue ===")
    print(rev_by_product.to_string(index=False))

    # Charts
    charts = Path("charts"); charts.mkdir(exist_ok=True)
    plt.figure(); plt.plot(rev_by_month['month'], rev_by_month['revenue'])
    plt.title('Revenue by Month'); plt.xlabel('Month'); plt.ylabel('Revenue')
    plt.xticks(rotation=45); plt.tight_layout(); plt.savefig(charts/'revenue_by_month.png', dpi=150); plt.show()

    plt.figure(); plt.bar(rev_by_region['region'], rev_by_region['revenue'])
    plt.title('Revenue by Region'); plt.xlabel('Region'); plt.ylabel('Revenue')
    plt.tight_layout(); plt.savefig(charts/'revenue_by_region.png', dpi=150); plt.show()

    plt.figure(); plt.bar(rev_by_product['product'], rev_by_product['revenue'])
    plt.title('Top 10 Products by Revenue'); plt.xlabel('Product'); plt.ylabel('Revenue')
    plt.xticks(rotation=45, ha='right'); plt.tight_layout(); plt.savefig(charts/'top_products_by_revenue.png', dpi=150); plt.show()

    # Exports
    rev_by_region.to_csv('summary_revenue_by_region.csv', index=False)
    rev_by_month.to_csv('summary_revenue_by_month.csv', index=False)
    rev_by_product.to_csv('summary_top10_products.csv', index=False)
    print("\nSaved summary CSVs and charts/*.png")

if __name__ == "__main__":
    main()
