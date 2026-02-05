import pandas as pd

df = pd.read_csv("data/orders_clean.csv")
df["order_time"] = pd.to_datetime(df["order_time"])

# 只看有效订单
valid = df[~df["status"].isin(["cancelled", "refunded"])].copy()

# 复购率（用户维度）
user_orders = valid.groupby("user_id")["order_id"].count()
repeat_users = (user_orders >= 2).sum()
total_users = user_orders.shape[0]
repeat_rate = repeat_users / total_users if total_users else 0

print("=== 用户复购 ===")
print(f"总用户数: {total_users}")
print(f"复购用户数: {repeat_users}")
print(f"复购率: {repeat_rate:.2%}")

# 新客/老客按月
valid["month"] = valid["order_time"].dt.to_period("M").astype(str)

# 每个用户的首次下单月份
first_month = valid.groupby("user_id")["month"].min()
valid["first_month"] = valid["user_id"].map(first_month)

valid["is_new_user_order"] = valid["month"] == valid["first_month"]

monthly_user = valid.groupby("month").agg(
    orders=("order_id", "count"),
    new_orders=("is_new_user_order", "sum")
).reset_index()

monthly_user["old_orders"] = monthly_user["orders"] - monthly_user["new_orders"]
monthly_user["new_rate"] = (monthly_user["new_orders"] / monthly_user["orders"]).round(4)

print("\n=== 按月新客/老客订单 ===")
print(monthly_user)

monthly_user.to_csv("data/summary_user_monthly.csv", index=False)
print("\n已保存：data/summary_user_monthly.csv")
