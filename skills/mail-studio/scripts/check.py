#!/usr/bin/env python3
"""Looks for the usual faults in finished e-mails: python3 scripts/check.py out/*.html
Ends with an error when something must be repaired. It cannot tell how a mail looks: see references/test.md."""
import html
import pathlib
import re
import sys

RTL = {"ar", "he", "fa", "ur"}


def value(tag, name):
    """What an attribute of a tag holds, whichever quotes stand around it. None when it is not there."""
    m = re.search(rf"""\s{name}\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", tag, re.I)
    return None if not m else html.unescape(next(x for x in m.groups() if x is not None)).strip()


def look(page, text, subject):
    """The faults of one mail. text and subject are None when there is no such file."""
    faults = []
    size = len(page.encode()) / 1024
    if size > 100:
        faults.append(f"{size:.0f} KB: Gmail cuts messages off at about 102 KB")
    if re.search(r"<(script|form|iframe|video)\b", page, re.I):
        faults.append("script, form, iframe and video do not work in mail")

    # tags of a template engine may hold > and quotes of their own
    tags = re.findall(r"<[a-z](?:\{\{.*?\}\}|\{%.*?%\}|[^>])*>", page, re.I)
    images = [t for t in tags if re.match(r"<img\b", t, re.I)]
    pictures = [value(t, "src") or "" for t in images]
    pictures += [x for x in (value(t, "background") for t in tags) if x]
    pictures += [html.unescape(x).strip(" '\"") for x in re.findall(r"url\((.*?)\)", page)]
    for src in pictures:
        if src.startswith("data:"):
            faults.append("pictures inside the message (data:) are not shown by Gmail: use an https address")
        elif not src.startswith(("https://", "{{", "{%", "cid:")):
            faults.append(f"picture without an https address: {src[:70]}")
        elif src.lower().split("?")[0].endswith((".svg", ".webp")):
            faults.append(f"SVG and WebP are not shown everywhere, use PNG or JPG: {src[:70]}")
    faults += [f"picture without alt: {t[:70]}" for t in images if value(t, "alt") is None]
    for link in (value(t, "href") for t in tags if re.match(r"<(a|v:roundrect)\b", t, re.I)):
        if link is not None and not re.match(r"https://|mailto:|tel:|\{\{|\{%(?!\s*url\b)", link):
            faults.append(f"link without a whole https address: {link[:70] or '(empty)'}")

    root = next((t for t in tags if re.match(r"<html\b", t, re.I)), "")
    lang = (value(root, "lang") or "").lower().split("-")[0]
    if not lang:
        faults.append("missing: language (lang)")
    if lang in RTL and (value(root, "dir") or "").lower() != "rtl":
        faults.append('missing: dir="rtl", this language is read from the right')
    for what, pattern in {"dark colours": r"prefers-color-scheme:\s*dark", "title": r"<title>[^<]+</title>",
                          "width on phones": r"""name=["']?viewport"""}.items():
        if not re.search(pattern, page):
            faults.append(f"missing: {what}")
    buttons = len(re.findall(r'class="btn"', page))
    if buttons > 1:
        faults.append(f"{buttons} buttons: one message asks for one thing")
    if re.search(r'class="code\b', page) and re.search(r"unsubscribe|choose which|اختر الرسائل", page, re.I):
        faults.append("a code is always sent: no link to turn it off")
    if not (text or "").strip():
        faults.append("no plain text beside it (same name, .txt)")
    if subject is not None and (not subject.strip() or "\n" in subject.strip()):
        faults.append("the subject must be one line with words in it")
    return list(dict.fromkeys(faults))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    bad = 0
    for file in map(pathlib.Path, sys.argv[1:]):
        page = file.read_text(encoding="utf-8")
        text, subject = (f.read_text(encoding="utf-8") if f.exists() else None
                         for f in (file.with_suffix(".txt"), file.with_suffix(".subject.txt")))
        faults = look(page, text, subject)
        print(f"{'REPAIR' if faults else 'good  '} {file.name} ({len(page.encode()) / 1024:.0f} KB)")
        for fault in faults:
            print(f"        - {fault}")
        bad += bool(faults)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
