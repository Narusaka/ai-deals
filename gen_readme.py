import json, datetime
d=json.load(open('data.json'))
cats=['领 Token','会员限免','游戏限免','云算力','域名','话费流量','我是学生']
today=datetime.date.today().isoformat()
out=[f"# AI 羊毛站 · sitohsu.com\n",
"每日更新的免费活动汇总：免费 Token、会员限免、游戏限免、云算力、免费域名、话费流量。\n",
"**👉 在线版（卡片式浏览、弹窗看领取步骤）：https://sitohsu.com**\n",
f"共 {len(d)} 条活动 · 更新于 {today} · 觉得有用点个 ⭐ Star 支持一下\n"]
for c in cats:
    items=[x for x in d if x.get('cat')==c]
    if not items: continue
    out.append(f"\n## {c}\n")
    out.append("| 活动 | 说明 | 截止 | 入口 |")
    out.append("|---|---|---|---|")
    for x in items:
        t=x['title'].replace('|','/')
        desc=x.get('desc','').replace('|','/')
        dl=x.get('deadline','长期')
        out.append(f"| {t} | {desc} | {dl} | [去领取]({x['url']}) |")
out.append("\n## 贡献\n发现新的羊毛活动？欢迎提 Issue 或 PR 修改 `data.json`，合并后会同步到 sitohsu.com。\n")
out.append("\n活动信息来自公开渠道，领取条件以官方页面为准，限时活动请注意截止时间。\n")
open('README.md','w').write("\n".join(out))
print("ok",len(d))
