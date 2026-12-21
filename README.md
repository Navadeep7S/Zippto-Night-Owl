# 🌙 Zippto Night Owl – Night Delivery Profitability Analysis

### Data Analytics | Python | SQL | Pandas | Plotly | Streamlit

## 📌 Project Overview

Zippto Night Owl is an end-to-end business analytics project that evaluates the financial performance and customer behaviour of a 10-minute grocery delivery service operating between midnight and 4 AM.

The project investigates whether late-night grocery delivery generates sustainable revenue or increases operating losses.

It also evaluates a randomized free-delivery experiment to understand its impact on customer activity, revenue and contribution.



## 🚀 Live Dashboard

Explore the interactive Zippto Night Owl Business Intelligence Dashboard:

👉 [Open Live Dashboard](https://zippto-night-owl-3trxfyzbruh5pwbgadeoew.streamlit.app/)

Built using Python, Pandas, Plotly and Streamlit.

Features:
- City-wise delivery profitability analysis
- Hourly and weekly order trends
- Revenue and contribution margin tracking
- Order status and delivery performance
- Free delivery experiment analysis
- Interactive business performance filters


## 🎯 Business Objectives

- Evaluate night delivery profitability.
- Identify high-performing cities and operating hours.
- Analyse customer retention and repeat purchasing.
- Measure cancellation and refund leakage.
- Evaluate the impact of free delivery using an experiment.
- Develop business recommendations for the CFO.
- Explore practical applications of AI in demand forecasting.

## 🛠️ Technology Stack

| Category | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Statistics | SciPy |
| Dashboard | Streamlit |
| Database Querying | SQL |
| Development | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

## 📂 Project Structure

```text
Zippto-Night-Owl/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_unit_economics.ipynb
│   ├── 04_business_questions.ipynb
│   └── 05_experiment_analysis.ipynb
│
├── sql/
│
├── dashboard/
│   └── app.py
│
├── reports/
│   ├── M3_Business_Questions.md
│   ├── M4_Experiment_Readout.md
│   ├── M6_CFO_Memo.md
│   └── M7_AI_Judgment.md
│
├── documentation/
│
├── requirements.txt
└── README.md
```

## 📊 Key Business Findings

### 1. Night Delivery Profitability

- Total night orders: 33,542.
- Night net revenue: ₹33.37 lakh.
- Night contribution: -₹18.78 lakh.
- Night contribution margin: -56.29%.

The current night delivery model is contribution-negative under the applied cost-allocation assumptions.

### 2. City Performance

Bengaluru generated the largest night-order share at 34.46%, followed by Mumbai at 30.45%.

Bengaluru was closest to night break-even among the four cities.

### 3. Customer Behaviour

- Night repeat customer rate: 85.72%.
- Night-to-day cross-shopping rate: 94.59%.
- Night delivered AOV was approximately 17.53% lower than daytime.

### 4. Delivery Performance

- Night on-time delivery: 80.31%.
- Daytime on-time delivery: 66.55%.

Night delivery showed better on-time performance, despite higher refund and cancellation leakage.

### 5. Free-Delivery Experiment

The experiment indicated:

- Delivered GMV per customer increased by 3.25%.
- Delivered orders per customer increased by 3.17%.
- Contribution per customer decreased by 4.26%.

Free delivery increased customer activity but reduced contribution per assigned customer.

## 📈 Interactive Dashboard

The Streamlit dashboard provides:

- Total orders and delivered orders.
- GMV, AOV and net revenue.
- Contribution and contribution margin.
- Repeat customer rate.
- On-time delivery percentage.
- City and hourly performance.
- Free-delivery experiment comparison.
- Interactive filters and CSV export.

## 🚀 How to Run the Dashboard

Clone the repository:

```bash
git clone https://github.com/Navadeep7S/Zippto-Night-Owl.git
cd Zippto-Night-Owl
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run dashboard/app.py
```

## 📁 Deliverables

| Milestone | Deliverable |
|---|---|
| M1 | Data Quality Assessment |
| M2 | Unit Economics Analysis |
| M3 | 9 Business Questions |
| M4 | Experiment Readout |
| M5 | Interactive Dashboard |
| M6 | CFO Business Memo |
| M7 | AI Judgment |

## 💡 Business Recommendation

Optimize the night delivery model before scaling.

Prioritize operational improvements, reduce refund and cancellation leakage, improve basket economics and validate fixed store-cost allocation before making expansion decisions.

## ⚠️ Analytical Limitations

- Store activation dates and actual operating nights require validation for complete fixed-cost allocation.
- Customer repeat rates are based on the observed dataset period.
- Weekly novelty-effect comparisons are descriptive and do not independently establish a statistically significant interaction.
- Historical demand may not represent future demand.

## 👨‍💻 Project Purpose

This project demonstrates practical skills in data cleaning, exploratory data analysis, SQL-oriented business analysis, unit economics, statistical testing, experimentation, dashboard development and business communication.

**Project Category:** End-to-End Data Analytics and Business Intelligence



