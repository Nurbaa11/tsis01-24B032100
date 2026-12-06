---
id: 5
date: 2026-12-06
tool: Claude Code (CLI), separate read-only review sub-agent launched from the main session
model: Claude Opus 5.5 (claude-opus-5-5)
stage: review
---
## Prompt summary

Read-only agentic review of `src/` against the requirements, security,
accessibility, maintainability and the quality of the Kazakh and Russian
text. At most 12 findings.

## Exact prompt

Saved before the run in `docs/evidence/review-prompt.md`:

```
Review the website code in C:\Users\nurrr\tsis01-24B032100\src\ (index.html, css/style.css, js/content.js, js/main.js, img/favicon.svg, .htaccess). This is a READ-ONLY review: do not create, edit or delete any file, do not run git, do not use the network.

Context: requirements in C:\Users\nurrr\tsis01-24B032100\docs\01_requirements.md (FR-01..FR-12, NFR-01..NFR-08, AC-01..AC-10), design in docs\03_design.md, agent rules in AGENTS.md. The site is static, hosted on InfinityFree (Apache, HTTPS), three languages kk/ru/en, graded partly by an automated browser script that needs data-testid="lang-kk|ru|en", html lang updates, data-section markers, UTF-8, viewport, alt text, no horizontal scroll at 375 px, no http:// assets. Known and intentional: [TO CONFIRM] placeholders will be replaced with the owner's facts later; do not report them.

Review against: (1) requirements and acceptance criteria, (2) security (XSS, CSP compatibility, .htaccess correctness on Apache/InfinityFree, external links, mailto handling), (3) accessibility (WCAG 2.1 AA: focus, labels, aria, contrast, reduced motion, language of parts), (4) maintainability (structure, duplication, dead code), (5) Kazakh and Russian language quality of the strings in content.js.

Report at most 12 findings as a numbered list. For each: severity (high/medium/low), file and line or selector, the problem, why it matters, and a concrete suggested change. Mark clearly any finding you are not sure about. Do not include praise or a summary of what is fine.
```

## Complete response

The agent's final report, unchanged:

> Review of C:\Users\nurrr\tsis01-24B032100\src\. 12 findings, most severe first. I left out the [TO CONFIRM] placeholders as asked. Items I am not sure about are marked UNSURE.
>
> 1. **Medium: mailto URL too long for Kazakh/Russian messages.** main.js:141-149. **Problem:** `encodeURIComponent` turns each Cyrillic letter into 6 characters (`%D0%9F`). A 1000-character kk/ru message becomes a mailto URL of about 6000+ characters. **Why it matters:** Windows mailto handling (ShellExecute) and Outlook are known to cut or reject URLs over about 2000 characters. AC-07 would then fail for exactly the languages being graded. **Fix:** Measure `href.length` before navigating. If it is over about 1800, show a translated message instead and ask for a shorter text. Or lower the message limit to about 300 characters, updating the validation, the `contact.err.message` strings and the placeholders. Also add `maxlength` to the inputs (index.html:162, 170, 178; for example 60 / 254 / 1000) so pasted text cannot exceed the limits.
>
> 2. **Medium: the email address is %-encoded and never visible.** main.js:8 and :142. **Problem:** `encodeURIComponent(CONTACT_EMAIL)` turns `@` into `%40` (`mailto:name%40example.com`). Separately, the address is never shown anywhere on the page. **Why it matters:** UNSURE how much the `%40` matters. RFC 6068 allows it, but some desktop clients and webmail handlers do not decode it in the To field. The hidden address matters more: when no mail app is configured, the visitor is left with no way to reach the owner. **Fix:** Put the address in the URL without encoding: `'mailto:' + CONTACT_EMAIL + '?subject=...'`. Move it into content.js (or a single config constant there) so all facts live in one file (NFR-07). Show it as a visible `mailto:` link next to the GitHub button so there is a fallback.
>
> 3. **Medium (UNSURE): privacy statement may be false on InfinityFree.** content.js:90, 183, 276 (`privacy.p2`). **Problem:** The statement says "No cookies". InfinityFree's anti-bot layer usually serves a JS challenge (`/aes.js`) and sets a `__test` cookie before the first page load. **Why it matters:** FR-11 / AC-08 would then be factually wrong. The challenge page can also block the automated grader's first request. **Fix:** Check the deployed site in DevTools (Application → Cookies). If the cookie is there, change p2 in all three languages, for example: "This site sets no cookies itself; the free host may set a technical anti-bot cookie." Run tests/site_check.py against the live URL.
>
> 4. **Low-medium: .htaccess hardening gaps.** .htaccess:15-20. **Problem:** No `Strict-Transport-Security` header (supports AC-10). Every header sits inside `<IfModule mod_headers.c>`, so if that module is missing they all disappear silently. No `Options -Indexes`, so /img/, /css/ and /js/ may list their contents. **Why it matters:** Without HSTS, the first http:// request on each visit can be intercepted before the redirect. A silent drop of the CSP is easy to miss. **Fix:** Add `Header always set Strict-Transport-Security "max-age=31536000"` (UNSURE whether InfinityFree's proxy sends it on plain-http responses, which is harmless either way). Add `Options -Indexes`. After deploying, confirm all headers are present with `curl -I`. Optionally add `Permissions-Policy: interest-cohort=(), camera=(), microphone=(), geolocation=()`.
>
> 5. **Low (UNSURE how the grader measures it): `body { overflow-x: hidden }` hides layout bugs.** style.css:30. **Problem:** This rule hides horizontal overflow instead of preventing it. It also passes up to the viewport, so `document.documentElement.scrollWidth` can still be larger than `clientWidth` even though the user cannot scroll. **Why it matters:** A grader that compares scrollWidth with innerWidth at 375 px may fail the page, or a real overflow (a long kk/ru word, the `.stack` monospace line) stays hidden from local tests. **Fix:** Remove the rule. Run the 375 px check and fix any element that actually overflows. Keep `overflow-wrap: break-word`.
>
> 6. **Low: duplicated screen-reader announcements.** index.html:165, 173, 181, 185; main.js:62-63. **Problem:** The three error `<p aria-live="polite">` regions, `#cf-status` and the focus move to the first invalid field (which reads `aria-describedby`) all fire on one submit. `applyLang()` also calls `renderErrors()` and `renderStatus()`, so switching language re-announces every visible error. **Why it matters:** Screen-reader users hear noisy, repeated output (WCAG 4.1.3 usability). **Fix:** Remove `aria-live` from the three `.error` paragraphs. `aria-describedby`, the focus move and `#cf-status` are enough.
>
> 7. **Low: language of parts and button names (WCAG 3.1.2).** index.html:81 and :85; index.html:25-27. **Problem:** "Programming Principles 2" and "Software Engineering" stay English on the kk/ru pages but take the page language. The language buttons are named only "KK", "RU" and "EN", which screen readers spell out letter by letter. **Why it matters:** Kazakh and Russian voices mispronounce the English titles, and the button names do not say what they do. **Fix:** Add `lang="en"` to those two `<h3>` elements. Give the buttons full names, for example `aria-label="Қазақша"`, `"Русский"`, `"English"`. Use static labels in each language's own name with the existing `lang` attribute, not the i18n mechanism.
>
> 8. **Low: redundant logo alt text.** index.html:20 (`.brand img`, `brand.logoAlt` in content.js). **Problem:** The link already contains the visible name, so its accessible name becomes "NK logo Nurbek Khojabergen". favicon.svg also carries `role="img" aria-label="NK"`, which does nothing when it is loaded through `<img>`. **Why it matters:** Redundant output for screen readers, and an extra translation key to maintain. **Fix:** Use `alt=""`. That still passes an "alt attribute present" check, but confirm the grader does not require non-empty alt. Then remove `data-i18n-alt` and the three `brand.logoAlt` keys. If the grader needs non-empty alt, keep the current text.
>
> 9. **Medium: Russian meaning error and awkward phrasing.** content.js. **Problem:** Line 149: "отчёт о тестировании **авторизации**". The English says authentication, and these are different concepts. Line 118: "делаю практические проекты на Python, с базами данных и веб-технологиями" mixes "на" and "с" in one list. Line 152: "а работа с ними идёт из Python" is colloquial. Lines 110/139: the nav label "Активности" (an anglicism) does not match the section title "Увлечения и достижения". **Why it matters:** The authentication/authorisation slip misstates the owner's work (RK-02/RK-03). The rest reads as machine translation to Russian-speaking graders. **Fix:** Line 149: "…отчёт о тестировании аутентификации и поддержки языков." Line 118: "…делаю практические проекты с использованием Python, баз данных и веб-технологий." Line 152: "…а управление ими реализовано на Python." Lines 110/139: nav "Деятельность", title "Деятельность и достижения" (or both "Увлечения и достижения").
>
> 10. **Low: Kazakh phrasing.** content.js. **Problem:** Line 56: "Мен аутентификация **мен** тілдерді қолдау…" puts the conjunction "мен" right after the pronoun "Мен", which reads confusingly. Line 70: "…GitHub арқылы немесе төмендегі форма арқылы хабарласқан ыңғайлы" repeats "арқылы", and "-қан ыңғайлы" is colloquial. Line 84: "Ештеңе болмаса" can be read as "if nothing is wrong". **Why it matters:** Kazakh is graded content (RK-03), and these lines read as unnatural or ambiguous. **Fix:** Line 56: "Мен аутентификация және тілдерді қолдау бөлігі бойынша тестілеу есебін жаздым." Line 70: "Маған GitHub немесе төмендегі форма арқылы хабарласу ең оңай." Line 84: "Егер қосымша ашылмаса, құрылғыңызда пошта бапталғанын тексеріңіз." I suggest a native-speaker check of the whole kk object as well.
>
> 11. **Low: duplicated text and no key-parity check (maintainability).** **Problem:** Every English string exists twice, in index.html and in `CONTENT.en`, and nothing checks that the two match or that kk/ru/en have the same keys (AGENTS.md requires that). Several keys are the same in every language (`brand.name`, `intro.title`, `footer.copy`, `contact.github`, `*.stack`, `contact.email.placeholder`, `subjects.*.name`). style.css:266 has the comment "Larger screens" above a `max-width: 420px` (small-screen) block. **Why it matters:** The copies drift silently, because `t()` falls back to English without any warning. The comment misleads the next editor. **Fix:** Add a key-parity check to tests/site_check.py, or a console warning in main.js when the key sets differ. Drop `data-i18n` (and the content keys) for strings that never change across languages. Fix the CSS comment to "Small screens".
>
> 12. **Low: `?lang=` always written into the URL, plus a flash of English.** main.js:177 and index.html:11-12. **Problem:** `saveLang(initial, false)` adds `?lang=xx` to the address bar on every load. Any bookmark or shared link then pins that language over the visitor's saved choice. Separately, with `defer` scripts a kk/ru visitor first sees the English HTML and title, then the switch. **Why it matters:** This is unexpected FR-03 behaviour. The flash of English looks unpolished and can briefly expose the English title to grader screenshots. **Fix:** Only rewrite the URL when the language came from a click or the URL already had `?lang=`. To reduce the flash, add `html:not([data-ready]) main { visibility: hidden }` in CSS and set `data-ready` at the end of `applyLang()` (keep a no-JS fallback via `<noscript><style>`, which is CSP-safe as an external file). Or accept the flash and record it under DD-01.

## Output used

Findings 1, 2 (partly), 3 (reworded), 4, 5, 6, 7, 9, 10, 11 (comment only)
and 12 (URL part). Decisions with reasons are in `docs/05_ai_review.md`.

## Problems found

* Finding 8 conflicts with the course rule "every image has alt text", so it was rejected.
* Finding 11's parity check already existed as test T-12.
* Finding 3 could only be checked on the hosted site.

## Changes made

Commit `c695e8d` and the follow-up commit for the privacy text.

## Verification sources

* Node: `encodeURIComponent('П'.repeat(1000)).length` = 6000.
* `tests/site_check.py`: T-05, T-06, T-09 and T-12 still PASS; new T-17 PASS.
* `docs/evidence/test-results-review-fixes.json`.
