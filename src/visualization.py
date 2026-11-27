"""Chart functions and high-resolution export helpers."""
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

def save_chart(fig, name, output_dir="reports/figures"):
    path=Path(output_dir)
    path.mkdir(parents=True,exist_ok=True)
    fig.savefig(path/name,dpi=300,bbox_inches="tight")
    return path/name

def plot_delivery_trend(data):
    monthly=data.groupby("month",as_index=False).agg(avg_days=("delivery_days","mean"),on_time_pct=("on_time",lambda x:100*x.mean()))
    fig,ax=plt.subplots(figsize=(11,5))
    sns.lineplot(data=monthly,x="month",y="avg_days",marker="o",ax=ax)
    ax.set(title="Average Delivery Duration by Month",xlabel="Month",ylabel="Average delivery (days)")
    ax.tick_params(axis="x",rotation=45)
    fig.tight_layout()
    return fig,monthly

def plot_carrier(data):
    summary=data.groupby("carrier",as_index=False).agg(delay_pct=("is_late",lambda x:100*x.mean()),orders=("order_id","count"))
    fig,ax=plt.subplots(figsize=(9,5))
    sns.barplot(data=summary,x="carrier",y="delay_pct",ax=ax)
    ax.set(title="Delivery Delay Rate by Carrier",xlabel="Carrier",ylabel="Delayed orders (%)")
    fig.tight_layout()
    return fig,summary

def plot_state_delivery(data):
    state=data.groupby(["state","latitude","longitude"],as_index=False).agg(avg_days=("delivery_days","mean"),orders=("order_id","count"))
    fig,ax=plt.subplots(figsize=(10,7))
    points=ax.scatter(state["longitude"],state["latitude"],c=state["avg_days"],s=state["orders"]*2+20,cmap="viridis",alpha=.85)
    for _,row in state.iterrows():
        ax.annotate(row["state"],(row["longitude"],row["latitude"]),fontsize=7,xytext=(3,3),textcoords="offset points")
    fig.colorbar(points,ax=ax,label="Average delivery days")
    ax.set(title="State-Level Delivery Duration (state-centroid scatter)",xlabel="Longitude",ylabel="Latitude")
    ax.grid(alpha=.2)
    fig.tight_layout()
    return fig,state
