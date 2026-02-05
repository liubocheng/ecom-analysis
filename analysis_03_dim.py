import pandas as pd

df = pd.read_csv("data/orders_clean.csv")
df["order_time"] = pd.to_datetime(df["order_time"])

# 只看有效订单
valid = df[~df["status"].isin(["cancelled", "refunded"])]

# 按月汇总
valid["month"] = valid["order_time"].dt.to_period("M").astype(str)
monthly = valid.groupby("month").agg(
    orders=("order_id", "count"),
    gmv=("net", "sum"),
    items=("qty", "sum")
).reset_index()
monthly["aov"] = (monthly["gmv"] / monthly["orders"]).round(2)

# 按类目汇总
by_category = valid.groupby("category").agg(
    orders=("order_id", "count"),
    gmv=("net", "sum"),
    items=("qty", "sum")
).reset_index()
by_category["aov"] = (by_category["gmv"] / by_category["orders"]).round(2)

print("=== 月度汇总 ===")
print(monthly.sort_values("month"))

print("\n=== 类目汇总 ===")
print(by_category.sort_values("gmv", ascending=False))

# 保存结果
monthly.to_csv("data/summary_monthly.csv", index=False)
by_category.to_csv("data/summary_category.csv", index=False)
print("\n已保存：data/summary_monthly.csv, data/summary_category.csv")
