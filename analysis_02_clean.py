import pandas as pd

df = pd.read_csv("data/orders.csv")

print("=== 原始数据概览 ===")
print(df.isna().sum())
print("原始行数:", len(df))

# 1. 去重（按 order_id）
df = df.drop_duplicates(subset=["order_id"])
print("去重后行数:", len(df))

# 2. 处理缺失值
# city 缺失 -> 填充为 "未知"
df["city"] = df["city"].fillna("未知")

# discount 缺失 -> 填充为 0
df["discount"] = df["discount"].fillna(0)

# 3. 异常值处理
# 价格或数量异常（<=0）直接剔除
df = df[(df["price"] > 0) & (df["qty"] > 0)]

# 4. 重新计算 gross/net（防止异常数据）
df["gross"] = (df["price"] * df["qty"]).round(2)
df["shipping"] = df["shipping"].fillna(0)
df["net"] = (df["gross"] - df["discount"] + df["shipping"]).round(2)

print("=== 清洗后缺失情况 ===")
print(df.isna().sum())
print("清洗后行数:", len(df))

df.to_csv("data/orders_clean.csv", index=False)
print("清洗完成：data/orders_clean.csv")
