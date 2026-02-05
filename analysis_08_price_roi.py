import pandas as pd

df = pd.read_csv("data/orders_clean.csv")
df["order_time"] = pd.to_datetime(df["order_time"])

# 有效订单
valid = df[~df["status"].isin(["cancelled", "refunded"])].copy()

# ==========================
# 1) 价格区间分析
# ==========================
q25 = valid["net"].quantile(0.25)
q75 = valid["net"].quantile(0.75)

def price_band(x):
    if x <= q25:
        return "低客单"
    if x >= q75:
        return "高客单"
    return "中客单"

valid["price_band"] = valid["net"].apply(price_band)

band_summary = valid.groupby("price_band").agg(
    orders=("order_id", "count"),
    users=("user_id", "nunique"),
    gmv=("net", "sum"),
    items=("qty", "sum"),
    member_rate=("is_member", "mean")
).reset_index()

band_summary["aov"] = (band_summary["gmv"] / band_summary["orders"]).round(2)
band_summary["member_rate"] = (band_summary["member_rate"] * 100).round(2)

print("=== 价格区间（订单维度） ===")
print(band_summary.sort_values("gmv", ascending=False))

# 用户画像：按用户平均客单价分组
user_aov = valid.groupby("user_id").agg(
    user_orders=("order_id", "count"),
    user_gmv=("net", "sum"),
    member=("is_member", "mean")
).reset_index()
user_aov["user_aov"] = (user_aov["user_gmv"] / user_aov["user_orders"]).round(2)

u25 = user_aov["user_aov"].quantile(0.25)
u75 = user_aov["user_aov"].quantile(0.75)

def user_band(x):
    if x <= u25:
        return "低客单用户"
    if x >= u75:
        return "高客单用户"
    return "中客单用户"

user_aov["user_band"] = user_aov["user_aov"].apply(user_band)

user_summary = user_aov.groupby("user_band").agg(
    users=("user_id", "count"),
    avg_orders=("user_orders", "mean"),
    avg_gmv=("user_gmv", "mean"),
    avg_aov=("user_aov", "mean"),
    member_rate=("member", "mean")
).reset_index()

user_summary["member_rate"] = (user_summary["member_rate"] * 100).round(2)
user_summary = user_summary.round(2)

print("\n=== 价格区间（用户维度画像） ===")
print(user_summary)

band_summary.to_csv("data/summary_price_band.csv", index=False)
user_summary.to_csv("data/summary_user_band.csv", index=False)

# ==========================
# 2) 渠道 ROI 模拟
# ==========================
channel = valid.groupby("channel").agg(
    orders=("order_id", "count"),
    gmv=("net", "sum")
).reset_index()

# 模拟投放成本比例（你可以自己改）
spend_rate = {
    "自然流量": 0.02,
    "搜索广告": 0.08,
    "直播": 0.10,
    "推荐": 0.06,
    "老客回访": 0.03
}

def get_rate(ch):
    return spend_rate.get(ch, 0.05)

channel["spend_rate"] = channel["channel"].apply(get_rate)
channel["spend"] = (channel["gmv"] * channel["spend_rate"]).round(2)
channel["profit"] = (channel["gmv"] - channel["spend"]).round(2)
channel["roi"] = (channel["profit"] / channel["spend"]).round(2)

print("\n=== 渠道 ROI 模拟 ===")
print(channel.sort_values("roi", ascending=False))

channel.to_csv("data/summary_channel_roi.csv", index=False)

print("\n已保存：")
print("data/summary_price_band.csv")
print("data/summary_user_band.csv")
print("data/summary_channel_roi.csv")
