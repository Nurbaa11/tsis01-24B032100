---
id: 2
date: 2026-12-06
tool: Claude Code (CLI), separate coding sub-agent launched from the main session
model: Claude Opus 5.5 (claude-opus-5-5)
stage: implementation
---
## Prompt summary

Generate the first version of the website from the requirements
(`docs/01_requirements.md`), the design (`docs/03_design.md`) and the
wireframes. Write it into `docs/evidence/first-output/` only. Mark every
unconfirmed fact as `[TO CONFIRM]` instead of inventing it.

## Exact prompt

The exact prompt is saved unchanged in `docs/evidence/initial-prompt.md`
(commit `2af5514`, made before the agent started). It is copied here:

```
You are a careful front-end developer. Build the FIRST VERSION of a static, three-language personal website. Work only inside the folder C:\Users\nurrr\tsis01-24B032100\docs\evidence\first-output\ (create it). Do not touch any other folder. Do not install packages, do not use the network, do not run git.

Read these files first for context (read-only): C:\Users\nurrr\tsis01-24B032100\docs\01_requirements.md and C:\Users\nurrr\tsis01-24B032100\docs\03_design.md and C:\Users\nurrr\tsis01-24B032100\docs\diagrams\wireframes.md.

Owner: Nurbek Khojabergen, student at KBTU (Kazakh-British Technical University), Almaty. Facts that are confirmed so far: KBTU student; courses taken include Programming Principles 2 (Python: labs with files, regex, JSON, PostgreSQL phonebook with psycopg2, pygame snake game) and Software Engineering (requirements, UML, testing, AI-assisted development); team project "EventHub" (event management web app: Django REST backend, Angular frontend, Docker Compose; I wrote an authentication and languages test report); console phonebook project with PostgreSQL; event registration checker in Python and Excel. Public GitHub profile: https://github.com/Nurbaa11 . Facts NOT yet confirmed (major, previous high school, hobbies, achievements, extracurricular activities, future plans, full subject list): put a clearly visible placeholder text "[TO CONFIRM: ...]" for each, in all three languages, never invent them.

Files to create, exactly:
- index.html
- css/style.css
- js/content.js
- js/main.js
- img/favicon.svg
- .htaccess

Hard requirements (an automated browser script checks them):
1. <meta charset="utf-8">, <meta name="viewport" content="width=device-width, initial-scale=1">, a meaningful <title>, a meta description.
2. Three language buttons visible on the page at all widths: <button data-testid="lang-kk">KK</button>, data-testid="lang-ru", data-testid="lang-en". Do not hide them in a menu. Clicking one changes ALL visible text, document.title, the meta description, form placeholders and form error messages, AND sets <html lang> to kk, ru or en. Mark the active button with aria-pressed="true".
3. Eight sections, each a <section> with id and data-section: intro, education, subjects, activities, projects, plans, contact, privacy.
4. All text comes from js/content.js: const CONTENT = { kk: {...}, ru: {...}, en: {...} } with identical keys in every language. index.html elements use data-i18n="key"; main.js fills them with textContent (never innerHTML). index.html also contains the English text as default so the page is readable without JavaScript.
5. Language choice order: ?lang= URL parameter, then localStorage "lang", then navigator.language (kk/ru), else en. Save the choice in localStorage inside try/catch. Update the URL with history.replaceState.
6. Contact section: link to the GitHub profile, and a form (name, email, message) with client-side validation: name 2-60 chars, email simple pattern, message 10-1000 chars. Show errors next to fields in the current language with aria-live. On valid submit build a mailto: link to a placeholder address "[TO CONFIRM: public email]" and do not send data anywhere. Keep the button disabled-safe (no double submit issues).
7. Privacy section: the site stores nothing on a server, uses no cookies, analytics or trackers, stores only the language choice in the visitor's browser, and does not publish phone number, address, grades, documents or photos of other people.
8. Responsive: no horizontal scrolling at 375 px; nav links scroll horizontally inside their own bar on small screens; 1 column on mobile, 2-3 columns on desktop.
9. Accessibility: skip link, landmarks (header, nav, main, footer), visible :focus-visible outline, colour contrast at least 4.5:1, every img has alt, prefers-reduced-motion disables animations. Add a subtle fade-in animation for sections otherwise.
10. Security/performance: no external fonts, scripts, CDNs or images; no http:// URLs; external links use target="_blank" rel="noopener noreferrer". .htaccess: force HTTPS redirect, AddDefaultCharset UTF-8, headers X-Content-Type-Options nosniff, Referrer-Policy strict-origin-when-cross-origin, a Content-Security-Policy that allows only 'self' (no inline scripts), X-Frame-Options DENY. Wrap header directives in <IfModule mod_headers.c>.
11. Kazakh text must use correct Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і). Write natural Kazakh and Russian, not word-by-word translation.
12. Footer: copyright 2026 Nurbek Khojabergen, link to the source repository https://github.com/Nurbaa11/tsis01-24B032100 , back-to-top link.

Design: original, calm, professional; dark navy header, light background, one accent colour; system font stack. Keep total size small.

When done, reply with: the list of files you created with their sizes, a short explanation of how language switching works, and any requirement you could not meet.
```

## Complete response

The agent's final report, unchanged:

> I built the first version of the site in C:\Users\nurrr\tsis01-24B032100\docs\evidence\first-output\. All six files are there, and no other folder was touched. Nothing was installed, nothing went over the network, and git was not used.
>
> **Files (about 46.9 KB in total):**
> | File | Bytes |
> |---|---|
> | index.html | 11,674 |
> | css/style.css | 7,524 |
> | js/content.js | 20,541 |
> | js/main.js | 5,933 |
> | img/favicon.svg | 346 |
> | .htaccess | 851 |
>
> **What I checked:**
> - The three languages have the same 81 keys.
> - Every `data-i18n` key used in the HTML exists in content.js.
> - main.js has no syntax errors.
> - There are no `http://` URLs in the HTML, CSS or JS.
> - Each language has the same 7 `[TO CONFIRM: ...]` placeholders, shown on a yellow dashed highlight: major, previous school, full subject list, hobbies, achievements, extracurricular activities, plans.
> - The email address `[TO CONFIRM: public email]` is set once at the top of main.js.
> - Colour contrast is at least 4.98:1 for every text and focus colour pair (body text 14.5:1, accent links 6.2:1, errors 6.5:1).
> - I loaded the page in headless Edge from the local file. `?lang=kk` set `<html lang="kk">`, the Kazakh title and meta description, and `aria-pressed="true"` on KK.
> - In screenshots at 375 px (inside a 375 px iframe) there is no horizontal overflow. The name and KK/RU/EN stay on one row, and the section links scroll inside their own bar. At 1280 px the subject and activity cards show in 3 columns.
>
> **How language switching works:** all text is in `CONTENT` in content.js as flat keys like `'nav.projects'`. index.html has the English text as the default and marks elements with `data-i18n`. Placeholders, aria-labels and the logo alt text use `data-i18n-placeholder`, `data-i18n-aria` and `data-i18n-alt`. When the page loads, main.js picks the language: `?lang=` first, then localStorage `lang`, then `navigator.language` (kk or ru), otherwise en. `applyLang()` then fills every marked element with `textContent` (never `innerHTML`) and sets the attributes; sets `document.title`, the meta description and `<html lang>`; updates `aria-pressed` on the three buttons; redraws any form errors or status message that are showing.
>
> The form keeps the key of each error, not the text, so a message that is already visible changes language when a button is clicked. A button click saves the choice to localStorage inside try/catch and updates `?lang=` with `history.replaceState`.
>
> The form validates name (2–60), email (simple pattern) and message (10–1000). Errors appear in `aria-live` boxes next to each field. On valid input it builds a `mailto:` link and opens it. It also stores the link in a `data-mailto` attribute on the form so a test script can read it. A flag plus a disabled button for 2 seconds stops double submits.
>
> **Where I deviated or couldn't fully meet a requirement:**
> 1. **Name kept in Latin letters** in all three languages, as "Nurbek Khojabergen". The official Kazakh and Russian Cyrillic spelling isn't confirmed, so I didn't invent one.
> 2. **Language is not saved on page load.** Only a click on a language button writes to localStorage. If the brief means a `?lang=` link or the browser language should also be saved, it's a one-word change at the end of main.js (`saveLang(initial, false)` to `true`).
> 3. **No project-specific repository links.** Only the GitHub profile is confirmed public, so the projects section links to https://github.com/Nurbaa11.
> 4. **favicon.svg contains `xmlns="http://www.w3.org/2000/svg"`.** This is a namespace name, not a request, and a standalone SVG needs it. A script that searches every file for `http://` will flag it.
> 5. **Header is two rows on desktop** (name and buttons on top, section links below), not the single row in the wireframe. The Kazakh and Russian link labels don't fit on one row at 1280 px.
> 6. **Fade-in animation (0.4 s):** for a moment the sections are partly transparent, so a screenshot or contrast check run immediately after load may show faded text. It is turned off when the visitor prefers reduced motion.
> 7. **The .htaccess is untested** because there is no Apache server here. The HTTPS redirect checks both `HTTPS off` and `X-Forwarded-Proto`, which is the form InfinityFree uses.
> 8. **Kazakh and Russian text needs a native speaker's check.** I wrote it to read naturally, but nobody has proofread it.

## Output used

All six files, unchanged, as the first version: `docs/evidence/first-output/`
(commit `8bcbae9`), copied to `src/` (commit `d509675`).

## Problems found

* Seven `[TO CONFIRM]` placeholders and a placeholder email remain, so the version is not publishable as is.
* The agent's own deviation 2: the language is saved only on click.
* Its own deviation 5: the desktop header has two rows instead of the single row in the wireframe.
* Its own deviation 6: the fade-in can make automated screenshots look faded.
* Its own deviation 4 is a false alarm for an `http://` search, because `xmlns` is a namespace, not a request.

## Changes made

See later exchanges and commits: placeholders replaced with my confirmed
facts, fixes from testing and the agentic review.

## Verification sources

`tests/site_check.py` results in `docs/evidence/test-results-local.json`,
screenshots in `docs/evidence/`, and my reading of the page in all three
languages.
