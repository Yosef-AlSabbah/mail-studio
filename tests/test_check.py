"""python3 -m unittest discover tests"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "skills/mail-studio/scripts"))
import check  # noqa: E402

GOOD = ("<html lang='en'><head><title>x</title><meta name=viewport><style>@media (prefers-color-scheme: dark){}</style></head>"
        "<body><img src='https://a.example/b.png' alt=''><a href='https://a.example'>x</a></body></html>")


class Faults(unittest.TestCase):
    def found(self, old, new, fault):
        self.assertIn(old, GOOD)
        faults = check.look(GOOD.replace(old, new), "text", "subject")
        self.assertTrue(any(fault in f for f in faults), faults)

    def test_good(self):
        self.assertEqual(check.look(GOOD, "text", "subject"), [])
        self.assertEqual(check.look(GOOD, "text", None), [])
        self.assertEqual(check.look(GOOD.replace("https://a.example'>", "{{ a|default:'>' }}'>"), "text", "s"), [])

    def test_every_kind_of_quote(self):
        self.found("'https://a.example/b.png'", "'data:image/png;base64,AA'", "data:")
        self.found("'https://a.example/b.png'", "http://a.example/b.png", "without an https")
        self.found("<body>", "<body style=\"background:url(http://a.example/b.png)\">", "without an https")
        self.found(" alt=''", "", "without alt")

    def test_links(self):
        for link in ("", "#", "http://a.example", "javascript:x", "{% url x %}"):
            self.found("href='https://a.example'", f"href='{link}'", "whole https address")

    def test_direction(self):
        self.found("lang='en'", "lang='ar'", 'dir="rtl"')

    def test_files_beside_it(self):
        self.assertEqual(len(check.look(GOOD, None, "")), 2)


if __name__ == "__main__":
    unittest.main()
