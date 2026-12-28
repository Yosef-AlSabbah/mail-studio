# Arabic, Hebrew, Persian, Urdu

Set `lang` to `ar`, `he`, `fa` or `ur`, and `build.py` turns the sheet around: `dir="rtl"`, text and button at the right, amounts at the left, the landscape mirrored so that the sun stays opposite the beginning of the text.

- **Write it, do not translate it.** "Come on in, Sam" becomes «تفضّل بالدخول يا سامي», not a sentence about entering. Somebody who speaks the language every day reads it before it is sent.
- **Codes, times, amounts, phone numbers and names in Latin letters keep their own direction.** Without help, `+34 950 555 014` in an Arabic sentence is shown back to front. `build.py` puts invisible marks (U+2066 or U+2068 before, U+2069 after) around every placeholder, web address, phone number, amount, date such as 2026-12-30, number with a Latin unit such as 100 GB, and code in groups such as 482 913. It leaves a range such as 10:00-10:30 alone, which Arabic readers read from the right. When writing by hand, do the same. Then look at the picture: a full stop or a bracket likes to jump to the wrong end.
- **More room**: 28 between lines, 1.45 for the headline. The letters go higher and deeper, and at Latin spacing the marks touch.
- **No letter spacing and no italics.** Arabic letters are joined; spacing tears words apart.
- **The font**: the message names fonts that phones and computers have. A web font may help in Apple Mail and is ignored in Gmail, so the text must look right without it.
- Choose one kind of digits (482 or ٤٨٢) and keep it, the same as in the app.
- Avoid forms that only fit a man or a woman where the app does not know: «تفضّل» is common, "يمكن الدخول الآن" is neutral.
- The subject has no direction of its own. When it starts with a Latin name or a number, look at it in a real inbox.
