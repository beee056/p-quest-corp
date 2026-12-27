"""p-quest.com の静的ページに文節の <wbr> を入れる (2026-12-27 スマホ表示の直し).

iPhone の Safari は word-break:auto-phrase を使えないため、見出しや短い文が語の途中で
折れていた。文節の切れ目に <wbr> を入れ、CSS の keep-all と組で文節だけで折り返す。
文章を直したあとは、もう一度かける (何度かけても同じ結果。手で <wbr> を入れた要素は触らない)。
  python3 phrase-build/apply.py
文節の判定は BudouX (Google, Apache License 2.0) の日本語モデル budoux-ja.json。
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from phrase_wrap import DEFAULT_TAGS, bind_numbers, wrap_html  # noqa: E402

ROOT = os.path.dirname(HERE)
BASE = set(DEFAULT_TAGS) | {"dd", "td", "li"}
# 本文も keep-all で組んでいるページ (index / company / profile) は段落にも入れる
KEEPALL_PAGES = {"index.html", "company.html", "profile.html"}
CLASSES = ("c", "k", "jp", "map-cell", "domain-head", "eyebrow", "label", "tag", "chip")

files = [f for f in sorted(os.listdir(ROOT)) if f.endswith(".html")] + ["books/index.html"]
for rel in files:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p) or rel == "sp-check.html":
        continue
    tags = BASE | {"p"} if rel in KEEPALL_PAGES else BASE
    s = open(p, encoding="utf-8").read()
    t = bind_numbers(wrap_html(s, tags=tags, classes=CLASSES))
    if t != s:
        open(p, "w", encoding="utf-8").write(t)
        print("updated", rel)
