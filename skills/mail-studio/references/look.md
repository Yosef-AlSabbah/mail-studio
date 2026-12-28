# The look

One sheet of paper, 640 wide, on a quiet ground. Colour comes in from the top and is gone where the text begins. At the bottom lies a landscape with a sun. Between them: a small logo, a bold headline, and a letter.

| Part | Value | Why |
|---|---|---|
| Sheet | 640 wide, corners 18, inner space 52 above and 64 beside | a line stays short enough to read; on a phone it fills the screen, with 24 beside |
| Headline | the same font as the text, 31, bold (600); 27 on a phone | clear at a glance. A thin serif was tried first: where Georgia is missing, as on Linux and Android, it looked like an old newspaper |
| Text | 16 with 26 between lines. `'Google Sans'` first, then the font of the device | Gmail in the browser has its own font and may use it; everyone else gets the modern font of their device. Nothing to load, never too small |
| Code | 40, bold, one line | read from the phone while typing on the computer |
| Button | brand colour, corners 8, at the side where the text begins | in the middle it looks like an advert |
| Logo | 34 high | the reader already sees the sender in the inbox |

## The pictures
```bash
uv run --with numpy --with pillow python scripts/pictures.py --brand "#5B4B8A" --out pictures
```
It draws nine files of 3 to 18 KB: the colour of the top and the landscape for each mood, and the landscape mirrored for languages from the right. `calm` takes its hills from the brand's colour; `trouble` and `done` stay orange and green for every brand, because their meaning should not depend on it.

They are **see-through on purpose**. Some mail programs darken a message by themselves: the text turns light, but a pale picture behind it stays pale, and the headline is gone. A strong colour laid on thinly is pastel on white and a dim glow on black, so one file serves both.

Colour is never the only sign of a mood: the title says it too.

## Another look
The landscape is one answer, not the only one. For a brand it does not suit, keep the sheet, the letter and the order, copy `scripts/pictures.py` into the project and change `land()` there: a line of roofs for a hotel, waves, a shelf. Keep what makes it work:
- quiet where text is, picture where there is none;
- the message complete without any picture;
- no words inside pictures;
- nothing taken from other people's mails or from picture sites without a licence.

## Showing it to the owner
Build the messages with `build.py` and sample values, and take their pictures: that is quick, and nothing in the app changes yet. Put them on one picture, with their real texts, six at most: everyday, trouble, good news, one in dark mode, one on a phone, one in each language. For a single mail: light, dark and phone. Ask one question: is this the direction? Then show the next version instead of describing it.
