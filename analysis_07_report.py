import pandas as pd

kpi = pd.read_csv("data/orders_clean.csv")
kpi["order_time"] = pd.to_datetime(kpi["order_time"])
valid = kpi[~kpi["status"].isin(["cancelled", "refunded"])]

monthly = pd.read_csv("data/summary_monthly.csv")
category = pd.read_csv("data/summary_category.csv")
channel = pd.read_csv("data/summary_channel.csv")

total_orders = len(kpi)
valid_orders = len(valid)
gmv = valid["net"].sum()
aov = gmv / valid_orders

top_category = category.sort_values("gmv", ascending=False).iloc[0]
top_channel = channel.sort_values("gmv", ascending=False).iloc[0]
best_month = monthly.sort_values("gmv", ascending=False).iloc[0]

lines = []
lines.append("# 电商订单分析报告（自动生成）")
lines.append("")
lines.append("## 1. 核心指标")
lines.append(f"- 总订单数: {total_orders}")
lines.append(f"- 有效订单数: {valid_orders}")
lines.append(f"- GMV(净额): {gmv:.2f}")
lines.append(f"- 客单价(净): {aov:.2f}")
lines.append("")
lines.append("## 2. 关键发现")
lines.append(f"- GMV最高类目: {top_category['category']}（GMV {top_category['gmv']:.2f}）")
lines.append(f"- GMV最高渠道: {top_channel['channel']}（GMV {top_channel['gmv']:.2f}）")
lines.append(f"- GMV最高月份: {best_month['month']}（GMV {best_month['gmv']:.2f}）")
lines.append("")
lines.append("## 3. 说明")
lines.append("- 2026-02 订单较少，可能是样本周期末尾不足整月导致。")

with open("data/report.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("已生成：data/report.md")
