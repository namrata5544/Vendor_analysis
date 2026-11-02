# Vendor Performance Analysis & Dashboard

This project focuses on analyzing vendor and brand performance using transactional sales and purchase data.  
The objective is to transform raw data into meaningful business insights and present them through a clean, interactive Power BI dashboard.

The project follows an end-to-end analytics workflow:
data ingestion → transformation → analysis → visualization.

---

## Problem Statement

Businesses often struggle to identify:
- Which vendors and brands drive the most revenue
- Which products have low sales but high profit margins
- How purchase concentration is distributed across vendors
- Where pricing or promotional strategies can improve performance

This project addresses these questions using structured data analysis and visualization.

---

## Tools & Technologies Used

- Python (Pandas, NumPy, Matplotlib, Seaborn)
- PostgreSQL (pgAdmin4)
- Power BI Desktop
- Jupyter Notebook

---

## Data Workflow

1. Raw CSV files are ingested using Python.
2. Data is cleaned, aggregated, and transformed in Pandas.
3. Key analytical tables are generated:
   - Vendor Sales Summary
   - Brand Performance
   - Purchase Contribution
4. Final datasets are stored in PostgreSQL.
5. Power BI connects directly to PostgreSQL for dashboard creation.

---

## Key Metrics Calculated

- Total Sales ($)
- Total Purchase ($)
- Gross Profit
- Profit Margin (%)
- Sales to Purchase Ratio
- Stock Turnover
- Unsold Capital
- Purchase Contribution (%)

---

## Analysis Performed

### Vendor Analysis
- Top vendors by total sales
- Purchase contribution of top vendors
- Identification of low-performing vendors

### Brand Analysis
- Top brands by sales
- Brands with low sales but high profit margins
- Identification of brands needing pricing or promotional adjustments

### Statistical & Visual Analysis
- Distribution plots for numerical variables
- Correlation heatmap
- Scatter plots to detect performance clusters and outliers
- Pareto (80/20) analysis using cumulative contribution

---

## Dashboard Overview (Power BI)

The Power BI dashboard includes:
- KPI cards for high-level metrics
- Donut chart for purchase contribution
- Bar charts for top vendors and brands
- Scatter plot highlighting brands with optimization potential
- Filters for interactive exploration

The dashboard is designed to support business decision-making.

---

## Key Insights

- A small number of vendors contribute a large portion of total purchases.
- Several brands show high profit margins despite low sales, indicating potential for targeted promotions.
- Negative profit margins highlight pricing or cost inefficiencies.
- Purchase concentration risk is visible through Pareto analysis.

---

## Project Structure

- notebooks/        → Data ingestion, cleaning, EDA
- sql/              → PostgreSQL queries and views
- powerbi/          → Dashboard file
- data/             → Raw CSV files
- README.md

---

## Future Improvements

- Automate refresh using scheduled database jobs
- Add time-based trend analysis
- Implement forecasting models
- Deploy dashboard using Power BI Service

---

## Conclusion

This project demonstrates an end-to-end data analytics pipeline combining Python, SQL, and Power BI.  
It reflects real-world business analysis practices and is suitable for roles in data analysis, business intelligence, and product analytics.
