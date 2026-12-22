#!/usr/bin/env python3
"""将核对过的简历建议排成单文件 HTML。用法与输入格式见 references/review.md。"""
import argparse
import json
from html import escape
from pathlib import Path

CSS = """
:root{--ink:#172b3b;--muted:#526372;--line:#d6dfdf;--green:#086452;--paper:#fff}
*{box-sizing:border-box}
body{margin:0;background:#f2f5f4;color:var(--ink);font:16px/1.75 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif;overflow-wrap:anywhere}
main{width:min(960px,100%);margin:0 auto;padding:48px 30px}
header{border-top:5px solid var(--ink);padding:20px 0}
.top{display:flex;justify-content:space-between;align-items:center;gap:1em;flex-wrap:wrap}
.kicker,.index{font-weight:700;font-size:14px;color:var(--green);letter-spacing:.06em}
h1,h2,h3,p{margin:0}h1{font-size:clamp(28px,5vw,40px);line-height:1.32;margin:16px 0}
h2{font-size:22px;margin:32px 0 12px}h3{font-size:19px;line-height:1.55}
.note,footer{font-size:14px;color:var(--muted)}
.lead{font-size:18px;line-height:1.8}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:14px}
section,article{border:1px solid var(--line);border-radius:12px;padding:22px;background:var(--paper)}
section{border-top:3px solid var(--green)}
section p{margin:9px 0 0}
article{margin:14px 0 18px}
article h3{margin-top:6px}
blockquote{border-left:3px solid #aa7550;background:#fbf5ee;padding:12px 16px;margin:15px 0;color:#623e22}
.edit{padding:14px 16px;margin:14px 0;background:#ecf6f1;border-radius:6px}
.edit b,section strong,summary{color:var(--green)}
details{border-top:1px solid var(--line);padding-top:12px}
summary{cursor:pointer;font-weight:600}
details p{margin-top:10px}
footer{border-top:1px solid var(--line);padding-top:18px;margin-top:26px}
@media(max-width:560px){main{padding:24px 15px}section,article{padding:16px}.top{gap:4px}}
@media print{body{background:white;font-size:11pt}main{padding:0}section,article{break-inside:avoid}h2{break-after:avoid}details>p{display:block}summary{list-style:none}}
"""


def field(entry, key):
    value = entry.get(key) if isinstance(entry, dict) else None
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"请检查字段 {key}，应为非空字符串。")
    return escape(value.strip())


def render(data):
    def items(key):
        value = data.get(key)
        if not isinstance(value, list) or not value:
            raise ValueError(f"{key} 应为非空数组。")
        return value

    title = field(data, "title")
    parts = [f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
<title>{title}</title><style>{CSS}</style></head><body><main>
<header><div class="top"><span class="kicker">Prepare for Job Interviews · 简历诊断</span>
<span class="note">{field(data, 'source')}</span></div>
<h1>{title}</h1><p class="lead">{field(data,'verdict')}</p></header>
<div class="grid">"""]
    for track in items("tracks"):
        parts.append(f"""<section><h3>{field(track,'name')}</h3>
<p><strong>可保留</strong>　{field(track,'evidence')}</p>
<p><strong>需核实</strong>　{field(track,'gap')}</p></section>""")
    parts.append('</div><h2>优先修改的内容</h2>')
    for n, item in enumerate(items("issues"), 1):
        parts.append(f"""<article><div class="index">{n:02d}　{field(item,'where')}</div>
<h3>{field(item,'title')}</h3><blockquote>{field(item,'quote')}</blockquote>
<p>{field(item,'why')}</p><div class="edit"><b>建议写法</b><p>{field(item,'edit')}</p></div>
<details><summary>面试追问　{field(item,'ask')}</summary>
<p>{field(item,'check')}</p></details></article>""")
    parts.append(f"<footer>{field(data,'scope')}</footer></main></body></html>")
    return "\n".join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.suffix.lower() != ".html":
        parser.error("请指定新的 .html 文件。")
    try:
        page = render(json.loads(args.input.read_text(encoding="utf-8")))
        with args.output.open("x", encoding="utf-8") as target:
            target.write(page)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
