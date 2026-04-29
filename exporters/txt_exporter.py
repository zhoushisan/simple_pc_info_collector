# -*- coding: utf-8 -*-


def export_txt(result, path):
    lines = []
    lines.append(f"采集时间: {result.collect_time}")
    lines.append("=" * 80)

    last_category = None
    for item in result.items:
        if item.category != last_category:
            lines.append("")
            lines.append(f"[{item.category}]")
            last_category = item.category

        lines.append(f"- {item.name}: {item.value}")
        if item.detail:
            for line in str(item.detail).splitlines():
                lines.append(f"    {line}")

    path.write_text("\n".join(lines), encoding="utf-8")
