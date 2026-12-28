#!/usr/bin/env python3
"""Looks for the usual faults in finished e-mails: python3 scripts/check.py out/*.html
Ends with an error when something must be repaired. It cannot tell how a mail looks: see references/test.md."""
import pathlib
import re
import sys

bad = 0
if len(sys.argv) < 2:
    sys.exit(__doc__)
for file in map(pathlib.Path, sys.argv[1:]):
    page, faults = file.read_text(encoding="utf-8"), []
    size = len(page.encode()) / 1024
    if size > 100:
        faults.append(f"{size:.0f} KB: Gmail cuts messages off at about 102 KB")
    if re.search(r"<(script|form|iframe|video)\b", page, re.I):
        faults.append("script, form, iframe and video do not work in mail")
    if re.search(r'(src|background)="data:', page):
        faults.append("pictures inside the message (data:) are not shown by Gmail: use an https address")
    for src in re.findall(r'<img[^>]*?\bsrc="([^"]*)"', page):
        if not src.startswith(("https://", "{{", "cid:")):
            faults.append(f"picture without an https address: {src[:70]}")
        elif src.lower().split("?")[0].endswith((".svg", ".webp")):
            faults.append(f"SVG and WebP are not shown everywhere, use PNG or JPG: {src[:70]}")
    faults += [f"picture without alt: {tag[:70]}" for tag in re.findall(r"<img\b[^>]*>", page) if " alt=" not in tag]
    for link in re.findall(r'href="([^"]*)"', page):
        if not re.match(r"https://|mailto:|\{\{", link):
            faults.append(f"link that leads nowhere: {link[:70]}")
    for what, pattern in {"language (lang)": r"<html[^>]* lang=", "dark colours": r"prefers-color-scheme:\s*dark",
                          "title": r"<title>[^<]+</title>", "width on phones": r'name="viewport"'}.items():
        if not re.search(pattern, page):
            faults.append(f"missing: {what}")
    buttons = len(re.findall(r'class="btn"', page))
    if buttons > 1:
        faults.append(f"{buttons} buttons: one message asks for one thing")
    if re.search(r'class="code\b', page) and re.search(r"unsubscribe|choose which|اختر الرسائل", page, re.I):
        faults.append("a code is always sent: no link to turn it off")
    text = file.with_suffix(".txt")
    if not text.exists() or not text.read_text(encoding="utf-8").strip():
        faults.append("no plain text beside it (same name, .txt)")
    print(f"{'REPAIR' if faults else 'good  '} {file.name} ({size:.0f} KB)")
    for fault in dict.fromkeys(faults):
        print(f"        - {fault}")
    bad += bool(faults)
sys.exit(1 if bad else 0)
