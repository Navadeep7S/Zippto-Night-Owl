# Zippto Night Owl – Business Questions

## M3: Business Analysis


### Q1. Did night demand hold through launch?

Night demand increased sharply during the launch week (28 September–4 October 2026), reaching 4,303 orders and 3,191 unique delivered customers.

Across the following complete weeks, night-order volume remained relatively stable at approximately 3,844–4,134 orders per week.

Comparing launch week with the last complete week (16–22 November 2026), night orders declined by 10.67%, active customers declined by 7.98%, and delivered night customers declined by 7.27%.

**Conclusion:** Night demand held reasonably well after launch, although a moderate decline occurred. The service retained substantial weekly demand, but further repeat-customer analysis is needed to establish long-term habit formation.


## Q2. Which city supplies the most night orders?

**Finding:** Bengaluru supplies the highest night-order volume among the four cities.

| City | Night Orders | Order Share |
|---|---:|---:|
| Bengaluru | 11,558 | 34.46% |
| Mumbai | 10,215 | 30.45% |
| Gurugram | 5,988 | 17.85% |
| Hyderabad | 5,781 | 17.24% |

**Business insight:** Bengaluru and Mumbai together contribute 64.91% of total night orders, making them the two largest night-demand markets.

**Conclusion:** Bengaluru is the leading city for night demand, while Hyderabad has the lowest volume. However, higher order volume does not necessarily mean higher profitability; city-level night contribution should also be considered.



### Q3. Are night orders contribution-margin positive?

**Answer: No. Night orders are operating at a negative contribution margin.**

| Metric | Night Orders |
|---|---:|
| Total night orders | 33,542 |
| Net revenue | ₹33,36,581.57 |
| Rider cost | ₹17,01,894 |
| Packaging cost | ₹2,05,401 |
| Allocated night store cost | ₹33,07,400 |
| Contribution | **-₹18,78,113.43** |
| Contribution margin | **-56.29%** |

**Business insight:** Night operations are currently contribution-margin negative. For every ₹100 of net revenue, the operation loses approximately ₹56.29 after the included rider, packaging and allocated night store costs.

**Recommendation:** Zippto should investigate ways to reduce night operating costs, improve order economics and increase revenue per order before expanding the night service.

**Limitation:** The result depends on the accuracy of the allocated night store cost and the cost assumptions provided in the dataset.





### Q4. Which city is closest to night break-even?

**Finding:** Bengaluru is closest to night break-even, with a contribution margin of -34.09%.

| City | Night Contribution | Contribution Margin |
|---|---:|---:|
| Bengaluru | -₹3,92,715.72 | -34.09% |
| Mumbai | -₹4,47,821.58 | -44.16% |
| Gurugram | -₹5,18,379.95 | -87.81% |
| Hyderabad | -₹5,19,196.17 | -89.48% |

**Business insight:** Bengaluru has the smallest night contribution loss and the least negative margin. Hyderabad and Gurugram show the weakest night economics.

**Conclusion:** Bengaluru is the strongest candidate for a targeted night profitability improvement pilot. However, none of the four cities currently achieves positive night contribution.



### Q5. Is night AOV lower?

**Finding:** Yes. Night orders have a lower average order value than daytime orders.

| Metric | Daytime | Night |
|---|---:|---:|
| All-order AOV | ₹554.70 | ₹403.20 |
| Delivered-order AOV | ₹576.04 | ₹475.08 |

Delivered-order AOV is calculated using GMV from delivered orders divided by the number of delivered orders.

Night delivered-order AOV is approximately 17.53% lower than daytime AOV, a difference of ₹100.96 per order.

**Business insight:** Night customers spend less per completed order, potentially contributing to weaker night contribution economics.

**Conclusion:** Night AOV is lower than daytime AOV. Zippto should investigate night basket sizes and product mix before considering night-service expansion.



### Q6. How much refund/cancel leakage is present?

**Finding:** Night operations experience substantially higher cancellation and refund leakage than daytime operations.

| Metric | Daytime | Night |
|---|---:|---:|
| Total Orders | 302,105 | 33,542 |
| Cancelled Orders | 7,408 | 1,253 |
| Refunded Orders | 7,059 | 2,946 |
| Cancellation Rate | 2.45% | 3.74% |
| Refund Rate | 2.34% | 8.78% |
| Combined Leakage Rate | 4.79% | 12.52% |

**Business insight:** Night combined leakage is approximately 2.61 times the daytime rate. The night refund rate is particularly high at 8.78%, compared with 2.34% during daytime.

Refunded orders also account for approximately ₹10.12 lakh in negative recorded GMV. This is a GMV reversal measure and should not be interpreted as an exact cash loss.

**Conclusion:** Night operations have a significantly higher order failure and refund problem. Zippto should investigate night delivery quality, order fulfilment and refund reasons to reduce leakage.



### Q7. Are night deliveries less on-time?

**Finding:** No. Night deliveries have a higher on-time delivery rate than daytime deliveries.

| Metric | Daytime | Night |
|---|---:|---:|
| Delivered Orders | 287,638 | 29,343 |
| On-time Orders | 191,420 | 23,566 |
| Late Orders | 96,218 | 5,777 |
| On-time Delivery Rate | 66.55% | 80.31% |

**Business insight:** Night deliveries outperform daytime deliveries by 13.76 percentage points in on-time performance. This suggests that delivery punctuality is not necessarily the main weakness of night operations.

**Conclusion:** Night deliveries are more punctual than daytime deliveries. Zippto should investigate other potential causes of higher night refunds and cancellations, including product availability, order accuracy and fulfilment issues.


### Q8. Do night users place another night order?

**Answer: Yes. Most night customers placed more than one delivered night order.**

| Metric | Result |
|---|---:|
| Unique delivered night customers | 8,968 |
| Repeat night customers (2+ orders) | 7,687 |
| Repeat night customer rate | **85.72%** |

**Business insight:** Approximately 86% of customers with at least one delivered night order placed another delivered night order during the observation period. This indicates strong observed repeat usage and suggests that the night service has potential to build customer habits.

**Limitation:** This is an overall repeat-customer rate across the available dataset, not a time-adjusted retention rate. It does not establish how quickly customers returned or whether the repeat behaviour will continue.




### Q9. Do night customers also buy in daytime?

**Answer: Yes. The majority of night customers also place delivered orders during daytime.**

| Metric | Result |
|---|---:|
| Unique delivered night customers | 8,968 |
| Night customers who also order in daytime | 8,483 |
| Daytime cross-shopping rate | **94.59%** |

**Business insight:** Approximately 95% of night customers also purchase during daytime. This indicates substantial overlap between night and daytime customer bases. The night service may help Zippto serve existing customers across more hours and create additional purchasing opportunities.

**Limitation:** Customer overlap alone does not prove that night service increased daytime purchases or overall customer spending. A causal comparison would be needed to establish that effect.



### Q10. Does randomization look balanced?

**Answer: Yes. The treatment and control groups appear well balanced across the available baseline characteristics.**

**1. Experiment group distribution**

| Experiment group | Customers | Percentage |
|---|---:|---:|
| Free delivery | 21,098 | 50.23% |
| Control | 20,902 | 49.77% |
| **Total** | **42,000** | **100%** |

**2. City distribution**

| City | Control | Free delivery |
|---|---:|---:|
| Bengaluru | 34.06% | 34.39% |
| Gurugram | 18.17% | 17.67% |
| Hyderabad | 17.85% | 17.67% |
| Mumbai | 29.92% | 30.27% |

**3. Customer signup tenure**

| Metric | Control | Free delivery |
|---|---:|---:|
| Average tenure (days) | 256.57 | 253.62 |
| Median tenure (days) | 257 | 254 |
| Standard deviation | 115.80 | 115.25 |

**Business insight:** Both groups contain approximately 50% of the assigned customers. City distribution is very similar, and average customer tenure differs by only 2.95 days. These findings suggest that the experiment assignment achieved a reasonably balanced split.

**Conclusion:** Randomization looks balanced based on group size, city and signup tenure. This supports a fair comparison of treatment and control outcomes.

**Limitation:** These checks cover only the available baseline characteristics. They do not prove balance across every possible customer characteristic.




### Q11. What is free delivery's overall ITT effect?

**Answer: Free delivery increased customer ordering activity and delivered GMV, but significantly reduced contribution per assigned customer.**

The experiment compared 21,098 customers assigned to free delivery with 20,902 customers in the control group.

| Metric | Control | Free Delivery | ITT Effect | Lift |
|---|---:|---:|---:|---:|
| Delivered GMV/customer | ₹2,272.46 | ₹2,346.43 | +₹73.97 | +3.25% |
| Net revenue/customer | ₹557.14 | ₹557.32 | +₹0.18 | +0.03% |
| Contribution/customer | ₹325.49 | ₹311.62 | -₹13.87 | -4.26% |
| Delivered orders/customer | 4.07 | 4.20 | +0.129 | +3.17% |

**Statistical findings:**

- Delivered GMV increased significantly (p = 0.0001; 95% CI: ₹35.99 to ₹111.95).
- Delivered orders increased significantly (p = 0.0001; 95% CI: 0.064 to 0.195 orders).
- Net revenue did not increase significantly (p = 0.9691; 95% CI: -₹8.93 to ₹9.29).
- Contribution decreased significantly (p less than 0.0001; 95% CI: -₹20.09 to -₹7.65).

**Business insight:** Free delivery successfully encouraged customers to place more orders and increased delivered GMV. However, the additional order activity did not generate meaningful additional net revenue. The reduction in contribution indicates that the delivery subsidy is costly to the business.

**Recommendation:** Zippto should avoid offering unconditional free delivery to all customers. It should evaluate targeted promotions, minimum basket values and customer-segment-based incentives to improve order frequency without sacrificing contribution.

**Methodology:** Intent-to-Treat analysis based on original experiment assignment. All assigned customers, including those with zero post-assignment orders, were included. Customer-level outcomes were compared using Welch's independent-samples t-test and 95% confidence intervals.




### Q12. Is there a novelty effect?

**Answer: The weekly results provide evidence of a partial novelty effect, as the initial impact of free delivery weakened over time.**

The weekly delivered orders per assigned customer were compared between the free-delivery and control groups.

| Week | Control | Free Delivery | Lift |
|---|---:|---:|---:|
| 28 Sep 2026 | 0.5071 | 0.5382 | +6.12% |
| 05 Oct 2026 | 0.5118 | 0.5314 | +3.82% |
| 12 Oct 2026 | 0.5170 | 0.5291 | +2.33% |
| 19 Oct 2026 | 0.5079 | 0.5233 | +3.02% |
| 26 Oct 2026 | 0.5003 | 0.5197 | +3.86% |
| 02 Nov 2026 | 0.5136 | 0.5241 | +2.04% |
| 09 Nov 2026 | 0.5011 | 0.5248 | +4.73% |
| 16 Nov 2026 | 0.5124 | 0.5101 | -0.45% |

**Business insight:** Free delivery generated its strongest increase in delivered order frequency during the first week, with a 6.12% lift. The lift weakened to 2.33% by the third week and fluctuated afterwards. In the final observed week, the treatment group recorded a slightly negative lift of 0.45%.

This pattern suggests that the initial promotional response may partly be driven by novelty or short-term excitement. However, the treatment effect remained positive in most observed weeks.

**Conclusion:** There is evidence of a partial novelty effect, but the decline is not consistent across every week. Zippto should monitor longer-term customer behaviour before treating the initial promotional increase as sustainable.

**Limitation:** Weekly lift comparisons are descriptive. A formal statistical test of the treatment-by-week interaction is required to confirm whether the treatment effect significantly changes over