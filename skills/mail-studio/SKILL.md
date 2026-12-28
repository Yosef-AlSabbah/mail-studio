---
name: mail-studio
description: Designs, writes and builds the e-mails that an app, shop or website sends, as short letters with colour fading in from the top and a landscape at the bottom. Makes the pictures in the colours of the brand, HTML that holds in Gmail, Apple Mail and Outlook, a plain text version, light and dark mode, and Arabic or Hebrew laid out from the right. Use it whenever somebody wants e-mails or an e-mail template designed, redesigned, rewritten or repaired, such as sign-in codes, invitations, receipts, welcome mails, password resets, alerts, reports, order and booking messages, "our e-mails look boring", "make a nice HTML email", "the mail looks broken in Outlook or in dark mode", also when they only name one message or do not say the word template. Asks about the idea first, then plans, shows pictures and builds. Not for writing a personal e-mail to somebody.
---

# Mail studio

An e-mail from an app is a letter from somebody the reader knows. It says what happened, what it means for them, and the one thing they can do. The design makes that pleasant to open; it never competes with it.

| Step | Read | Ends with |
|---|---|---|
| 1. Asking first | `references/ask.md` | a short plan that the person said yes to, and a list of messages, each with a mood |
| 2. The words | `references/words.md` | texts that the owner likes to read aloud |
| 3. The look | `references/look.md` | a picture of real messages that the owner said yes to |
| 4. Building | `references/build.md` | HTML and plain text, pictures at a web address |
| 5. Arabic, Hebrew, Persian, Urdu | `references/right-to-left.md` | a version written in that language, not a translation |
| 6. Testing | `references/test.md` | what was seen, and in which programs |

`references/sources.md` names the skills and pages behind this one. Paths start in the folder of this skill.

## 1. Asking first
**Do not design or build a new mail before the person has answered and said yes to a plan.** Read `references/ask.md` and follow it: first look at what is there, then a few questions at a time, each with a recommended answer and a short why, then a plan in plain words. "You choose" is an answer. For a small change to a mail that exists, ask only what matters for it, often nothing.

Look into the code first, if there is any: find every place that sends mail, and write down for each message who gets it, why, which values it has, and whether it can be turned off. The answers are kept in `mail-studio.md` in the project, so later mails match without asking again.

Give every message a mood, because the colours follow from it:
- **calm**: everyday things. Codes, invitations, receipts, reminders. The brand's own colour.
- **trouble**: something failed or will stop. Orange and red.
- **done**: something that was running and could have failed has worked: an update, a repair, a delivery. Green. A receipt or a booking confirmation is calm.

A message whose result is only known when it is sent (an update that works or fails) chooses its mood then.

## Try it at once
Work in a folder of the project, so that nothing is written into the skill. `SKILL` is the folder this file lies in.
```bash
SKILL=/path/to/skills/mail-studio
uv run --with numpy --with pillow python "$SKILL/scripts/pictures.py" --brand "#5B4B8A" --out pictures
python3 "$SKILL/scripts/build.py" --brand "$SKILL/assets/example/brand.json" --out out "$SKILL"/assets/example/mails/*.json
python3 "$SKILL/scripts/check.py" out/*.html
node "$SKILL/scripts/shots.mjs" out shots pictures
```
Without `uv`: `pip install numpy pillow`, then `python3` in place of `uv run ... python`. The eight examples hold a code, an alert, good news, an invitation and a receipt. Copy the nearest one and change it.

## Ways of working that proved right
- **Pictures before code.** Taste cannot be guessed. After the yes to the plan, show real messages side by side, one of them in dark mode and one on a phone, and wait for a yes to the look. Building sixty messages on a look nobody approved is the expensive mistake here.
- **Show directions that truly differ**, then join what they liked. This design came out of "the second and the third together".
- **A small top.** A large drawing over the text was the first thing refused: people open a mail for the sentence, not for the picture. The first words must be visible without scrolling.
- **A row of times only where times matter**, for example how a failure came about. In an invitation or a receipt it is decoration.
- **Every fact comes from the app.** No invented times, numbers or promises such as "we will try again" unless the program does.
- **Do not send test mails to real people**, and do not switch the new design on for them, before the owner said so.
- **Tell what was not tested.** A picture from a browser is not a picture from Outlook.
