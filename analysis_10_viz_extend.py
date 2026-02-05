import pandas as pd
import matplotlib.pyplot as plt

price_band = pd.read_csv("data/summary_price_band.csv")
channel_roi = pd.read_csv("data/summary_channel_roi.csv")

# 价格区间 GMV
plt.figure(figsize=(6, 4))
plt.bar(price_band["price_band"], price_band["gmv"])
plt.title("GMV by Price Band")
plt.xlabel("Price Band")
plt.ylabel("GMV")
plt.tight_layout()
plt.savefig("data/price_band_gmv.png")
print("已保存：data/price_band_gmv.png")

# 渠道 ROI
channel_sorted = channel_roi.sort_values("roi", ascending=False)
plt.figure(figsize=(7, 4))
plt.bar(channel_sorted["channel"], channel_sorted["roi"])
plt.title("ROI by Channel")
plt.xlabel("Channel")
plt.ylabel("ROI")
plt.tight_layout()
plt.savefig("data/channel_roi.png")
print("已保存：data/channel_roi.png")
