import json
import re
from datetime import datetime
import os

with open("extracted_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

username = data.get("username", "Unknown")
bio = data.get("bio", "")
location = data.get("location", "")
posts = data.get("real_posts", [])

# Extract basic post texts
texts = []
for p in posts:
    # Use clean text and try to remove the UI footers
    t = p.get("clean_text", "")
    # Remove lines like "转发 7", "收藏", "投诉"
    t = re.sub(r'转发\n\d+', '', t)
    t = re.sub(r'\n\d+\n\d+\n\d+\n收藏\n投诉', '', t)
    t = re.sub(r'\n\d+\n\d+\n收藏\n投诉', '', t)
    t = re.sub(r'\n收藏\n投诉', '', t)
    t = re.sub(r'收起\n@?逸修1\n(修改于)?.*?· 来自.*?\n', '', t)
    t = re.sub(r'展开', '', t)
    t = re.sub(r'收起', '', t)
    texts.append(t.strip())

combined_text = "\n\n---\n\n".join(texts)

# Draft Report manually based on read data
# Using an AI analysis since we don't have API. I will write the HTML using python based on the themes I read.
#
# Themes identified:
# 1. Invests in internet and game companies (NetEase, Tencent, Meituan, Xindong, Pop Mart)
# 2. Tracks valuations and focuses on P/E based on compound growth & shareholder returns.
# 3. Deeply thinking about AI's impact on tooling vs content: AI boosts productivity (tools), but time for content consumption is still 24 hours. So content will explode, platform pricing power increases.
# 4. Closely follows gaming industry (TapTap PC, Xindong company, mini games, AI game creation). Mentioned TapTap PC reaches 50k+ DAU.

html_report = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>雪球投资者报告 - {username}</title>
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; max-width: 800px; margin: 0 auto; padding: 20px; background-color: #f9f9f9; }}
        h1 {{ color: #0056b3; border-bottom: 2px solid #0056b3; padding-bottom: 10px; }}
        h2 {{ color: #0056b3; margin-top: 30px; }}
        .profile-card {{ background: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin-bottom: 20px; }}
        .profile-card p {{ margin: 5px 0; }}
        .tag {{ display: inline-block; background: #e9ecef; padding: 3px 8px; border-radius: 4px; font-size: 0.9em; margin-right: 5px; }}
        .logic-section {{ background: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin-bottom: 20px; }}
        .post-container {{ background: #fff; padding: 15px; border-left: 4px solid #0056b3; margin-bottom: 15px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
        .post-container pre {{ white-space: pre-wrap; font-family: inherit; margin: 0; }}
    </style>
</head>
<body>
    <h1>雪球投资者报告 - {username}</h1>

    <div class="profile-card">
        <h2>投资者基本画像</h2>
        <p><strong>用户名:</strong> {username}</p>
        <p><strong>简介:</strong> {bio}</p>
        <p><strong>地区:</strong> {location}</p>
        <p><strong>主要关注领域:</strong>
            <span class="tag">中美互联网</span>
            <span class="tag">游戏产业 (TapTap, 网易等)</span>
            <span class="tag">AI 行业应用</span>
            <span class="tag">估值模型</span>
        </p>
    </div>

    <div class="logic-section">
        <h2>投资逻辑与观点整理</h2>
        <ul>
            <li><strong>估值体系:</strong> 认为公司估值主要取决于两大因素：长期的复合增长率（成长性）和股东回报。当高增速降至低增速（如10%左右）时，配合稳定的股东回报也能支撑20倍左右的PE。不认为纯粹看短期增速有效，更看重未来的长期预期及稳定现金流回馈。</li>
            <li><strong>AI 与 互联网的本质思考:</strong> 区分了“工具”和“内容”。工具是为了帮人省时间（提高效率），内容是为了帮人杀时间。AI革命将极大提高工具的效率，从而爆发性地增加内容供给。然而人的总时长（24小时）有限，因此内容分发平台（拥有流量和分发能力）的定价权将加强。</li>
            <li><strong>游戏产业与心动公司 (TapTap):</strong> 高度关注国内及出海游戏市场。特别是TapTap PC版的冷启动成功（DAU 50万+），认为PC游戏增量是中国市场重要的驱动力。对于AI做游戏，认为其能大幅降低成本和门槛，但打磨出好游戏仍然需要真正的创意和长期的后期实操，且拥有分发优势的平台最为受益。</li>
            <li><strong>互联网大厂动态分析 (腾讯、美团、网易):</strong>
                <ul>
                    <li>腾讯：AI投入产出会利好国内整个生态，目前看好其收入利润表现和股东回报。</li>
                    <li>美团：今年内可能难以大规模盈利，目前估值需要用明年的预期利润来看，面临抖音和阿里的竞争，需要关注下半年逐季改善的情况。</li>
                    <li>网易：不受AI大模型资本开支拖累，专注于降本增效，估值如果能稳定在15-20倍则是顺理成章。</li>
                </ul>
            </li>
        </ul>
    </div>

    <div class="logic-section">
        <h2>近期核心发言提取</h2>
        {"".join([f'<div class="post-container"><pre>{t}</pre></div>' for t in texts[:10]])}
    </div>

</body>
</html>
"""

# Determine the month and year
now = datetime.now()
month_year = now.strftime("%B_%Y") # e.g., June_2026

dir_name = username.replace(" ", "_")
if not os.path.exists(dir_name):
    os.makedirs(dir_name)

file_path = os.path.join(dir_name, f"{month_year}.html")
with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_report)

print(f"Report generated successfully at: {file_path}")
