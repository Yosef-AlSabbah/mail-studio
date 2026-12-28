# Building

For the first pictures, the chapter "A mail as a file" is enough. Read the rest after the yes to the look.

## A mail as a file
`scripts/build.py` turns a small JSON file into HTML and plain text. `assets/example/mails` has eight of them.
```json
{
  "lang": "en",
  "mood": "trouble",
  "subject": "Last night's backup stopped halfway",
  "preheader": "Nothing is lost. Free 6 GB before 02:00.",
  "title": "Last night's backup stopped halfway.",
  "blocks": [
    { "text": "Hi {{ name }}," },
    { "timeline": [["27 Dec", "Last good backup"], ["02:00", "The disk was full", true]] },
    { "button": "Make room", "link": "{{ link }}" }
  ],
  "choose": { "label": "Choose which e-mails you get", "link": "https://app.example.com/mail" }
}
```
| Block | Holds |
|---|---|
| `text` | a paragraph; `**bold**` and line breaks work |
| `quiet` | the same, in grey |
| `code` | a code, always from left to right |
| `timeline` | rows of time and event; `true` marks the one that matters |
| `rows` | name and value; `total` adds a last line under a rule |
| `button` | the label, with its `link` |

Any block may have `before` and `after` with tags of the template engine. In `rows` and `timeline` they stand around the rows, so one row becomes a list of any length:
```json
{ "rows": [["{{ line.name }}", "{{ line.price }}"]], "before": "{% for line in lines %}", "after": "{% endfor %}" }
```
A link is https, `mailto:`, `tel:+34950555014` for a button that calls, or one tag such as `{{ link }}`. In a mail a link needs the whole address, so `{% url %}` alone is not enough: let the app make the full address and hand it over.

A value that may be empty, such as the name of a doctor, gets a block or row of its own with `before` and `after` as a condition, or the mail shows half a sentence. A link that is not known yet is a placeholder too, and gets a sample value with `--values`.

`choose` only on messages that can be turned off. `sign` replaces the brand's name at the end.

The brand is a second file: `name`, `address` (shown at the end), `colour`, `pictures` (the https folder with the drawn files), and if there are any `logo`, `logo_dark`, `logo_width`, `logo_height`. A logo must be PNG: SVG is not shown in Gmail. The button chooses white or dark text by itself, whichever is readable on the colour.

## Into the app
`{{ placeholders }}` stay as they are, so the HTML can be used as a template in Jinja, Django, Twig, Liquid, Handlebars and others.
- Work in a folder of the project, not in the folder of this skill. Keep the JSON files there: they are the source, the HTML is made from them.
- One file per message and language, as in `invite-en.json` and `invite-ar.json`, and the app chooses by the language of the person. Translating line by line with `{% trans %}` gives translated sentences instead of written ones.
- `NAME.subject.txt` holds the subject, for the engine as well.
- **The template engine must escape values.** Someone may call themselves `<b>Sam</b>`. Turn automatic escaping on, and check it with exactly such a name. The plain text and the subject must **not** be escaped, or people read `&#x27;` in them. Django escapes `.txt` files too: put `{% autoescape off %}` and `{% endautoescape %}` around them. Take line breaks out of values used in the subject.
- **Go:** `html/template` takes out all comments, and with them the button that Outlook on Windows needs. Build with `--go`, which writes `{{ .Name | html }}` for every value, also behind functions such as `{{ .Price | money | html }}`, and read the files with `text/template`. Never put a value into the HTML by hand without `| html`. When writing the message with `mime/multipart`, close the writer before taking the bytes, or its end is missing; add `Date` and `Message-ID` if the provider does not.
- **Save first, send afterwards**: write the message into a table in the same transaction and let one loop send it. Then nothing is lost while the provider is away, and nothing goes out for a change that was not saved.
- Links in placeholders come from the app, never from what a user typed.
- When the app already has templates, keep its names of placeholders and messages, and texts that administrators changed. Change the frame first, then the texts, each with its tests.
- Send HTML and text together as `multipart/alternative`, text first.
- The pictures lie at an https address that stays: mails are opened years later. When a picture changes, give it a new name.

## What mail programs do
Mail is not the web. These rules are in `build.py`; keep them when writing by hand:
- **Tables for the frame, styles on the elements.** Outlook on Windows draws with Word: it knows neither `max-width` nor flexbox, and ignores the padding of links. It gets a table of fixed width, a button and dots of its own, in `<!--[if mso]>`. In its styles a space stands before `!important`, or it drops the rule.
- **Pictures behind text may be missing** (classic Outlook, and wherever pictures are off), so the ground has a plain colour and the text never needs the picture. The landscape is a normal picture and shows in Outlook too.
- **Gmail cuts off** messages over about 102 KB, and does not show pictures that are inside the message as `data:`.
- **Dark mode comes in two kinds.** Apple Mail and others follow the colours of the message (`prefers-color-scheme`). Others, such as Gmail on phones, recolour it themselves, and nothing can forbid it. Test both.
- No script, forms, video or web fonts that the text depends on.
- What a program supports today: [caniemail.com](https://www.caniemail.com). Look it up instead of trusting memory.

## Arriving at all
The best design is useless in the spam folder. SPF, DKIM and DMARC for the sending domain, a sender address people can answer or that says where to write, the same sender name every time, and for adverts the two headers for leaving with one click, `List-Unsubscribe` with an https address and `List-Unsubscribe-Post: List-Unsubscribe=One-Click`. The link `choose` in the message does not replace them. Look at the current rules of Google and Yahoo for senders.
