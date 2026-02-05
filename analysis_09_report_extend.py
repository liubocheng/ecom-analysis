import pandas as pd
from pathlib import Path

price_band = pd.read_csv("data/summary_price_band.csv")
user_band = pd.read_csv("data/summary_user_band.csv")
channel_roi = pd.read_csv("data/summary_channel_roi.csv")

# 取关键结论
top_band = price_band.sort_values("gmv", ascending=False).iloc[0]
top_roi = channel_roi.sort_values("roi", ascending=False).iloc[0]

lines = []
lines.append("")
lines.append("## 4. 价格区间分析")
lines.append(f"- GMV 贡献最高区间: {top_band['price_band']}（GMV {top_band['gmv']:.2f}）")
lines.append("- 价格区间（订单维度）:")
lines.append(price_band.to_string(index=False))
lines.append("")
lines.append("- 用户画像（用户维度）:")
lines.append(user_band.to_string(index=False))

lines.append("")
lines.append("## 5. 渠道 ROI 模拟")
lines.append(f"- ROI 最高渠道: {top_roi['channel']}（ROI {top_roi['roi']:.2f}）")
lines.append(channel_roi.sort_values("roi", ascending=False).to_string(index=False))

report_path = Path("data/report.md")
if report_path.exists():
    content = report_path.read_text(encoding="utf-8")
else:
    content = "# 电商订单分析报告（自动生成）\n"

report_path.write_text(content + "\n".join(lines), encoding="utf-8")
print("已更新：data/report.md")
