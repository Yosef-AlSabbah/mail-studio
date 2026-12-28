<p align="center">
  <img src="docs/assets/logo.svg" width="120" height="120" alt="An envelope whose flap is a valley, with the sun rising in it">
</p>

<h1 align="center">mail-studio</h1>

<p align="center"><b>E-mails from your app that people like to open.</b><br>
One Claude skill that writes, designs and builds them: sign-in codes, invitations, receipts, alerts, good news.<br>
In the colours of your brand, in light and dark, from the left and from the right.</p>

<p align="center">
  <a href="LICENSE"><img src="docs/assets/licence.svg" alt="Licence: MIT"></a>
  <img src="docs/assets/dark.svg" alt="Dark mode: built in">
  <img src="docs/assets/languages.svg" alt="Languages: left and right">
</p>

<p align="center"><b><a href="#quick-start">Install</a></b> · <a href="https://github.com/Yosef-AlSabbah/mail-studio/releases">Releases</a> · <a href="#what-you-get">What you get</a> · <a href="#what-was-tested">What was tested</a> · <a href="CHANGELOG.md">Changes</a><br>
Made by <a href="https://github.com/Yosef-AlSabbah">Yosef AlSabbah</a></p>

<p align="center">
  <img src="docs/assets/hero.png" alt="Four e-mails of an invented app: an invitation in purple, a backup that stopped in orange, good news in green and dark mode, and the backup message in Arabic on a phone.">
  <br>
  <sub>Lantern is invented. The mails are the examples in this repository, drawn by a browser with the font Gmail uses.</sub>
</p>

<table>
  <tr>
    <td width="25%" valign="top"><b>A letter</b><br>It says what happened, what it means, and the one thing to do. No walls of text, no "Dear user".</td>
    <td width="25%" valign="top"><b>Three moods</b><br>Your colour for everyday things, orange when something failed, green when something worked.</td>
    <td width="25%" valign="top"><b>Your brand</b><br>Give one colour. The hills, the button and its text follow, and stay readable.</td>
    <td width="25%" valign="top"><b>Both directions</b><br>Arabic, Hebrew, Persian and Urdu are laid out from the right, landscape included.</td>
  </tr>
</table>

## Quick start

**Claude Code:**

```
/plugin marketplace add Yosef-AlSabbah/mail-studio
/plugin install mail-studio@mail-studio
```

**Claude on the web or phone:** download `mail-studio.skill` from the [latest release](https://github.com/Yosef-AlSabbah/mail-studio/releases/latest) and upload it where you manage your skills.

Then write in a new chat:

> Use mail-studio. Our booking e-mails look boring. Our colour is #0F6B6B.

Claude first looks at what is there and asks you a few short questions, each with a suggestion: what the mail is for, who gets it, how it should sound. "You choose" is a fine answer. Then you get a short plan and pictures, and it builds after your yes. Your answers are kept in a small file, so the next mail matches.

## What you get

| Step | You get | Chapter |
| --- | --- | --- |
| **Questions** | a short plan in plain words, before anything is built | [asking](skills/mail-studio/references/ask.md) |
| **Words** | subject, title and text that a person would say | [words](skills/mail-studio/references/words.md) |
| **Look** | pictures of your real messages to choose from | [look](skills/mail-studio/references/look.md) |
| **Building** | HTML and plain text, ready for the templates of your app | [building](skills/mail-studio/references/build.md) |
| **From the right** | Arabic, Hebrew, Persian, Urdu | [right to left](skills/mail-studio/references/right-to-left.md) |
| **Testing** | every message in six looks, and a list for real inboxes | [testing](skills/mail-studio/references/test.md) |

<p align="center">
  <img src="docs/assets/more.png" alt="The same design for other brands: teal, yellow in Arabic, red in dark mode, and a sign-in code in purple.">
  <br>
  <sub>The same design with other colours.</sub>
</p>

## A real example: Sudoo.sh

This design was first made for [Sudoo.sh](https://sudoo.sh), a panel that runs Odoo for teams. Its messages in English and Arabic, light and dark:

<p align="center">
  <img src="docs/assets/sudoo.png" alt="Six e-mails of Sudoo.sh: an invitation, an instance that was stopped with its two dates, an update that succeeded, a sign-in code, a sign-in notice in Arabic, and a new role in Arabic in dark mode.">
  <br>
  <sub>Drawn by a browser. The names, addresses and dates are invented.</sub>
</p>

## Without Claude

The scripts work on their own. You need Python with numpy and Pillow, and Node with Playwright for the pictures of finished mails. `uv` fetches the two for Python; without it, `pip install numpy pillow` and write `python3` in place of `uv run ... python`.

```bash
cd skills/mail-studio
uv run --with numpy --with pillow python scripts/pictures.py --brand "#0F6B6B" --out pictures
python3 scripts/build.py --brand assets/example/brand.json --out out assets/example/mails/*.json
python3 scripts/check.py out/*.html
node scripts/shots.mjs out shots pictures
```

| Script | Does |
| --- | --- |
| `pictures.py` | draws the colour of the top and the landscape for your brand, 3 to 18 KB each |
| `build.py` | turns a short JSON file into HTML and plain text |
| `check.py` | finds the usual faults: too large, no plain text, pictures Gmail does not show, dead links |
| `shots.mjs` | takes pictures: light, dark, phone, phone in dark mode, no pictures, and a dark mode forced by the mail program |

## What was tested

- The eight examples, and two of them again in five brand colours, in all six looks in Chromium.
- A mail with a list, dates and awkward names through real Django templates.
- By a helper who had never seen it, for an invented hotel. What it stumbled over is repaired.
- In a real Gmail inbox on a computer, with the messages of Sudoo.sh, which use the same design.
- **Not yet in Apple Mail and Outlook.** The HTML follows the known rules of these programs, but a browser is not Outlook. Send yourself one before you send it to customers, and please [say what you saw](https://github.com/Yosef-AlSabbah/mail-studio/issues).

## Licence

[MIT](LICENSE): use it, change it, sell what you make with it. The pictures it draws for you are yours. [Skills that were read before it was made](skills/mail-studio/references/sources.md), none of them copied.
