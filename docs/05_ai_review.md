# AI workflow and agentic review

## Context given to the agent

The review was done by a separate Claude Code sub-agent (model Claude
Opus 5.5) in **read-only** mode: no file edits, no git, no network. The exact
prompt is saved in `docs/evidence/review-prompt.md`, and the complete answer
is in `ai/exchange-05.md`. Context engineering — the agent received:

* **Code:** the files to review (`src/index.html`, `css/style.css`, `js/content.js`, `js/main.js`, `img/favicon.svg`, `.htaccess`).
* **Requirements and rules:** `docs/01_requirements.md` (FR, NFR, AC IDs), `docs/03_design.md` and `AGENTS.md`.
* **Constraints:** static hosting on InfinityFree (Apache, HTTPS); the grader markers (`data-testid`, `data-section`, `html lang`, UTF-8, viewport, alt, 375 px, no `http://`).
* **What to ignore:** the `[TO CONFIRM]` placeholders, which were known and intentional.
* **Review areas:** requirements, security, accessibility (WCAG 2.1 AA), maintainability, and the quality of the Kazakh and Russian text.
* **Output format:** at most 12 findings with severity, location, problem, impact and a concrete fix, with uncertain items marked.

Every important finding was checked by me against the code or by running
`tests/site_check.py`.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Long Kazakh/Russian messages make a `mailto:` URL far too long (Cyrillic is 6 characters per letter when encoded); add a length guard and `maxlength`. | accepted | Verified: `encodeURIComponent('П'.repeat(1000)).length` = 6000, far above the ~2000 that clients accept. | Commit `c695e8d`; `src/js/main.js` (`MAX_MAILTO = 1800`); `src/index.html` maxlength 60/254/1000; new test T-17 PASS |
| R-02 | Do not %-encode the address in `mailto:`; show the address visibly; move it into `content.js`. | corrected | Accepted the encoding fix, because `%40` is not decoded by every client. Kept the address as one constant in `main.js`, because it is not translated text. A visible address link is added only if I choose to publish my email (see `02_content_privacy.md`). | Commit `c695e8d`; `src/js/main.js` |
| R-03 | The privacy text "no cookies" may be false because the InfinityFree anti-bot layer may set a `__test` cookie. | corrected | Not verifiable locally. The statement was changed to say that the site itself sets no cookies and that the free host may set a technical cookie, then checked on the deployed site. | `src/js/content.js` `privacy.p2`; check in `06_deployment.md` |
| R-04 | `.htaccess`: add HSTS, `Options -Indexes` and Permissions-Policy. | accepted | Low cost, improves AC-10 and stops directory listings. | Commit `c695e8d`; `src/.htaccess`; headers checked on the deployed site (`06_deployment.md`) |
| R-05 | Remove `body { overflow-x: hidden }`, which hides real overflow. | accepted | Removed, then re-measured: still 0 px overflow at 375 px in all languages. | Commit `c695e8d`; test T-05 PASS (`docs/evidence/test-results-review-fixes.json`) |
| R-06 | Remove `aria-live` from the three field-error paragraphs to avoid repeated announcements. | accepted | `aria-describedby`, focus on the first invalid field and the `#cf-status` live region are enough. | Commit `c695e8d`; `src/index.html`; T-06 still PASS |
| R-07 | Add `lang="en"` to English course titles; give the language buttons full names (`Қазақша`, `Русский`, `English`). | accepted | WCAG 3.1.2 (language of parts) and clearer button names. | Commit `c695e8d`; `src/index.html` |
| R-08 | Use `alt=""` on the logo, which is redundant next to the name. | rejected | The course grader requires that "every image has alt text". An empty alt might be flagged, so the descriptive alt text was kept. | `src/index.html` `.brand img`; T-09 PASS |
| R-09 | Russian: "авторизации" should be "аутентификации"; fix mixed prepositions and colloquial phrases; make "Активности" consistent. | accepted | Authorisation and authentication are different things, and the original text misstated my work. | Commit `c695e8d`; `src/js/content.js` |
| R-10 | Kazakh: three unclear phrases ("Мен … мен", repeated "арқылы", "Ештеңе болмаса"). | accepted | Clearer, natural Kazakh. I read all Kazakh strings again. | Commit `c695e8d`; `src/js/content.js` |
| R-11 | Add a key-parity check between languages; drop `data-i18n` on strings that never change; fix a misleading CSS comment. | corrected | A parity check already exists as test T-12, so that part was not needed. The comment was fixed. Neutral strings keep `data-i18n` so every visible string stays in one file (NFR-07). | Commit `c695e8d`; T-12 PASS; `src/css/style.css` |
| R-12 | Do not add `?lang=` to every URL; avoid the flash of English on load. | corrected | The URL is now rewritten only when it already has `?lang=`. The short flash of English text is accepted and documented as part of DD-01. | Commit `c695e8d`; `src/js/main.js`; `03_design.md` DD-01 |

Summary: 7 accepted, 4 corrected, 1 rejected.
