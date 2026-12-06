---
id: 6
date: 2026-12-06
tool: Claude Code (CLI, main session)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: refactoring
---
## Prompt summary

Apply the accepted review findings as small, verifiable changes without
breaking the grader markers. No new human prompt: the agent acted on the
review in exchange 05 under the rules in `AGENTS.md`.

## Exact prompt

Standing instruction from exchange 01 plus the review report (exchange 05).
The agent's own working instruction, as stated in the session:

```
Review агенті 12 мәселе тапты. Әрқайсысын кодтан тексеріп, қабылдау /
түзетіп қабылдау / негізделген бас тарту шешімін жасаймын.
```

## Complete response

Changes the agent made, with the reason for each:

1. `main.js`:
   * Added `MAX_MAILTO = 1800`. If the built `mailto:` link is longer, the form shows `contact.status.toolong` in the current language and does not navigate.
   * The email address is no longer `%`-encoded.
   * The URL is rewritten with `?lang=` only when it already contains it.
2. `content.js`:
   * New key `contact.status.toolong` in kk, ru and en.
   * Russian fixes: аутентификация instead of авторизация, clearer phrasing, "Деятельность" used consistently.
   * Three Kazakh phrasing fixes.
   * Privacy p2 now says the site sets no cookies itself and the free host may set a technical anti-bot cookie.
3. `index.html`:
   * `maxlength` 60, 254 and 1000.
   * `aria-label` "Қазақша", "Русский" and "English" on the language buttons.
   * `lang="en"` on the two English course titles.
   * `aria-live` removed from the three field-error paragraphs.
4. `.htaccess`: `Options -Indexes`, `Strict-Transport-Security`, `Permissions-Policy`.
5. `style.css`: removed `body { overflow-x: hidden }`; fixed the "Small screens" comment.
6. `tests/site_check.py`: new test T-17 for the long Cyrillic message.

Verification run after the changes:

```
T-03 FAIL [content] kk: placeholder text present; ru: placeholder text present; en: placeholder text present
T-04 FAIL [links] https://github.com/Nurbaa11/tsis01-24B032100 -> 404
T-05 PASS [responsive] overflow=0px, buttons visible=True
T-17 PASS [error handling] status='Сообщение слишком длинное для почтовой ссылки. Сократите его или напишите мне через GitHub.'; data-mailto set=False
15/17 checks passed (review-fixes: http://127.0.0.1:8765/)
```

`node --check src/js/main.js` reported no syntax errors.

## Output used

All changes above (commit `c695e8d` and the privacy-text commit).

## Problems found

While adding the new status key, a helper script crashed on printing Kazakh
text to the cp1251 console, after it had already saved the first text
fixes. The agent re-ran it with UTF-8 output and verified that the key
appears exactly three times.

## Changes made

As listed. The remaining failures, T-03 (my facts) and T-04 (the
repository not yet created), do not depend on code.

## Verification sources

`docs/evidence/test-results-review-fixes.json`; `git show c695e8d`.
