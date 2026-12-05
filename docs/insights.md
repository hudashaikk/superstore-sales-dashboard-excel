# Insights & Recommendations

Superstore sample dataset (a US retailer), 2014-2017. All money is in US dollars. Every number below comes from the dashboard and from `python/validate_kpis.py` (the output is saved in `docs/validation_output.txt`), and the two agree.

## Questions the dashboard answers
1. How big is the business, and how profitable is it?
2. How do sales and profit change over time?
3. Which categories and sub-categories make money, and which lose money?
4. Which regions and states perform best and worst?
5. How do discounts affect profit?
6. Which customer segments matter most?
7. How fast does each ship mode deliver?

## Overview
- **$2,297,200.86** in sales and **$286,397.02** in profit across **5,009 orders** and **37,873 units**, a **12.47%** profit margin.
- **793 customers** placed those orders, about 6.3 orders each over four years (about $2,897 in sales per customer), so this is a repeat-buying customer base.
- Average order value is **$458.61**.

## Trend by year
| Year | Sales | Profit | Margin | Orders |
|---|---|---|---|---|
| 2014 | $484,248 | $49,544 | 10.23% | 969 |
| 2015 | $470,533 | $61,619 | 13.10% | 1,038 |
| 2016 | $609,206 | $81,795 | 13.43% | 1,315 |
| 2017 | $733,215 | $93,439 | 12.74% | 1,687 |

- Sales grew **51%** from 2014 to 2017 (+20% in 2017 alone), and profit grew **89%**, so profit grew faster than sales.
- Margin improved from 10.2% (2014) to 12.7% (2017), but slipped slightly from the 2016 peak of 13.4%.

## Products
- **Technology** has the most sales ($836K, 36% of the total) and the best margin (**17.4%**). **Office Supplies** is close behind at **17.0%**.
- **Furniture** is the second-largest category in sales ($742K) but earns only **2.5%** margin and just **6%** of total profit. Technology and Office Supplies together produce **94%** of profit.
- **Three sub-categories lose money:** Tables (**-$17,725**, margin -8.6%), Bookcases (-$3,473) and Supplies (-$1,189), a combined loss of **$22,387**. Tables are the fourth-biggest sub-category by sales ($207K), so a large product line is destroying profit.
- Top profit makers: **Copiers** ($55.6K, 37% margin, only 68 orders), **Phones** ($44.5K, the biggest seller at $330K), **Accessories** ($41.9K) and **Paper** ($34.1K, 43% margin).
- **Machines** sell $189K but earn only a **1.8%** margin.

## Regions and states
- **West** leads in sales ($725K) and margin (**14.9%**), followed by **East** (13.5%). West and East together produce **70%** of profit.
- **Central** is the weak region: its margin is only **7.9%**, and it earns less profit than South ($39.7K vs $46.7K) despite 28% more sales.
- **California and New York** make up 33% of sales but **52%** of profit.
- **Five of the ten biggest states lose money:** Texas (-$25.7K), Ohio (-$17.0K), Pennsylvania (-$15.6K), Illinois (-$12.6K) and Florida (-$3.4K), a combined loss of **$74,268**. Large sales volume in those states is not translating into profit.

## Discounts (the clearest finding)
| Discount band | Sales | Profit | Margin |
|---|---|---|---|
| No discount | $1,087,908 | $320,988 | **29.5%** |
| Low (up to 20%) | $846,522 | $100,785 | 11.9% |
| Medium (21-40%) | $234,138 | **-$35,817** | -15.3% |
| High (over 40%) | $128,632 | **-$99,559** | **-77.4%** |

- Line items discounted **over 20% lose money**, a combined **$135,376**, equal to about 47% of the company's total profit. They represent only 15.8% of sales.
- Undiscounted sales earn a 29.5% margin, while the heavily discounted ones lose 77 cents on every dollar sold.
- The order counts in the discount table are not additive, because one order can contain items in several bands.

## Customer segments
- **Consumer** is the biggest segment ($1.16M, 51% of sales), but **Home Office** has the best margin (**14.0%**) and Consumer the lowest (11.6%).

## Shipping
- Average days from order to shipment: **Same Day 0.04**, **First Class 2.2**, **Second Class 3.2**, **Standard Class 5.0**.

## Recommendations
1. **Review the discount policy.** Cap discounts at around 20% unless a manager approves an exception. Items discounted over 20% lose $135K, and undiscounted sales earn a 29.5% margin.
2. **Fix the Furniture problem.** Reprice, renegotiate supplier costs or limit discounts on Tables and Bookcases, which lose money, and check why Furniture earns only 2.5% margin.
3. **Investigate the loss-making states** (Texas, Ohio, Pennsylvania, Illinois, Florida) and the Central region. A good first test is whether heavy discounting explains the losses there.
4. **Grow the profitable lines.** Push Copiers, Paper, Accessories and Phones, which combine strong sales with healthy margins.
5. **Protect the strongest markets.** California, New York and the West region deliver most of the profit, so keep service and stock levels high there.

## Limitations
- Superstore is a fictional sample dataset covering 2014-2017.
- Profit is taken as reported, and costs are not broken down, so I cannot see why a product loses money.
- The discount findings show a strong association with losses, not proof of cause. Product mix and state also play a part.
- Year-by-year figures come from the Python validation script.
