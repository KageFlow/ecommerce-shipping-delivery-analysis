# E-Commerce Shipping & Delivery Analysis

A data-science project examining e-commerce fulfillment performance, delivery KPIs, time trends, carrier/warehouse differences, and regional patterns.

## Objectives
- Calculate average delivery duration, on-time rate, and delay rate.
- Compare delivery speed across weekdays, weekends, months, and a demo holiday flag.
- Analyze carrier and fulfillment warehouse performance.
- Compare regional/state delivery metrics and visualize approximate geographic patterns.
- Export annotated, high-resolution charts and summary tables.
- Provide cautious, data-grounded operational recommendations.

## Repository layout
```
ecommerce-shipping-delivery-analysis/
├── data/
│   ├── ecommerce_shipping.csv
│   └── README.md
├── src/
│   ├── __init__.py
│   ├── analysis.py
│   └── visualization.py
├── ecommerce_delivery_analysis.ipynb
├── reports/
│   └── README.md
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup
Python 3.10+ recommended.

```bash
git clone https://github.com/KageFlow/ecommerce-shipping-delivery-analysis.git
cd ecommerce-shipping-delivery-analysis
python -m venv .venv
```

Activate:
- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install packages:
```bash
pip install -r requirements.txt
```

Open `ecommerce_delivery_analysis.ipynb` in Jupyter Notebook or Google Colab. Run cells from top to bottom, keeping the `data/` and `src/` folders available in the notebook working directory.

## KPI definitions
- **Average delivery duration:** mean of valid actual delivery days.
- **On-time delivery rate:** orders delivered on or before promised days divided by valid orders.
- **Delay rate:** orders with actual delivery days greater than promised days divided by valid orders.
- **Delay days:** positive difference between actual and promised days, with early/on-time deliveries assigned zero delay.
- **Carrier/warehouse/region performance:** counts and averages calculated over valid records in each group.

The definitions are stated explicitly so results can be reproduced. Adapt them if the business uses a different SLA or calendar-day definition.

## Data notice
The included CSV is **synthetic demonstration data**, not real order, customer, carrier, or warehouse records. It is useful for testing code and demonstrating visualizations, but it does not support claims about any actual company or logistics network.

For a real analysis:
1. Use data you are authorized to access.
2. Remove or protect personal and sensitive information.
3. Document source, extraction date, licensing, and metric definitions.
4. Validate data quality and business rules.
5. Recalculate all metrics before publishing findings.

## Business analysis questions
- Which carriers have the highest observed delay rate, and do they handle comparable routes/service levels?
- Which fulfillment centers show longer delivery durations?
- Are weekday/weekend or seasonal differences visible?
- Which states or regions have higher average delivery times?
- Could differences reflect distance, shipment mix, promised service, volume, or data quality rather than a single operational cause?

## Recommendations framework
Treat chart findings as leads for investigation, not proof of cause. Consider:
- Auditing carrier SLAs and route-level transit performance.
- Reviewing warehouse dispatch cutoffs and processing time.
- Comparing peak-period staffing and shipment volumes.
- Checking regional service coverage and delivery exceptions.
- Monitoring KPI trends after any operational change.

## Charts and exports
The notebook saves chart PNGs at 300 DPI to `reports/figures/` and KPI/group summaries as CSV files under `reports/`. Generated reports are excluded from version control by default; add selected final exports if required for submission.

## Tools
Python, Pandas, Matplotlib, Seaborn, Jupyter Notebook.
