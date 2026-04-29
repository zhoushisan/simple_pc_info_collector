# -*- coding: utf-8 -*-
import html
from collections import defaultdict


def export_html(result, path):
    groups = defaultdict(list)
    for item in result.items:
        groups[item.category].append(item)

    parts = []
    parts.append("""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>计算机信息采集报告</title>
<style>
body { font-family: Microsoft YaHei, Segoe UI, Arial; background:#f5f7fb; color:#222; padding:24px; }
h1 { margin-bottom:4px; }
.card { background:#fff; border:1px solid #dde3ef; border-radius:10px; margin:16px 0; padding:16px; }
table { width:100%; border-collapse:collapse; }
th,td { border-bottom:1px solid #eef1f6; padding:8px; text-align:left; vertical-align:top; }
th { background:#f7f9fd; }
pre { white-space:pre-wrap; word-break:break-all; background:#f8fafc; padding:8px; border-radius:6px; }
</style>
</head>
<body>
""")
    parts.append("<h1>计算机信息采集报告</h1>")
    parts.append(f"<p>采集时间：{html.escape(result.collect_time)}</p>")

    for category, items in groups.items():
        parts.append('<div class="card">')
        parts.append(f"<h2>{html.escape(category)}</h2>")
        parts.append("<table><tr><th>名称</th><th>值</th><th>详情</th></tr>")
        for item in items:
            parts.append("<tr>")
            parts.append(f"<td>{html.escape(str(item.name))}</td>")
            parts.append(f"<td>{html.escape(str(item.value))}</td>")
            parts.append(f"<td><pre>{html.escape(str(item.detail or ''))}</pre></td>")
            parts.append("</tr>")
        parts.append("</table></div>")

    parts.append("</body></html>")
    path.write_text("\n".join(parts), encoding="utf-8")
