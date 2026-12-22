**# Zippto Night Owl – ACCI Data Analyst Challenge**



**## Executive Summary**



**This analysis evaluates the financial performance, customer behaviour, delivery performance and free-delivery experiment of Zippto's midnight-to-4 AM grocery delivery service across Bengaluru, Mumbai, Gurugram and Hyderabad.**



**The analysis uses cleaned order data, customer assignments, refund records and operating cost information.**



**\*\*Key finding:\*\* Night operations generate strong repeat customer behaviour and better on-time delivery performance than daytime operations, but currently have negative contribution per delivered order.**



**## 1. Methodology**



**- Night orders: Orders placed between 00:00 and 03:59 IST.**

**- Launch date: 28 September 2026.**

**- Analysis period: 28 September to 23 November 2026 for launch-related questions.**

**- Removed test orders and duplicate order IDs.**

**- Standardised city names and converted timestamps to IST.**

**- Counted delivered orders for order-performance metrics.**

**- Linked refunds to their original orders using order IDs.**

**- Included zero-order store-nights when calculating night store costs.**

**- Used all assigned users, including users with zero night orders, for the experiment.**



**## 2. ACCI Business Questions and Answers**



**### Q1. How many delivered orders were recorded after cleaning?**



**\*\*Answer: 316,981 delivered orders.\*\***



**Calculation logic:**

**`COUNT(\*) WHERE status = 'DELIVERED' AND is\_test = False`**



**### Q2. What was net GMV by city since launch? Rank the cities.**



**| Rank | City | Net GMV |**

**|---:|---|---:|**

**| 1 | Bengaluru | ₹3,21,23,771.74 |**

**| 2 | Mumbai | ₹2,91,64,027.49 |**

**| 3 | Gurugram | ₹1,70,17,372.66 |**

**| 4 | Hyderabad | ₹1,68,15,852.52 |**



**Calculation logic:**

**`Net GMV = Delivered order GMV + linked negative refund GMV`**



**Group the result by original order city and filter original orders to the launch period.**



**### Q3. What percentage of orders since launch were night orders?**



**\*\*Answer: 16.89%.\*\***



**Calculation logic:**



**`Night order share = Night delivered orders / All delivered orders since launch × 100`**



**### Q4. What was the average order value (GMV) for night and day orders?**



**| Period | Average GMV |**

**|---|---:|**

**| Night | ₹475.08 |**

**| Day | ₹575.30 |**



**Calculation logic:**



**`AOV = SUM(delivered order GMV) / COUNT(delivered orders)`**



**Calculated separately for night and daytime orders since launch.**



**### Q5. What percentage of night and day orders were delivered on time?**



**| Period | On-time percentage |**

**|---|---:|**

**| Night | 80.31% |**

**| Day | 66.58% |**



**Calculation logic:**



**`On-time percentage = On-time delivered orders / All delivered orders × 100`**



**An order is on time when delivered minutes are less than or equal to promised minutes.**



**### Q6. What was contribution margin per order for night and day orders?**



**| Period | Contribution per order |**

**|---|---:|**

**| Night | -₹22.78 |**

**| Day | ₹97.17 |**



**Calculation logic:**



**`Contribution = Net revenue - Rider cost - Packaging cost - Night store cost`**



**`Contribution per order = Total contribution / Delivered orders`**



**Net revenue uses the supplied gross margin and delivery-fee assumptions. Night store costs include zero-order store-nights.**



**Night cost calculation:**



**- Calendar nights: 57**

**- Night-enabled stores: 16**

**- Store-nights: 912**

**- Total night store cost: ₹20,97,600**



**### Q7. Which city had the most negative contribution per night order?**



**\*\*Answer: Hyderabad, at -₹53.96 per night order.\*\***



**| City | Night orders | Store cost | Contribution per order |**

**|---|---:|---:|---:|**

**| Hyderabad | 5,061 | ₹5,24,400 | -₹53.96 |**

**| Gurugram | 5,239 | ₹5,24,400 | -₹52.41 |**

**| Mumbai | 8,973 | ₹5,24,400 | -₹10.43 |**

**| Bengaluru | 10,070 | ₹5,24,400 | -₹2.68 |**



**Calculation logic:**



**`City contribution per order = (City contribution before store cost - City night store cost) / City night delivered orders`**



**### Q8. What was the night repeat customer rate?**



**\*\*Answer: 85.72%.\*\***



**| Metric | Customers |**

**|---|---:|**

**| Customers with at least one night order | 8,968 |**

**| Customers with two or more night orders | 7,687 |**



**Calculation logic:**



**`Night repeat rate = Repeat night customers / All night customers × 100`**



**### Q9. What was the refund rate for night and day orders?**



**| Period | Refund rate |**

**|---|---:|**

**| Night | 2.72% |**

**| Day | 1.81% |**



**Calculation logic:**



**`Refund rate = Absolute refunded GMV / Original delivered order GMV × 100`**



**Refunds are attributed to their original orders, using the original order's city and time period.**



**### Q10. How many duplicate order rows were removed?**



**\*\*Answer: 3,702 rows.\*\***



**Calculation logic:**



**`Number of duplicate order rows removed = Raw rows associated with duplicate order IDs - Unique order IDs among those rows`**



**The 3,702 figure represents excess rows removed during order-ID deduplication. It includes the exact duplicate rows and should not be added to the 1,133 exact duplicate count.**



**### Q11. How many raw rows had timestamps explicitly stamped in UTC?**



**\*\*Answer: 102,224 rows.\*\***



**Calculation logic:**



**Count raw timestamp values ending in `Z` or `+00:00`.**



**These timestamps were converted to IST during cleaning.**



**### Q12. How did free delivery affect night orders per assigned user?**



**| Metric | Control | Free delivery |**

**|---|---:|---:|**

**| Assigned users | 20,902 | 21,098 |**

**| Night orders | 13,589 | 15,754 |**

**| Night orders per assigned user | 0.6501 | 0.7467 |**



**\*\*Answer: Free delivery generated a 14.85% lift in night orders per assigned user.\*\***



**Calculation logic:**



**`Orders per assigned user = Night orders / Total assigned users`**



**`Percentage lift = (Free delivery rate / Control rate - 1) × 100`**



**This is a descriptive experiment lift. A statistical significance test is not included in this result.**



**## 3. Key Business Insights**



**1. \*\*Night operations are unprofitable:\*\* Night contribution is negative at ₹22.78 per delivered order, while daytime contribution is positive at ₹97.17.**

**2. \*\*Hyderabad requires operational attention:\*\* It has the most negative contribution per night order.**

**3. \*\*Customer retention is promising:\*\* 85.72% of night customers placed at least two night orders.**

**4. \*\*Night delivery performance is stronger:\*\* 80.31% of night orders were delivered on time compared with 66.58% during daytime.**

**5. \*\*Free delivery drives demand:\*\* The experiment shows a 14.85% increase in night orders per assigned user.**

**6. \*\*Refund leakage is higher at night:\*\* The night refund rate is 2.72%, compared with 1.81% during daytime.**



**## 4. Recommendations**



**- Review night operating costs and staffing requirements, particularly in Hyderabad and Gurugram.**

**- Improve night order economics through delivery-fee and discount optimisation.**

**- Investigate the causes of night refunds and introduce targeted quality controls.**

**- Retain high-frequency night customers through targeted loyalty campaigns.**

**- Evaluate the profitability of free delivery before expanding the promotion.**

**- Monitor contribution per order alongside order growth when deciding whether to scale night operations.**



**## 5. Conclusion**



**Zippto's Night Owl service demonstrates promising customer retention and delivery performance. However, the current night operating model is financially unsustainable based on the calculated contribution per order.**



**The business should focus on improving unit economics, reducing refunds and optimising city-level operations before expanding the service.**



**\*\*Project:\*\* Zippto Night Owl – Data Analyst Challenge**  

**\*\*Tools:\*\* Python, Pandas, SQL, Data Cleaning, Experiment Analysis, Streamlit and Data Visualisation**

