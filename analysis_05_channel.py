import pandas as pd

df = pd.read_csv("data/orders_clean.csv")

# 只看有效订单
valid = df[~df["status"].isin(["cancelled", "refunded"])].copy()

channel_summary = valid.groupby("channel").agg(
    orders=("order_id", "count"),
    gmv=("net", "sum"),
    items=("qty", "sum"),
    member_rate=("is_member", "mean")
).reset_index()

channel_summary["aov"] = (channel_summary["gmv"] / channel_summary["orders"]).round(2)
channel_summary["member_rate"] = (channel_summary["member_rate"] * 100).round(2)

print("=== 渠道汇总 ===")
print(channel_summary.sort_values("gmv", ascending=False))

# 贡献占比
total_gmv = channel_summary["gmv"].sum()
channel_summary["gmv_share"] = (channel_summary["gmv"] / total_gmv * 100).round(2)

channel_summary.to_csv("data/summary_channel.csv", index=False)
print("\n已保存：data/summary_channel.csv")
