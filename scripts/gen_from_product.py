# -*- coding: utf-8 -*-
"""从私有仓 newowo-product 的系列 CSV 生成对外 Wiki 页面。

用法:
    python scripts/gen_from_product.py <newowo-product 本地路径>

只输出公开字段，绝不包含：成本价、内部价格、负责人、内部编号。
"""
import csv
import io
import os
import sys

SERIES = [
    ("耘光", "YG", "智慧农业", "智能气象站、智能水闸等农业物联网设备"),
    ("联空", "LK", "无人机", "无人机整机系列"),
    ("瞰空", "KK", "无人机", "RID 雷达、智能摄影机、PSDK 挂载与冷链设备"),
    ("枢空", "SK", "起降平台", "起降枢纽、机场、外卖柜与换电机巢"),
]

PUBLIC_COLUMNS = ["产品中文名", "备注", "SKU编码", "版本号", "定价档位", "上市时间"]
HEADER_CN = ["产品名称", "规格说明", "SKU", "版本", "公开定价", "上市时间"]


def load(src_root, series):
    path = os.path.join(src_root, "%s-%s" % (series[0], series[1]), "products.csv")
    if not os.path.exists(path):
        return []
    with io.open(path, encoding="utf-8-sig", newline="") as f:
        return [r for r in csv.DictReader(f) if r.get("产品中文名")]


def table(rows):
    if not rows:
        return ["当前暂无已公开产品。", ""]
    out = ["| " + " | ".join(HEADER_CN) + " |", "|" + "---|" * len(HEADER_CN)]
    for r in rows:
        cells = [r.get(c) or "-" for c in PUBLIC_COLUMNS]
        out.append("| " + " | ".join(cells) + " |")
    out.append("")
    return out


def build_home(data):
    lines = [
        "# NewWo 产品 Wiki",
        "",
        "NewWo 各产品系列的对外产品目录。",
        "",
        "## 产品系列",
        "",
        "| 系列 | 英文 | 板块 | 产品数 | 说明 |",
        "|---|---|---|---|---|",
    ]
    for s, en, seg, desc in SERIES:
        lines.append("| [%s](%s-%s) | %s | %s | %d | %s |"
                     % (s, s, en, en, seg, len(data[s]), desc))
    lines += [
        "",
        "全部产品见 [产品总览](产品总览)。",
        "",
        "> 本 Wiki 由内部产品主数据自动生成，仅包含对外公开信息。产品规格与定价如有调整，以最新发布版本为准。",
        "",
    ]
    return "\n".join(lines)


def build_overview(data):
    lines = ["# 产品总览", "", "所有系列的公开产品清单。", ""]
    for s, en, seg, _ in SERIES:
        rows = data[s]
        lines += ["## %s（%s）%s" % (s, en, seg), ""]
        lines += table(rows)
    return "\n".join(lines)


def build_series(series, rows):
    s, en, seg, desc = series
    lines = [
        "# %s（%s）" % (s, en),
        "",
        "- 板块：%s" % seg,
        "- 说明：%s" % desc,
        "- 产品数量：%d" % len(rows),
        "",
        "## 产品清单",
        "",
    ]
    lines += table(rows)
    lines += ["返回 [产品总览](产品总览) ｜ [首页](Home)", ""]
    return "\n".join(lines)


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join("..", "product")
    out_dir = os.path.join(os.getcwd(), "wiki")
    os.makedirs(out_dir, exist_ok=True)

    data = {s[0]: load(src, s) for s in SERIES}

    pages = {"Home.md": build_home(data), "产品总览.md": build_overview(data)}
    for s in SERIES:
        pages["%s-%s.md" % (s[0], s[1])] = build_series(s, data[s[0]])

    for name, content in pages.items():
        with io.open(os.path.join(out_dir, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print("生成", name)

    for s, en, _, _ in SERIES:
        print("%s(%s): %d 条" % (s, en, len(data[s])))


if __name__ == "__main__":
    main()
