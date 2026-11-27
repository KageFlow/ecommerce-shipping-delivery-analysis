"""Reusable KPI calculations for delivery operations."""
import pandas as pd

DATE = "order_date"
ACTUAL = "delivery_days"
PROMISED = "promised_days"

def prepare_data(df):
    data=df.copy()
    data[DATE]=pd.to_datetime(data[DATE], errors="coerce")
    for col in [ACTUAL,PROMISED,"shipping_cost_inr"]:
        data[col]=pd.to_numeric(data[col],errors="coerce")
    data=data.dropna(subset=[DATE,ACTUAL,PROMISED])
    data=data[(data[ACTUAL]>=0)&(data[PROMISED]>=0)]
    data["is_late"]=data[ACTUAL]>data[PROMISED]
    data["on_time"]=~data["is_late"]
    data["delay_days"]=(data[ACTUAL]-data[PROMISED]).clip(lower=0)
    data["weekday"]=data[DATE].dt.day_name()
    data["month"]=data[DATE].dt.to_period("M").astype(str)
    data["is_weekend"]=data[DATE].dt.dayofweek>=5
    return data

def summarize_kpis(data):
    total=len(data)
    return pd.Series({
        "orders":total,
        "average_delivery_days":data[ACTUAL].mean(),
        "on_time_delivery_rate_pct":100*data["on_time"].mean() if total else float("nan"),
        "delivery_delay_rate_pct":100*data["is_late"].mean() if total else float("nan"),
        "average_delay_days_late_orders":data.loc[data["is_late"],"delay_days"].mean(),
        "average_shipping_cost_inr":data["shipping_cost_inr"].mean()
    })

def group_performance(data, dimension):
    return data.groupby(dimension,dropna=False).agg(
        orders=("order_id","count"),
        avg_delivery_days=(ACTUAL,"mean"),
        on_time_rate_pct=("on_time",lambda x:100*x.mean()),
        delay_rate_pct=("is_late",lambda x:100*x.mean()),
        avg_delay_days=("delay_days","mean")
    ).sort_values("delay_rate_pct",ascending=False)
