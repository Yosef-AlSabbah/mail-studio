"""python3 -m unittest discover tests"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "skills/mail-studio/scripts"))
import build  # noqa: E402

BRAND = {"name": "Lantern", "address": "12 Olive Street", "colour": "#5B4B8A", "pictures": "https://app.lantern.example/mail"}


def made(blocks, brand=None, **mail):
    return build.build({"subject": "s", "preheader": "p", "title": "t", "blocks": blocks, **mail}, {**BRAND, **(brand or {})}, "test")


class FromTheRight(unittest.TestCase):
    def test_kept_in_order(self):
        for x in ("482 913", "050 123 4567", "0599-123-456", "059-1234567", "+34 950 555 014", "2026-12-30", "100 GB",
                  "09:41 UTC", "$5", "$51.00", "-$5", "-15%", "15%", "-5", "#1042", "250 SAR", "https://a.example/b/?c=1"):
            shown = "\u2066" + x.replace(" ", "\u00a0") + "\u2069"
            self.assertEqual(build.isolate(f"قبل {x}، بعد"), f"قبل {shown}، بعد")
            self.assertEqual(build.isolate(x), shown)

    def test_both_ends_of_a_price_range(self):
        self.assertEqual(build.isolate("$5-$10"), "\u2066$5\u2069-\u2066$10\u2069")

    def test_left_alone(self):
        for x in ("من 10:00-10:30 غدًا", "خلال 24-48 ساعة", "يوم 27 10:00", "5 أشخاص", "في 28/12/2026", "SAR 250.00", "INV-2026-0042"):
            self.assertEqual(build.isolate(x), x)

    def test_address_in_latin_letters(self):
        page, text, _ = made([{"text": "x"}], lang="ar")
        self.assertIn("\u206812 Olive Street\u2069", page)
        self.assertIn("\u206812 Olive Street\u2069", text)


class ForGo(unittest.TestCase):
    def test_every_value_is_escaped(self):
        for before, after in {
            "{{ .Name }}": "{{ .Name | html }}",
            "{{ .Name | upper }}": "{{ .Name | upper | html }}",
            '{{ printf "%s" .Name }}': '{{ printf "%s" .Name | html }}',
            "{{ index .Tags 0 }}": "{{ index .Tags 0 | html }}",
            "{{- .Name -}}": "{{- .Name | html -}}",
            "{{ $x }}": "{{ $x | html }}",
            "{{ .Ending }}": "{{ .Ending | html }}",
        }.items():
            self.assertEqual(build.for_go(before), after)

    def test_what_prints_nothing_stays(self):
        for x in ("{{ if .A }}", "{{ else }}", "{{- end }}", "{{ range $i, $x := .L }}", "{{ $x := .A }}", "{{ $x = .A }}",
                  "{{/* a */}}", "{{ .A | html }}", "{{ html .A }}"):
            self.assertEqual(build.for_go(x), x)


class Readable(unittest.TestCase):
    def test_every_brand_colour_as_text(self):
        for colour in ("#F2B705", "#FFFFFF", "#9BE7C4", "#5B4B8A", "#000000"):
            self.assertGreaterEqual(build.ratio(build.readable(colour), build.PAPER), 4.5)
        self.assertEqual(build.readable("#5B4B8A"), "#5B4B8A")

    def test_both_logos_say_the_name(self):
        page, _, _ = made([{"text": "x"}], {"logo": "https://a.example/l.png", "logo_dark": "https://a.example/d.png"})
        self.assertEqual(page.count('alt="Lantern"'), 2)


class Links(unittest.TestCase):
    def test_which_are_allowed(self):
        for x in ("https://a.example", "mailto:a@a.example", "tel:+34950555014", "{{ link }}"):
            self.assertEqual(build.address(x, "test"), x)
        for x in ("javascript:x", "http://a.example", "data:x", "tel:1;x", "/a"):
            with self.assertRaises(SystemExit):
                build.address(x, "test")


class PlainText(unittest.TestCase):
    def test_rows_stand_together(self):
        _, text, _ = made([{"rows": [["a", "1"], ["b", "2"]], "total": ["c", "3"]}, {"timeline": [["1", "x"], ["2", "y"]]}])
        self.assertIn("\n\na: 1\nb: 2\nc: 3\n\n1  x\n2  y\n\n", text)

    def test_a_loop_leaves_no_empty_lines(self):
        _, text, _ = made([{"rows": [["{{ x }}", "1"]], "before": "{% for x in y %}", "after": "{% endfor %}", "total": ["c", "3"]}])
        self.assertIn("{% for x in y %}{{ x }}: 1\n{% endfor %}c: 3", text)


if __name__ == "__main__":
    unittest.main()
