# The words

Write the words before the design. A good text in a plain mail works; a poor text in a beautiful one does not.

## The order
1. **Subject**: what happened, with the name of the thing. "Last night's backup stopped halfway", not "Important notification". About 45 characters show on a phone, so the news comes first.
2. **Preheader**: the line beside the subject in the inbox. It goes on where the subject stopped and never repeats it. "Nothing is lost. Free 6 GB before 02:00 and it will go through."
3. **Title**: one sentence, as a person would say it. It may be warm where the news allows it: "Come on in, Sam."
4. **What it means for the reader**, before any detail. In trouble, say first what is safe.
5. **The facts**, if they are needed: a code, a few rows, a row of times.
6. **One thing to do**, on one button that says what happens: "Make room", "Join Acme Retail". Not "Click here", not "View details".
7. **Who sent it.**

## Before and after
| Before | After |
|---|---|
| Subject: Verification code<br>Dear user, please use the following one-time password to complete your authentication. | Subject: 482 913 is your sign-in code<br>Come on in, Sam. Type this code on the page you left open. It works once, until 09:51. |
| Backup job #4412 has failed with error ENOSPC. | Last night's backup stopped halfway. The disk filled up. Nothing is lost: the shop kept running, and the backup from the night before is safe. |
| Your payment has been successfully processed. | Paid. Thank you. |

## Rules
- Words of the reader, not of the system. No error numbers, job names or names of tools, unless the reader is a technician and needs them.
- Times with a day, in the reader's time zone if the app knows it. "Until 09:51" is better than "for 10 minutes", because nobody knows when the mail was sent.
- Trouble is said plainly: no "oops", no joke, no blame.
- No hurry that is not real, no exclamation marks, no emoji in the subject.
- Do not write "you can ignore this" about something the reader should check, such as a sign-in they did not make. Say what to do.
- Security messages name what happened, when and from where, as far as the app knows, and where to go if it was not them.
- **A code**: only the code, how long it works, and what to do if they did not ask for it. No button and no link to turn it off, because it is always sent. Never ask for a password or a code by mail.
- **A link for a new password**: until when it works, that it works once, and "Not you? Your password has not changed. Do not pass this link on." If someone keeps asking for one, they should know where to write.
- **Adverts** follow other laws than messages about an account: they need consent and a link to stop them. A newsletter goes only to people who asked for it, and its link to stop it is `choose` in `build.md`. Do not mix an advert into a receipt.
- Read it aloud. What nobody would say to a customer across a table is written again.
