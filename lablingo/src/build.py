"""
Builds the single-file app LabLingo.html from web/template.html and web/kb.json.
Run after kb.py:  python src/build.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
template = open(os.path.join(ROOT, "web", "template.html"), encoding="utf-8").read()
kb = json.load(open(os.path.join(ROOT, "web", "kb.json"), encoding="utf-8"))
kb_js = json.dumps(kb, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = template.replace("/*__KB__*/", kb_js, 1)
out = os.path.join(ROOT, "LabLingo.html")
open(out, "w", encoding="utf-8").write(html)
print(f"Built {out} ({len(html) / 1024:.0f} KB)")
