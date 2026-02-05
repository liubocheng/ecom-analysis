import pandas as pd

df = pd.read_csv("data/orders.csv")

# 基础清洗
df["order_time"] = pd.to_datetime(df["order_time"])

# 有效订单（排除取消/退款）
valid = df[~df["status"].isin(["cancelled", "refunded"])]

# KPI
total_orders = len(df)
valid_orders = len(valid)
total_gmv = valid["net"].sum()
gross_gmv = valid["gross"].sum()
avg_order_value = total_gmv / valid_orders if valid_orders else 0
total_items = valid["qty"].sum()
unique_users = valid["user_id"].nunique()
member_rate = valid["is_member"].mean()
cancel_refund_rate = 1 - (valid_orders / total_orders)

print("=== KPI 报表 ===")
print(f"总订单数: {total_orders}")
print(f"有效订单数: {valid_orders}")
print(f"GMV(净额): {total_gmv:.2f}")
print(f"GMV(毛额): {gross_gmv:.2f}")
print(f"客单价(净): {avg_order_value:.2f}")
print(f"销量(件): {total_items}")
print(f"独立用户数: {unique_users}")
print(f"会员订单占比: {member_rate:.2%}")
print(f"取消/退款率: {cancel_refund_rate:.2%}")
