# Superstore Business Intelligence Dashboard

A portfolio-ready BI project demonstrating data cleaning, KPI development, exploratory analysis, SQL, and an interactive Streamlit dashboard.

> **Data transparency:** The included CSV is a deterministic **synthetic demonstration dataset** generated for this repository. It follows the common Superstore column structure but is not the original Tableau Sample Superstore dataset and does not represent real business transactions. Replace it with your internship-provided dataset before submitting if your program requires that exact source.

## Dashboard preview

![Monthly sales trend](outputs/figures/monthly_sales_trend.png)
![Sales by category](outputs/figures/sales_by_category.png)
![Profit by region](outputs/figures/profit_by_region.png)

## Project objectives
- Track revenue, profit, distinct orders, customers, and profit margin.
- Compare category and regional performance.
- Monitor monthly sales trends.
- Identify top customers by sales.
- Provide interactive filters for category, region, segment, and order date.

## Tools
Python, Pandas, NumPy, Matplotlib, Plotly, Streamlit, Jupyter Notebook, SQL, Git and GitHub.

## Repository structure
```text
Superstore_BI_GitHub_Project/
├── dashboard/app.py
├── data/
│   ├── raw/superstore_demo_synthetic.csv
│   └── processed/superstore_cleaned.csv
├── docs/data_dictionary.md
├── notebooks/superstore_analysis.ipynb
├── outputs/figures/
├── scripts/analyze_superstore.py
├── sql/business_queries.sql
├── requirements.txt
└── README.md
```

## Run the project locally
1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Rebuild cleaned data and KPI summary:
   ```bash
   python scripts/analyze_superstore.py
   ```
6. Launch the interactive dashboard:
   ```bash
   streamlit run dashboard/app.py
   ```

The dashboard opens in your browser. Use the sidebar filters to explore the data and the download button to export the filtered rows.

## KPI snapshot (included synthetic demo data)
| KPI | Value |
|---|---:|
| Rows | 1,200 |
| Total Sales | $69,297.56 |
| Total Profit | $6,243.26 |
| Distinct Orders | 642 |
| Unique Customers | 150 |
| Profit Margin | 9.0% |

These figures describe only the included synthetic demo data. They will change when you replace it with the internship dataset.

## Key analysis views
- Sales by category
- Sales by region
- Profit by category and region
- Monthly sales trend
- Top 10 customers
- Interactive filtered order table and CSV export

## Using the internship-provided dataset
The dashboard expects fields such as `Sales`, `Profit`, `Order ID`, `Customer ID`, `Category`, `Region`, and `Order Date`. If your file uses the same field names, upload it from the dashboard sidebar. For reproducible project results, replace the demo CSVs and rerun the analysis script. Keep the source file's license and attribution with your repository.

## Limitations and next steps
- This is a demonstration project; the included data is synthetic.
- The app is an interactive dashboard, while the static PNGs are preview charts.
- Add a published Looker Studio/Tableau link only after you have created and tested that report.
- Further work: connect a live database, add automated data-quality tests, and deploy the Streamlit app.

## Author
Add your name and contact/profile links here before publishing.
