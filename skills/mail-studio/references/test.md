# Testing

## 1. The usual faults
```bash
python3 scripts/check.py out/*.html
```
Size, missing plain text, pictures and links without https, a text from the right without `dir="rtl"`, more than one button, a code that offers to be turned off. It reads mails written by hand too.

## 2. Pictures of every message
```bash
node scripts/shots.mjs out shots pictures
```
For mails with placeholders, build them once more with sample values, only for looking:
```bash
python3 scripts/build.py --brand brand.json --values sample.json --out preview mails/*.json
```
Make a second sample with a very long name, a name like `<b>Sam</b>` and an empty value. This replaces simple placeholders only; loops and filters are seen by rendering with the engine of the app.

Six looks of each: light, dark, phone, phone in dark mode, without pictures, and `forced`, which imitates programs that recolour a message by themselves. Nothing is loaded from the internet. Look at them, all of them; the script only finds what is too wide. Ask of each picture:
- Is the news clear in three seconds?
- Can every word be read, also over the colour at the top?
- Is it complete without pictures?
- Long names, a long title, an empty value: does it hold?

`forced` is an imitation. It finds the common fault and proves nothing about a certain program.

## 3. Real inboxes
Only this shows what people get. Ask the owner for their yes, and send to their own addresses, never to customers:
- Gmail on the web and on a phone, light and dark
- Apple Mail on an iPhone
- Outlook on Windows, classic and new, when customers are companies
- in every language, at least one message from the right

Check there: the subject and the line beside it, the sender, the button, the dark mode, the answer address, and the spam folder.

A machine for catching test mails, such as Mailpit, is good for the way through the app, but it shows a mail in a browser and says nothing about Outlook.

## 4. In the app
- a name with `<`, `&` and quotes comes out as text, not as HTML;
- every link leads where it should, signed out as well;
- the right language for the right person;
- the message is sent once.

## What to tell the owner
What was seen in a real program, what only as a picture from a browser, and what not at all.
