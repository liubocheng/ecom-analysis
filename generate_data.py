import random
from datetime import datetime, timedelta
import pandas as pd

random.seed(42)

CATEGORIES = [
    ("手机", 2500, 6000),
    ("电脑", 5000, 12000),
    ("家电", 800, 5000),
    ("服饰", 80, 800),
    ("美妆", 60, 600),
    ("食品", 10, 200),
]

CHANNELS = ["自然流量", "搜索广告", "直播", "推荐", "老客回访"]
CITIES = ["北京", "上海", "广州", "深圳", "杭州", "成都", "武汉", "南京", "西安", "长沙"]
PAYMENTS = ["支付宝", "微信", "银行卡"]

def random_date(days=120):
    start = datetime.now() - timedelta(days=days)
    offset = random.randint(0, days * 24 * 60)
    return start + timedelta(minutes=offset)

def make_order(i):
    order_id = f"O{2026}{i:05d}"
    user_id = f"U{random.randint(1, 500):04d}"
    category, low, high = random.choice(CATEGORIES)
    price = round(random.uniform(low, high), 2)
    qty = random.randint(1, 3)
    channel = random.choice(CHANNELS)
    city = random.choice(CITIES)
    payment = random.choice(PAYMENTS)
    is_member = random.choice([True, False, False])  # 约 1/3 为会员
    discount_rate = random.choice([0, 0, 5, 10, 15])
    status = random.choices(
        ["paid", "shipped", "completed", "cancelled", "refunded"],
        weights=[30, 25, 35, 5, 5],
        k=1
    )[0]

    gross = price * qty
    discount = round(gross * discount_rate / 100, 2)
    shipping = 0 if gross >= 199 else 8

    net = gross - discount + shipping
    if status in ("cancelled", "refunded"):
        net = 0
        discount = 0
        shipping = 0

    return {
        "order_id": order_id,
        "user_id": user_id,
        "order_time": random_date().strftime("%Y-%m-%d %H:%M:%S"),
        "category": category,
        "price": price,
        "qty": qty,
        "gross": round(gross, 2),
        "discount": discount,
        "shipping": shipping,
        "net": round(net, 2),
        "channel": channel,
        "city": city,
        "payment": payment,
        "is_member": is_member,
        "status": status
    }

def inject_noise(df):
    # 1% 缺失城市
    idx_city = df.sample(frac=0.01, random_state=1).index
    df.loc[idx_city, "city"] = None

    # 1% 缺失折扣
    idx_discount = df.sample(frac=0.01, random_state=2).index
    df.loc[idx_discount, "discount"] = None

    # 1% 重复订单
    dup = df.sample(frac=0.01, random_state=3)
    df = pd.concat([df, dup], ignore_index=True)

    return df.sample(frac=1, random_state=4).reset_index(drop=True)

def main():
    rows = [make_order(i) for i in range(1, 2001)]
    df = pd.DataFrame(rows)
    df = inject_noise(df)

    df.to_csv("data/orders.csv", index=False)
    print("生成完成：data/orders.csv")
    print(df.head(5))

if __name__ == "__main__":
    import os
    os.makedirs("data", exist_ok=True)
    main()
