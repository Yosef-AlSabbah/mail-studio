#!/usr/bin/env python3
"""Builds e-mails in the letter design. Needs only Python.

    python3 scripts/build.py --brand brand.json --out out mails/*.json

Each mail becomes NAME.html, NAME.txt (send both, as one multipart message) and NAME.subject.txt. Placeholders such as
{{ name }} stay as they are, for the template engine of the app. With --values FILE.json they are filled in, to look at
the mail with real, long and empty values. The parts of a mail are described in references/build.md."""
import argparse
import colorsys
import html
import json
import pathlib
import re
import sys

SANS = "'Google Sans',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Arial,'Noto Sans Arabic',Tahoma,sans-serif"
RTL = {"ar", "he", "fa", "ur"}
MOODS = {"calm": ("", ""), "trouble": ("#B13E27", "#FF9A7F"), "done": ("#23704E", "#8FE0B4")}
INK, MUTED, LINE, PAPER, PAGE = "#1F1A1D", "#6F646B", "#E9E3E7", "#FFFFFF", "#F4F1F3"
D_INK, D_MUTED, D_LINE, D_PAPER, D_PAGE = "#F3EDF0", "#B5A8B0", "#40363C", "#1F1A1D", "#141012"
T = 'role="presentation" border="0" cellpadding="0" cellspacing="0"'
BLOCKS = {"text", "code", "timeline", "rows", "button", "quiet"}


TAG = re.compile(r"(\{\{.*?\}\}|\{%.*?%\})")
# What would be shown back to front inside a sentence from the right. A range such as 10:00-10:30 is left alone: read from
# the right it is correct as it stands.
LTR = re.compile(r"""
    https?://[^\s<>«»،؛]*[^\s<>«»،؛؟.,!?)]                       # a web address
  | (?<![\w.,:/])(?<![A-Za-z]-)(?:
        [-−]?[+\#€$£₪]\s?\d(?:[\d.,()\s-]*\d)?%?                # +34 950 555 014, $51.00, -$5, #1042
      | [-−]?\d(?:[\d.,:]*\d)?\s?(?:[€$£₪%]|(?:[A-Z]{2,3}|kg|km|cm|mm|ml)\b)   # 15%, -15%, 100 GB, 09:41 UTC
    )
  | (?<![\w.,:/-])(?:
        0\d{1,3}(?:[ -]\d{3,})+(?![\w:]|[.,/-]\d)              # 050 123 4567, 059-1234567
      | \d+(?:-\d+){2,}(?![\w:]|[.,/-]\d)                      # 2026-12-30
      | \d+(?:[ ]\d{2,})+(?![\w:]|[.,/-]\d)                    # 482 913
      | [-−]\d(?:[\d.,]*\d)?                                   # -5
    )""", re.X)


def escape(text, quote=False):
    """HTML-safe text; the tags of the template engine stay exactly as written."""
    return "".join(x if TAG.fullmatch(x) else html.escape(x, quote=quote) for x in TAG.split(text))


def isolate(text):
    """In text from the right: placeholders, amounts, dates, codes and phone numbers keep their own direction, with
    invisible marks."""
    return "".join(f"\u2068{x}\u2069" if x.startswith("{{") else x if x.startswith("{%")
                   else LTR.sub(lambda m: "\u2066" + m.group(0).replace(" ", "\u00a0") + "\u2069", x)
                   for x in TAG.split(text))


def turned(value, key=""):
    """The same mail with isolate() on everything that is read, and not on links, codes and tags."""
    if isinstance(value, dict):
        return {k: turned(v, k) for k, v in value.items()}
    if isinstance(value, list):
        return [turned(v, key) for v in value]
    return isolate(value) if isinstance(value, str) and key not in {"link", "code", "lang", "mood", "before", "after"} else value


def fill(text, values, safe):
    """For looking at a mail: {{ a.b|filter }} becomes the value, other tags disappear."""
    def one(m):
        name = re.match(r"\{\{\s*([\w.]+)", m.group(0))
        value = values
        for part in name.group(1).strip(".").split(".") if name else []:
            value = value.get(part) if isinstance(value, dict) else None
        if name and value is None:
            print(f"no value for {m.group(0)}", file=sys.stderr)
        return "" if not name or value is None else html.escape(str(value)) if safe else str(value)
    return TAG.sub(one, text)


def light(colour):
    c = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def ratio(a, b):
    x, y = sorted((light(a), light(b)), reverse=True)
    return (x + .05) / (y + .05)


def tone(colour, want):
    h, _, s = colorsys.rgb_to_hls(*(int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)))
    return "#" + "".join(f"{round(x * 255):02X}" for x in colorsys.hls_to_rgb(h, want, min(s, .6)))


def readable(colour):
    """The colour itself, or a darker one of the same hue when nobody could read it as text on the white sheet."""
    h, light_, s = colorsys.rgb_to_hls(*(int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)))
    while ratio(colour, PAPER) < 4.5:
        light_ -= .01
        colour = "#" + "".join(f"{round(x * 255):02X}" for x in colorsys.hls_to_rgb(h, light_, s))
    return colour


def ink_on(colour):
    return "#FFFFFF" if ratio("#FFFFFF", colour) >= 4.5 else "#1F1A1D"


def address(link, where):
    """Only web and mail addresses, telephone numbers, or one placeholder: never javascript: or data:."""
    if not re.match(r"(https://|mailto:|tel:\+?[\d-]+$|\{\{[^{}]+\}\}$|\{%[^{}]+%\}$)", link):
        sys.exit(f"{where}: {link!r} is not https://, mailto:, tel: or a {{{{ placeholder }}}}")
    return escape(link, True)


def words(text):
    """Escaped text with **bold**. Placeholders pass through untouched."""
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escape(text)).replace("\n", "<br>")


def plain(text):
    return re.sub(r"\*\*(.+?)\*\*", r"\1", text)


def listed(lines, before, after, last=""):
    """Rows of the plain text, one under the other. The tags touch the rows, or a loop would leave empty lines."""
    return (before + "\n".join(lines) + "\n" + after + last).strip("\n")


def button(label, link, brand, rtl):
    ink = ink_on(brand)
    width = max(120, len(label) * 9 + 48)
    face = escape(label)
    # Outlook on Windows ignores the padding of a link, so it gets a button drawn for it
    return (
        f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" href="{link}" style="height:44px;'
        f'v-text-anchor:middle;width:{width}px;" arcsize="18%" stroke="f" fillcolor="{brand}"><center style="color:{ink};'
        f'font-family:Segoe UI,Arial,sans-serif;font-size:15px;font-weight:bold;">{face}</center></v:roundrect><![endif]-->'
        f'<!--[if !mso]><!--><table {T} style="margin:8px 0 20px"><tr><td class="btn" bgcolor="{brand}" '
        f'style="border-radius:8px;background-color:{brand}"><a class="btn-a" href="{link}" style="display:inline-block;'
        f"padding:12px 22px;font:600 15px/20px {SANS};color:{ink};text-decoration:none;border-radius:8px\">{face}</a>"
        "</td></tr></table><!--<![endif]-->"
    )


def build(mail, brand, name):
    def need(where, *keys):
        for key in keys:
            if not where.get(key):
                sys.exit(f"{name}: {key!r} is missing")

    need(mail, "subject", "preheader", "title", "blocks")
    need(brand, "name", "colour", "pictures", "address")
    lang, mood, main = mail.get("lang", "en"), mail.get("mood", "calm"), brand["colour"].upper()
    if mood not in MOODS:
        sys.exit(f"{name}: mood is one of {', '.join(MOODS)}")
    if not re.fullmatch(r"#[0-9A-F]{6}", main):
        sys.exit(f"{main} is not a colour like #5B4B8A")
    rtl = lang.split("-")[0] in RTL
    where = brand["address"]
    if rtl:
        mail = turned(mail)
        # the address may be in Latin letters: each line takes the direction of its own first letter
        where = "\n".join(f"\u2068{isolate(x)}\u2069" for x in where.split("\n"))
    side, end, lh = ("right", "left", 28) if rtl else ("left", "right", 26)
    key, d_key = MOODS[mood][0] or readable(main), MOODS[mood][1] or tone(main, .82)
    d_btn = tone(main, .82)
    pics = brand["pictures"].rstrip("/")
    top, land = f"{pics}/top-{mood}.png", f"{pics}/land-{mood}{'-rtl' if rtl else ''}.png"
    font = lambda size, line, weight=400: f"font:{weight} {size}px/{line}px {SANS}"
    out, txt = [], []
    para = lambda t, css="", cls="ink": f'<p class="{cls}" style="margin:0 0 16px;{font(16, lh)};color:{INK};{css}">{t}</p>'

    for block in mail["blocks"]:
        kinds = BLOCKS & set(block)
        if len(kinds) != 1:
            sys.exit(f"{name}: a block has exactly one of {', '.join(sorted(BLOCKS))}: {block}")
        kind = kinds.pop()
        value = block[kind]
        before, after = block.get("before", ""), block.get("after", "")
        if not all(re.fullmatch(r"(\s*(\{\{.*?\}\}|\{%.*?%\}))*\s*", x) for x in (before, after)):
            sys.exit(f"{name}: 'before' and 'after' hold only tags of the template engine")
        if kind not in ("rows", "timeline"):
            out.append(before)
            txt.append(before)
        if kind == "text":
            out.append(para(words(value)))
            txt.append(plain(value))
        elif kind == "quiet":
            out.append(para(words(value), f"color:{MUTED};font-size:15px", "muted"))
            txt.append(plain(value))
        elif kind == "code":
            # always from left to right, and one piece of text, so that it can be copied
            out.append(f'<div style="margin:6px 0 24px"><span class="code ink" dir="ltr" style="{font(40, 48, 600)};'
                       f'letter-spacing:.04em;color:{INK};white-space:nowrap">{words(value)}</span></div>')
            txt.append(value)
        elif kind == "button":
            need(block, "link")
            link = address(block["link"], name)
            out.append(button(value, link, main, rtl))
            txt.append(f"{value}: {block['link']}")
        elif kind == "timeline":
            rows, lines = "", []
            for when, what, *now in value:
                strong = bool(now and now[0])
                colour, cls, dot = (key, "key", key) if strong else (MUTED, "muted", "#CFC4CB")
                rows += (
                    f'<tr><td class="when {cls}" valign="top" width="72" style="padding:8px {'0 8px 12px' if rtl else '12px 8px 0'};{font(14, 22)};color:{colour};'
                    f'white-space:nowrap">{words(when)}</td><td valign="top" width="22" style="padding:14px 0 0">'
                    # Outlook on Windows ignores the size of a div and would draw a bar, so it gets a letter
                    f'<!--[if mso]><span style="font-size:14px;line-height:14px;color:{dot}">&#9679;</span><![endif]-->'
                    f'<!--[if !mso]><!--><div class="{"dot-key" if strong else "dot"}" style="width:9px;height:9px;border-radius:9px;'
                    f'background:{dot};font-size:0;line-height:0">&nbsp;</div><!--<![endif]--></td><td class="{"key" if strong else "ink"}" '
                    f'style="padding:8px 0;{font(15, 22, 600 if strong else 400)};color:{key if strong else INK}">{words(what)}</td></tr>'
                )
                lines.append(f"{plain(when)}  {plain(what)}")
            txt.append(listed(lines, before, after))
            out.append(f'<table {T} width="100%" style="margin:6px 0 24px">{before}{rows}{after}</table>')
        elif kind == "rows":
            cell = f"padding:9px 0;{font(15, 22)};color:{INK}"
            rows = "".join(f'<tr><td class="ink" style="{cell}">{words(a)}</td><td class="ink" align="{end}" style="{cell}">'
                           f"{words(b)}</td></tr>" for a, b in value)
            rows = before + rows + after
            lines = [f"{plain(a)}: {plain(b)}" for a, b in value]
            total = ""
            if block.get("total"):
                a, b = block["total"]
                rows += (f'<tr><td class="muted line" style="border-top:1px solid {LINE};padding:14px 0 0;{font(14, 26)};'
                         f'color:{MUTED}">{words(a)}</td><td class="ink line" align="{end}" style="border-top:1px solid {LINE};'
                         f'padding:14px 0 0;{font(20, 26, 600)};color:{INK}">{words(b)}</td></tr>')
                total = f"{plain(a)}: {plain(b)}"
            txt.append(listed(lines, before, after, total))
            out.append(f'<table {T} width="100%" style="margin:6px 0 24px">{rows}</table>')

        if kind not in ("rows", "timeline"):
            out.append(after)
            txt.append(after)

    sign = mail.get("sign", brand["name"])
    out.append(f'<p class="ink" style="margin:28px 0 0;{font(15, 22)};color:{INK}">{words(sign)}<br>'
               f'<span class="muted" style="font-size:13px;color:{MUTED}">{words(where)}</span></p>')
    txt.append(f"{plain(sign)}\n{where}")
    if mail.get("choose"):
        need(mail["choose"], "label", "link")
        link = address(mail["choose"]["link"], name)
        out.append(f'<p style="margin:16px 0 0;{font(13, 20)}"><a class="muted" href="{link}" style="color:{MUTED}">'
                   f'{words(mail["choose"]["label"])}</a></p>')
        txt.append(f"{mail['choose']['label']}: {mail['choose']['link']}")
    logo = f'<span class="ink" style="{font(17, 34, 600)};color:{INK}">{words(brand["name"])}</span>'
    if brand.get("logo"):
        src = address(brand["logo"], "logo")
        dark = brand.get("logo_dark")
        size = f'height="{int(brand.get("logo_height", 34))}" width="{int(brand.get("logo_width", 34))}"'
        # where pictures are off, the name stands in its place: small, so that two lines fit
        face = f'alt="{html.escape(brand["name"])}" style="border:0;{font(14, 17, 600)};color:'
        logo = f'<img class="ink{" logo" if dark else ""}" src="{src}" {size} {face}{INK};display:block">'
        if dark:
            logo += (f'<!--[if !mso]><!--><img class="logo-dark" src="{address(dark, "logo_dark")}" {size} {face}{D_INK};display:none">'
                     "<!--<![endif]-->")

    # the last short word never stands alone on a line
    title = re.sub(r"(?<=\S) (\S{1,10})$", r"&nbsp;\1", words(mail["title"])) if mail["title"].count(" ") > 2 and not TAG.search(mail["title"]) else words(mail["title"])
    colours = {".page": f"background-color:{D_PAGE}", ".sheet": f"background-color:{D_PAPER}", ".ink": f"color:{D_INK}",
               ".muted": f"color:{D_MUTED}", ".key": f"color:{d_key}", ".dot": "background:#6B5E66",
               ".dot-key": f"background:{d_key}", ".line": f"border-color:{D_LINE}", ".btn": f"background-color:{d_btn}",
               ".btn-a": f"color:{ink_on(d_btn)}", ".logo": "display:none", ".logo-dark": "display:block"}
    dark_css = "".join(f"{k}{{{v}!important}}" for k, v in colours.items())
    page = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<title>{escape(plain(mail["subject"]))}</title>
<style>
:root{{color-scheme:light dark}}body{{margin:0;padding:0}}
@media(max-width:600px){{.outer{{padding:0!important}}.sheet{{border-radius:0!important}}.land{{border-radius:0!important}}.in{{padding:36px 24px 24px!important}}.h{{font-size:27px!important}}.code{{font-size:36px!important}}.when{{width:60px!important}}}}
@media(prefers-color-scheme:dark){{{dark_css}}}
</style>
<!--[if mso]><style>td,p,a,li,div,h1{{font-family:'Segoe UI',Arial,sans-serif !important}}</style><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml><![endif]-->
</head>
<body class="page" style="margin:0;padding:0;background-color:{PAGE}">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all">{escape(mail["preheader"])}{"&#8199;&#847; " * 40}</div>
<table {T} class="page" width="100%" bgcolor="{PAGE}" style="background-color:{PAGE}"><tr><td class="outer" align="center" style="padding:32px 20px">
<!--[if mso]><table {T} width="640"><tr><td><![endif]-->
<table {T} class="sheet" width="100%" bgcolor="{PAPER}" background="{html.escape(top)}" style="max-width:640px;background-color:{PAPER};background-image:url('{html.escape(top)}');background-position:top center;background-size:100% 200px;background-repeat:no-repeat;border-radius:18px;border-collapse:separate;overflow:hidden" dir="{'rtl' if rtl else 'ltr'}">
<tr><td class="in" align="{side}" style="padding:52px 64px 28px;text-align:{side}">{logo}
<h1 class="h ink" style="margin:30px 0 18px;font-family:{SANS};font-weight:600;font-size:31px;line-height:{1.45 if rtl else 1.2};letter-spacing:{'0' if rtl else '-.02em'};color:{INK}">{title}</h1>
{"".join(out)}
</td></tr>
<tr><td style="font-size:0;line-height:0"><img class="land" src="{html.escape(land)}" width="640" alt="" style="display:block;width:100%;height:auto;border:0;border-radius:0 0 18px 18px"></td></tr>
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
"""
    head = f"{plain(mail['title'])}\n{'=' * min(len(mail['title']), 60)}\n\n"
    return page, head + "\n\n".join(x for x in txt if x) + "\n", plain(mail["subject"])


def for_go(page):
    """text/template of Go escapes nothing by itself, so every value in the HTML goes through its `html`. The other
    package, html/template, escapes alone but takes out all comments, and with them the button of Outlook."""
    def one(m):
        start, inside, end = m.groups()
        # words that print nothing, comments, and values that are only given a name
        if re.match(r"(if|else|end|range|with|define|template|block|break|continue)\b|/\*|\$\w*(\s*,\s*\$\w+)?\s*:?=", inside):
            return m.group(0)
        return m.group(0) if re.search(r"^html\s|\|\s*html$", inside) else f"{{{{{start or ' '}{inside} | html{end or ' '}}}}}"
    return re.sub(r"\{\{(-\s|)\s*(.*?)\s*(\s-|)\}\}", one, page)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mails", nargs="+", type=pathlib.Path)
    p.add_argument("--brand", required=True, type=pathlib.Path)
    p.add_argument("--out", default="out", type=pathlib.Path)
    p.add_argument("--values", type=pathlib.Path, help="JSON with sample values: only for looking, not for the app")
    p.add_argument("--go", action="store_true", help="the server is in Go: escape every value in the HTML")
    a = p.parse_args()
    values = json.loads(a.values.read_text(encoding="utf-8")) if a.values else None
    brand = json.loads(a.brand.read_text(encoding="utf-8"))
    a.out.mkdir(parents=True, exist_ok=True)
    for path in a.mails:
        page, text, subject = build(json.loads(path.read_text(encoding="utf-8")), brand, path.stem)
        if values is not None:
            page, text, subject = fill(page, values, True), fill(text, values, False), fill(subject, values, False)
        elif a.go:
            page = for_go(page)
        (a.out / f"{path.stem}.subject.txt").write_text(subject + "\n", encoding="utf-8")
        (a.out / f"{path.stem}.html").write_text(page, encoding="utf-8")
        (a.out / f"{path.stem}.txt").write_text(text, encoding="utf-8")
        print(f"{len(page.encode()) / 1024:4.0f} KB  {a.out / path.stem}.html")


if __name__ == "__main__":
    main()
