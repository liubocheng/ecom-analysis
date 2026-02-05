import pandas as pd
import matplotlib.pyplot as plt

# 读汇总数据
monthly = pd.read_csv("data/summary_monthly.csv")
category = pd.read_csv("data/summary_category.csv")

# 1. 月度 GMV 折线图
plt.figure(figsize=(8, 4))
plt.plot(monthly["month"], monthly["gmv"], marker="o")
plt.title("Monthly GMV")
plt.xlabel("Month")
plt.ylabel("GMV")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("data/monthly_gmv.png")
print("已保存：data/monthly_gmv.png")

# 2. 类目 GMV 柱状图
category_sorted = category.sort_values("gmv", ascending=False)
plt.figure(figsize=(8, 4))
plt.bar(category_sorted["category"], category_sorted["gmv"])
plt.title("GMV by Category")
plt.xlabel("Category")
plt.ylabel("GMV")
plt.tight_layout()
plt.savefig("data/category_gmv.png")
print("已保存：data/category_gmv.png")
