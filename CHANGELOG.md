# Changes

## 1.3.0 (28 December 2026)
- **Questions first.** Before a new mail, the skill asks what it is for, who gets it and how it should look and sound: a few questions at a time, each with a suggestion. Then a short plan to say yes to. The answers stay in `mail-studio.md` in the project. A small change to a mail that exists needs no interview.
- **Arabic, Hebrew, Persian, Urdu**: codes such as 482 913, phone numbers without +, dates such as 2026-12-30, 100 GB, -15% and an address in Latin letters were shown back to front when they were written into the text. Placeholders were right before.
- **Servers in Go**: `--go` escaped `{{ .Name }}`, but not `{{ .Name | upper }}`, `{{ printf "%s" .Name }}` or `{{ index .Names 0 }}`. If your mails use such values, build them again.
- **Outlook on Windows**: the rule for its font has the space that Outlook asks for, the dots of a timeline are drawn as letters, and enlarged screens keep the size. Made after the known rules, not yet seen in Outlook.
- A button may call a telephone number, with a `tel:` link.
- Pale brand colours are darkened where they are text. A long time no longer touches its dot. The name shows where the logo is not loaded, in dark mode too.
- Plain text: rows stand together, without empty lines between them.
- The check also reads mails written by hand, and finds http pictures, dead links and a missing direction.
- Tests for all of this: `python3 -m unittest discover tests`.

## 1.2.0 (28 December 2026)
- **Bold titles in a modern font** in place of the thin serif, which looked old where Georgia is missing. Text and title share one font: Google's in Gmail, the device's own elsewhere.
- Outlook on Windows is told its font, because it can fall back to Times when it does not know the first one.
- The design was seen in a real Gmail inbox, in the messages of Sudoo.sh: the colour of the top, the landscape and the timeline arrive as drawn.

## 1.1.0 (28 December 2026)
- **Servers in Go**: `build.py --go` escapes every value and keeps the button of Outlook, which `html/template` would take out. Tried with a real message: a name with HTML in it, a line break in the subject, a list of several rows.
- Sending: save first, send afterwards.

## 1.0.0 (28 December 2026)
- First version: the letter design in three moods, pictures in the colours of a brand, eight example mails in English and Arabic, the check, and pictures of every message in six looks.
- Tried for an invented hotel with Django before the release. Repaired: phone numbers and amounts inside Arabic sentences, template tags with quotes, lists of any length, a file for the subject, sample values for looking.
