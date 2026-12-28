# Changes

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
