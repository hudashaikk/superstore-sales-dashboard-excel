# Build guide: Superstore Sales Dashboard in Excel

**Time:** about 6-8 hours, easy to split into 3-4 short sessions (save often).
**Needs:** Microsoft Excel 2016 or newer (Microsoft 365 is best). Power Query, the Data Model and Slicers must be available.
If you only have WPS or another office app, use **Excel for the web** (free with a Microsoft account). It supports PivotTables, charts and slicers, but Power Query is limited there. Tell me if you get stuck and I'll give you a workaround.

**Final file name:** `dashboard/Superstore_Sales_Dashboard.xlsx` with three sheets: `Data`, `Calc`, `Dashboard`.

---

## Phase 0: Get the data (10 minutes)
1. Sign in to kaggle.com (free), search for **"Superstore Sales Dataset"** and download **`Sample - Superstore.csv`** (about 9,994 rows and 21 columns, orders from 2014-2017).
2. Put it in the project's `data` folder.
3. Sanity check: in Excel (or with the Python script in Phase 6), the columns should include Order ID, Order Date, Ship Mode, Segment, Region, State, Category, Sub-Category, Sales, Quantity, Discount, Profit.

## Phase 1: Import and clean with Power Query (45 minutes)
1. Excel: **Data > Get Data > From File > From Text/CSV**, pick the file.
2. If you see strange characters in names, set **File Origin** to `1252: Western European (Windows)`.
3. Click **Transform Data** to open Power Query.
4. **Set data types** (click the icon at the left of each column header):
   - `Order Date`, `Ship Date`: **Date**. If dates turn into errors, right-click the column > Change Type > **Using Locale...** > Date > English (United States).
   - `Postal Code`: **Text** (so leading zeros are not lost).
   - `Sales`, `Profit`, `Discount`: **Decimal Number**. `Quantity`, `Row ID`: **Whole Number**.
5. **Clean:** select all text columns > Transform > Format > **Trim**. Then check **Home > Remove Rows > Remove Duplicates** on `Row ID` (there should be none).
6. **Add columns** (Add Column > Custom Column). Paste each formula:

| New column | Formula |
|---|---|
| `Order Year` | `Date.Year([Order Date])` |
| `Order Month No` | `Date.Month([Order Date])` |
| `Year-Month` | `Date.ToText([Order Date], "yyyy-MM")` |
| `Ship Days` | `Duration.Days([Ship Date] - [Order Date])` |
| `Discount Band` | `if [Discount] = 0 then "1. No discount" else if [Discount] <= 0.2 then "2. Low (up to 20%)" else if [Discount] <= 0.4 then "3. Medium (21-40%)" else "4. High (over 40%)"` |

7. Change the new columns' types: `Order Year`, `Order Month No`, `Ship Days` to Whole Number; the others to Text.
8. **Home > Close & Load To...** > **Table**, **New worksheet**, and tick **Add this data to the Data Model**.
9. Rename the sheet to **`Data`** and the table (Table Design tab) to **`tblSales`**.

## Phase 2: KPI definitions (read once)
| KPI | Definition |
|---|---|
| Sales | Sum of `Sales` |
| Profit | Sum of `Profit` |
| Profit Margin | Profit / Sales |
| Orders | Distinct count of `Order ID` |
| Avg Order Value | Sales / Orders |
| Avg Ship Days | Average of `Ship Days` |

## Phase 3: Create the measures (10 minutes)
1. Insert a PivotTable: click inside `tblSales` > **Insert > PivotTable > From Table/Range**, put it on a **new sheet named `Calc`**, tick **Add this data to the Data Model**.
2. In the PivotTable Fields list, right-click **`tblSales`** > **Add Measure** and create:
   - **Profit Margin**: `=SUM(tblSales[Profit])/SUM(tblSales[Sales])` (format: Percentage, 1 decimal)
   - **Orders**: `=DISTINCTCOUNT(tblSales[Order ID])` (format: Number, 0 decimals)
   - **Avg Order Value**: `=SUM(tblSales[Sales])/DISTINCTCOUNT(tblSales[Order ID])` (format: Currency)
3. If "Add Measure" is missing in your Excel, tell me which version you have and I'll give you a fallback.

## Phase 4: Build the PivotTables on the `Calc` sheet (1.5-2 hours)
**Tip:** build the first PivotTable, then **copy and paste it** elsewhere on the sheet and change its fields. Copies share the same data, so one slicer can control all of them. Leave 3-4 empty columns between pivots so they can't overlap.

| # | PivotTable | Rows | Values | Used for |
|---|---|---|---|---|
| P1 | KPIs | (none) | Sales, Profit, Profit Margin, Orders, Avg Order Value | KPI cards |
| P2 | Monthly trend | `Year-Month` | Sales, Profit | Line chart |
| P3 | Category performance | `Category` > `Sub-Category` | Sales, Profit, Profit Margin | Bar chart (profit by sub-category) |
| P4 | Region | `Region` | Sales, Profit | Column chart |
| P5 | Top 10 states | `State` (filter: Top 10 by Sales) | Sales | Bar chart |
| P6 | Discount impact | `Discount Band` | Sales, Profit, Profit Margin | Column chart (margin by band) |
| P7 | Top 10 customers | `Customer Name` (filter: Top 10 by Sales) | Sales, Profit | Bar chart |
| P8 | Segment | `Segment` | Sales | Donut or bar chart |

Format numbers as you go (right-click a value > Value Field Settings > Number Format).

## Phase 5: Build the dashboard (2 hours)
1. Add a sheet named **`Dashboard`**. Turn off gridlines (View > uncheck Gridlines). Use one colour scheme (for example, dark blue for sales, orange or green for profit, red for losses).
2. **Title bar** at the top: "Superstore Sales Dashboard (2014-2017)".
3. **KPI cards** (5 merged cells in a row): each cell links to the P1 pivot with `=GETPIVOTDATA("Sales",Calc!$A$3)` (click the cell in the pivot while typing `=` and Excel writes it for you). Give each card a big font, a light fill and a small label above it. KPI cards must come from a pivot connected to your slicers, otherwise they won't change when you click a slicer.
4. **Charts:** click inside a pivot > **PivotTable Analyze > PivotChart**, then cut and paste the chart onto the Dashboard sheet.
   - P2: **Line** chart, sales and profit by month.
   - P3: **Clustered bar**, profit by sub-category. Right-click the bars > Format Data Series > tick **Invert if negative** and set the negative colour to red.
   - P4: **Column** chart, sales and profit by region.
   - P5: **Bar** chart, top 10 states by sales.
   - P6: **Column** chart, profit margin by discount band.
   - P7 and P8: optional, add them if space allows.
   Remove field buttons (right-click chart > Hide All Field Buttons), add clear titles, delete the legend if there is only one series, and show data labels only where they help.
5. **Slicers** (click inside P1 > **PivotTable Analyze > Insert Slicer**): `Order Year`, `Region`, `Category`, `Segment`. Then right-click each slicer > **Report Connections** and **tick every pivot (P1 to P8)**. Also add a **Timeline** on `Order Date` if you like.
6. **Test it:** click 2024-style filters like Year = 2016 and Region = West. All KPI cards and charts should change at once. If one doesn't, its pivot isn't connected (see Report Connections).
7. Add a small text box at the bottom: "Source: Superstore sample dataset | Built with Excel (Power Query, PivotTables, Slicers)".

## Phase 6: Validate your numbers (15 minutes)
1. In Command Prompt in the project folder:
   ```
   pip install -r requirements.txt
   python python\validate_kpis.py "data\Sample - Superstore.csv"
   ```
2. Compare with the dashboard (with no slicers selected): total sales, profit, margin, orders, customers, and the Category and Region tables. They must match.
3. If you downloaded the common 9,994-row version, expect total sales of about **2,297,200** and total profit of about **286,397** (a quick sanity check from the widely used version of this dataset; if yours differs, you may have a different version).
4. If anything is off, usually the cause is dates read in the wrong format, duplicate rows, or a pivot with a filter left on.

## Phase 7: Insights and publish (1.5 hours)
1. Take a screenshot of the full dashboard (Win + Shift + S) with no filters. Also take 2-3 screenshots with filters, for example Year = 2017, or Category = Furniture. Save them in `docs\screenshots`.
2. Use the validation script's output and the dashboard to answer the questions in `docs\insights.md`, and write each finding as: **what you found, why it matters, what to do.**
3. Fill in the README placeholders.
4. Save the workbook as `dashboard\Superstore_Sales_Dashboard.xlsx` (about 2-3 MB is fine for GitHub).
5. Push to GitHub (same steps as project 1) as a new repository named `superstore-sales-dashboard-excel`.

## Common problems
| Problem | Fix |
|---|---|
| A slicer doesn't change a chart | Right-click the slicer > Report Connections > tick that pivot |
| Dates show as numbers like 42500 | Format the column as Date, or fix the type in Power Query |
| `Profit Margin` shows the wrong value | Use the measure from Phase 3, not an average of percentages |
| Excel is slow | Close other programs, turn off Automatic calculation (Formulas > Calculation Options), and save often |
| Pivot overwritten by another pivot | Leave empty columns between pivots, or move them to separate areas of `Calc` |
