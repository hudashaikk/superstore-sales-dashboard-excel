# Superstore Sales Dashboard (Excel)

An interactive sales and profit dashboard built in **Microsoft Excel** from the Superstore sample dataset (about 10k order lines, 2014-2017). It uses **Power Query** for cleaning, **PivotTables and the Data Model** for analysis, and **slicers** for interactive filtering.

![Dashboard](docs/screenshots/dashboard_overview.png)

## Business problem
Management wants one place to track sales and profit, see which products, regions and customers drive results, and understand where discounts are eroding profit.

## Dataset
Superstore Sales Dataset (Kaggle), file `Sample - Superstore.csv`: orders, customers, products, region, sales, quantity, discount and profit.

## Tools and skills shown
- **Power Query:** import and clean the data (types, trimming, duplicate check)
- **PivotTables and PivotCharts:** sales, profit, category, sub-category, region, segment and product analysis
- **Dashboard design:** KPI cards, 7 charts and interactive slicers, with one colour scheme and one font
- **Validation:** a Python script (`python/validate_kpis.py`) that cross-checks the Excel numbers; the output is saved in `docs/validation_output.txt`

## KPIs
Total Sales, Total Profit, Total Orders, Units Sold and Profit Margin.

## Key insights
- **$2.30M in sales, $286K profit, a 12.47% margin** across 5,009 orders and 793 customers (2014-2017).
- **Discounts over 20% destroy profit:** those items lose a combined $135K (about 47% of total profit), while undiscounted sales earn a 29.5% margin.
- **Furniture is the weak category:** 2.5% margin versus about 17% for Technology and Office Supplies. Tables (-$17.7K) and Bookcases (-$3.5K) lose money.
- **Five of the ten biggest states lose money** (Texas, Ohio, Pennsylvania, Illinois, Florida), a combined -$74K, while California and New York produce 52% of profit.
- **Central is the weakest region** at a 7.9% margin, against 14.9% for the West.
- **Profit grew faster than sales:** sales +51% and profit +89% from 2014 to 2017.

Full write-up: [docs/insights.md](docs/insights.md)

## Recommendations
1. Cap discounts at about 20% unless approved, because heavily discounted items lose money.
2. Reprice or cut discounts on Tables and Bookcases, and review Furniture margins.
3. Investigate the loss-making states and the Central region, starting with their discount levels.

## How to use the dashboard
1. Open `dashboard/Superstore_Sales_Dashboard.xlsx` in Excel.
2. Use the slicers to filter the charts and KPIs.
3. To rebuild it yourself, follow [docs/build_guide.md](docs/build_guide.md).

## Project structure
```
superstore-sales-dashboard-excel/
├── dashboard/Superstore_Sales_Dashboard.xlsx
├── docs/
│   ├── build_guide.md
│   ├── insights.md
│   ├── validation_output.txt
│   └── screenshots/dashboard_overview.png
├── python/validate_kpis.py
├── data/README.txt
└── requirements.txt
```

## Limitations
Superstore is a fictional sample dataset. Profit is as reported, and the discount findings show association, not proof of cause.

## What I learned
- Cleaning and typing data with Power Query instead of by hand
- Dividing total profit by total sales instead of averaging percentages
- Designing a dashboard for readability: one colour scheme, one font, aligned panels
- Validating a dashboard against an independent calculation
