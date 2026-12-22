# Zippto Night Owl – ACCI Data Analyst Challenge

## Executive Summary

This analysis evaluates the financial performance, customer behaviour, delivery performance and free-delivery experiment of Zippto's midnight-to-4 AM grocery delivery service across Bengaluru, Mumbai, Gurugram and Hyderabad.

The analysis uses cleaned order data, customer assignments, refund records and operating cost information. The dataset was cleaned by removing duplicate orders and test orders, standardising city names and converting timestamps to IST.

**Key finding:** Night operations demonstrate strong repeat customer behaviour and better on-time delivery performance than daytime operations. However, night operations currently generate negative contribution per delivered order, indicating that the operating model requires financial optimisation before expansion.

## 1. Methodology

- **Night:** Orders placed between 00:00 and 04:00 IST, interpreted as 00:00:00 to 03:59:59.
- **Day:** All orders outside the night period.
- **Launch date:** 28 September 2026, 00:00 IST.
- **Analysis period:** 28 September to 23 November 2026 for launch-related questions.
- Removed test orders and duplicate order IDs.
- Standardised city names and converted timestamps to IST.
- Used delivered orders for order-performance and AOV calculations.
- Linked refunds to their original orders using `order_id`.
- Treated refund records as negative GMV rows.
- Included zero-order store-nights when calculating night store costs.
- Used all assigned users, including users with zero night orders, for the experiment.
- Used the supplied `cost_sheet.json` and `cost_rider_by_hour.csv` for operating cost calculations.

## 2. ACCI Business Questions and Answers

### Q1. How many delivered orders are there after cleaning (all 16 weeks)?

**Answer: 316,981 delivered orders.**

**Calculation logic:**

```sql
SELECT COUNT(*) AS delivered_orders
FROM cleaned_orders
WHERE status = 'delivered'
  AND is_test = FALSE;
```

This count represents delivered orders after cleaning, duplicate removal and test-order exclusion.

### Q2. What is the net GMV (GMV minus refunds) by city since launch? Rank the cities.

| Rank | City | Net GMV |
|---:|---|---:|
| 1 | Bengaluru | ₹3,21,23,771.74 |
| 2 | Mumbai | ₹2,91,64,027.49 |
| 3 | Gurugram | ₹1,70,17,372.66 |
| 4 | Hyderabad | ₹1,68,15,852.52 |

**Calculation logic:**

```sql
SELECT
    city,
    SUM(gmv) AS net_gmv
FROM cleaned_orders_and_refunds
WHERE original_order_time_ist >= '2026-09-28 00:00:00'
GROUP BY city
ORDER BY net_gmv DESC;
```

**Formula:**

`Net GMV = Delivered order GMV + Linked negative refund GMV`

Refund rows are already negative. Therefore, they are added to the original order GMV rather than subtracted a second time. Refunds are attributed to the original order's city.

**Insight:** Bengaluru generated the highest net GMV since launch, followed by Mumbai.

### Q3. What share of orders since launch are night orders (%)?

**Answer: 16.89%.**

**Calculation logic:**

```sql
SELECT
    100.0 *
    SUM(CASE
        WHEN order_hour >= 0 AND order_hour < 4 THEN 1
        ELSE 0
    END) / COUNT(*) AS night_order_share
FROM delivered_orders
WHERE created_at_ist >= '2026-09-28 00:00:00';
```

**Formula:**

`Night order share = Night delivered orders / All delivered orders since launch × 100`

**Insight:** Approximately 16.89% of delivered orders since launch were placed during the Night Owl operating window.

### Q4. What is the average order value (GMV) of night orders and of day orders since launch?

| Period | Average GMV |
|---|---:|
| Night | ₹475.08 |
| Day | ₹575.30 |

**Calculation logic:**

```sql
SELECT
    period,
    SUM(gmv) / COUNT(*) AS average_order_value
FROM delivered_orders
WHERE created_at_ist >= '2026-09-28 00:00:00'
GROUP BY period;
```

**Formula:**

`AOV = SUM(Delivered order GMV) / COUNT(Delivered orders)`

AOV is calculated separately for night and daytime delivered orders.

**Insight:** Night orders have a lower average order value than daytime orders, indicating a difference in customer basket size or purchasing behaviour.

### Q5. What is the on-time % (delivered within the promised minutes) for night and for day orders since launch?

| Period | On-time percentage |
|---|---:|
| Night | 80.31% |
| Day | 66.58% |

**Calculation logic:**

```sql
SELECT
    period,
    100.0 * SUM(
        CASE
            WHEN delivered_minutes <= promised_minutes THEN 1
            ELSE 0
        END
    ) / COUNT(*) AS on_time_percentage
FROM delivered_orders
WHERE created_at_ist >= '2026-09-28 00:00:00'
GROUP BY period;
```

**Formula:**

`On-time percentage = On-time delivered orders / All delivered orders × 100`

An order is considered on time when its actual delivery time is less than or equal to its promised delivery time.

**Insight:** Night delivery performance is stronger, with an on-time rate of 80.31% compared with 66.58% during daytime.

### Q6. What is the contribution margin per order for night and for day orders since launch?

| Period | Contribution per delivered order |
|---|---:|
| Night | -₹22.78 |
| Day | ₹97.17 |

**Calculation logic:**

```sql
Contribution =
    Net revenue
    - Rider cost
    - Packaging cost
    - Night store cost
```

```sql
Contribution per order =
    Total contribution / Delivered orders
```

Net revenue is calculated using the supplied gross-margin and delivery-fee assumptions, after accounting for discounts.

Night store costs are allocated across all night-enabled store-nights, including store-nights with no orders.

**Night store cost calculation:**

| Metric | Value |
|---|---:|
| Calendar nights | 57 |
| Night-enabled stores | 16 |
| Total store-nights | 912 |
| Cost per store per night | ₹2,300 |
| Total night store cost | ₹20,97,600 |

**Insight:** Night operations lose ₹22.78 per delivered order, whereas daytime operations generate ₹97.17 per delivered order. Night operations are therefore currently contribution-negative.

### Q7. Which city has the most negative contribution margin per night order?

**Answer: Hyderabad, at -₹53.96 per night order.**

| City | Night delivered orders | Store cost | Contribution per night order |
|---|---:|---:|---:|
| Hyderabad | 5,061 | ₹5,24,400 | -₹53.96 |
| Gurugram | 5,239 | ₹5,24,400 | -₹52.41 |
| Mumbai | 8,973 | ₹5,24,400 | -₹10.43 |
| Bengaluru | 10,070 | ₹5,24,400 | -₹2.68 |

**Calculation logic:**

```sql
City contribution per night order =
    (City contribution before store cost
     - City night store cost)
    / City night delivered orders
```

**Insight:** Hyderabad has the most negative contribution per night order, followed closely by Gurugram. Bengaluru is closest to break-even among the four cities.

### Q8. What is the night repeat rate: of customers with at least one night order since launch, what percentage placed two or more?

**Answer: 85.72%.**

| Metric | Customers |
|---|---:|
| Customers with at least one night order | 8,968 |
| Customers with two or more night orders | 7,687 |
| Night repeat rate | 85.72% |

**Calculation logic:**

```sql
Night repeat rate =
    Repeat night customers
    / All customers with at least one night order
    * 100
```

**Insight:** The high repeat rate indicates strong repeat purchasing behaviour among Night Owl customers.

### Q9. What is the refund rate (refunded GMV as % of GMV) for night and for day orders since launch?

| Period | Refund rate |
|---|---:|
| Night | 2.72% |
| Day | 1.81% |

**Calculation logic:**

```sql
Refund rate =
    ABS(SUM(linked negative refund GMV))
    / SUM(original delivered order GMV)
    * 100
```

Refunds are linked to their original orders using `order_id` and attributed to the original order's city and time period.

**Insight:** The night refund rate is higher than the daytime refund rate, indicating a need to investigate night-time order quality, fulfilment and refund reasons.

### Q10. How many duplicate order rows did you remove?

**Answer: 3,702 duplicate order rows.**

**Calculation logic:**

```python
duplicate_rows_removed = (
    raw_rows_associated_with_duplicate_order_ids
    - unique_order_ids_among_those_rows
)
```

The 3,702 figure represents excess rows removed during order-ID deduplication. It includes the exact duplicate rows and should not be added to the 1,133 exact duplicate count.

**Insight:** Duplicate order-ID removal helped prevent duplicate transactions from affecting order counts and financial calculations.

### Q11. How many raw rows have timestamps stamped in UTC?

**Answer: 102,224 raw rows.**

**Calculation logic:**

Count raw timestamp values explicitly stamped in UTC, such as values ending in `Z` or `+00:00`.

```python
utc_rows = raw_df["created_at"].astype(str).str.endswith(
    ("Z", "+00:00")
).sum()
```

These timestamps were converted to IST during data cleaning to ensure correct night and day classification.

**Insight:** UTC-to-IST conversion is important because incorrect timezone handling could place orders in the wrong operating period.

### Q12. Experiment: how many night orders per assigned user did the free-delivery group and the control group place since launch, and what is the percentage lift?

| Metric | Control | Free delivery |
|---|---:|---:|
| Assigned users | 20,902 | 21,098 |
| Night orders | 13,589 | 15,754 |
| Night orders per assigned user | 0.6501 | 0.7467 |

**Answer: Free delivery generated a 14.85% lift in night orders per assigned user.**

**Calculation logic:**

```python
orders_per_assigned_user = (
    night_orders / total_assigned_users
)

percentage_lift = (
    free_delivery_rate / control_rate - 1
) * 100
```

**Formula:**

`Control rate = 13,589 / 20,902 = 0.6501`

`Free-delivery rate = 15,754 / 21,098 = 0.7467`

`Lift = (0.7467 / 0.6501 - 1) × 100 = 14.85%`

The calculation uses all assigned users, including those who placed zero night orders. This is an intention-to-treat-style comparison of orders per assigned user.

**Insight:** The free-delivery group generated more night orders per assigned user than the control group. The 14.85% result is a descriptive lift; statistical significance is not established by this calculation alone.

## 3. Key Business Insights

1. **Night operations are contribution-negative:** Night contribution is -₹22.78 per delivered order, compared with positive daytime contribution of ₹97.17.
2. **Hyderabad requires operational attention:** It has the most negative contribution per night order at -₹53.96.
3. **Customer retention is promising:** 85.72% of night customers placed at least two night orders.
4. **Night delivery performance is stronger:** 80.31% of night orders were delivered on time compared with 66.58% during daytime.
5. **Free delivery drives additional demand:** The experiment shows a 14.85% increase in night orders per assigned user.
6. **Refund leakage is higher at night:** The night refund rate is 2.72%, compared with 1.81% during daytime.
7. **Night baskets are smaller:** Night AOV is ₹475.08 compared with ₹575.30 during daytime.

## 4. Recommendations

- Review night operating costs and staffing requirements, particularly in Hyderabad and Gurugram.
- Improve night order economics through delivery-fee and discount optimisation.
- Investigate the causes of night refunds and introduce targeted quality controls.
- Retain high-frequency night customers through targeted loyalty campaigns.
- Evaluate the profitability of free delivery before expanding the promotion.
- Monitor contribution per order alongside order growth when deciding whether to scale night operations.
- Explore ways to increase night basket value through relevant product bundles and minimum basket thresholds.

## 5. Conclusion

Zippto's Night Owl service demonstrates promising customer retention, stronger on-time delivery performance and positive demand response to free delivery.

However, the current night operating model is financially unsustainable based on the negative contribution per delivered order. The higher night refund rate and lower average order value also present opportunities for improvement.

The business should focus on improving unit economics, reducing refunds and optimising city-level operations before expanding the service. Any decision to extend free delivery should consider contribution impact alongside the increase in order volume.

---

**Project:** Zippto Night Owl – ACCI Data Analyst Challenge

**Tools:** Python, Pandas, SQL, Data Cleaning, Experiment Analysis, Streamlit and Data Visualisation