# Testing, security and quality

## Automated checks

`tests/site_check.py` drives the real Chrome and Edge browsers through
Playwright 1.49.1 and runs 17 checks. Every check records what it actually
saw. Results are saved as JSON in `docs/evidence/test-results-<run>.json`,
and `docs/tests.csv` is generated from them by `tests/make_tests_csv.py`,
so no result is typed by hand.

| Run | Target | Result | File |
|-----|--------|--------|------|
| First AI version | local server | 12/16 (T-03, T-04, T-07, T-12 failed) | `test-results-v1local.json` |
| After fixing the checker | local | 14/16 | `test-results-v1local-recheck.json` |
| After agentic review fixes | local | 15/17 | `test-results-review-fixes.json` |
| After my facts were added | local | 16/17 (repository not yet created) | `test-results-facts.json` |
| Release candidate | local | **17/17** | `test-results-local.json` |
| Deployed site | public HTTPS URL | see `06_deployment.md` | `test-results-deployed.json` |

Areas covered: navigation and markers (T-11), three-language switching and
memory (T-01, T-02, T-12, T-16), content (T-03, T-08), links (T-04),
responsive layouts at 375 px and 1280 px (T-05, T-15), forms (T-06, T-07,
T-17), accessibility (T-09), security (T-10), error handling (T-13, T-17),
performance (T-14) and browser compatibility, Chrome and Edge (T-16).

Other checks:

* `node --check src/js/main.js` and `src/js/content.js`: no syntax errors.
* `git grep -iE "password|token|api[_-]?key|secret"` over the repository
  found only rule text in `AGENTS.md` and the README, with no real values.

### Traceability: acceptance criteria → tests

| AC | Story / requirement | Test(s) | Result |
|----|---------------------|---------|--------|
| AC-01 | US-01 / FR-01, FR-02 | T-01, T-12, T-15, T-16 | PASS |
| AC-02 | US-01 / FR-03 | T-02 | PASS |
| AC-03 | US-02 / FR-05 | T-03 | PASS |
| AC-04 | US-03 / FR-08 | T-04 | PASS |
| AC-05 | US-04 / NFR-01 | T-05 | PASS |
| AC-06 | US-05 / FR-10 | T-06, T-17 | PASS |
| AC-07 | US-05 / FR-10 | T-07 | PASS |
| AC-08 | US-06 / FR-11 | T-08 | PASS |
| AC-09 | US-07 / NFR-03 | T-09 | PASS |
| AC-10 | US-08 / NFR-05 | T-10 (deployed run checks the http→https redirect) | see deployed run |

Each AC appears in `docs/tests.csv` at least once. The results above are
for the local release candidate. The deployed results are in
`06_deployment.md` and in the deployed rows of `tests.csv`.

## Manual user testing

* **Another person:** see "Manual test with another person" at the end of this file (`M-01` in `tests.csv`).
* **Me:** on the deployed site I checked all three languages on my laptop. That check found D-09.

## Defects and corrections

| ID | Found by | Defect | Correction | Evidence |
|----|----------|--------|------------|----------|
| D-01 | T-03 | First AI version contained 7 `[TO CONFIRM]` placeholders and a placeholder email | Replaced with facts I confirmed | commit `c17dbbd`; T-03 PASS |
| D-02 | T-04 | Footer link to the source repository returned 404 | Created the public repository `tsis01-24B032100` | T-04 PASS |
| D-03 | Agentic review R-01 | Long Kazakh/Russian messages produced a 6000-character `mailto:` URL that mail clients cut | Length guard (1800) with translated message; `maxlength` on inputs | commit `c695e8d`; T-17 PASS |
| D-04 | Review R-09 | Russian text said "авторизация" (authorisation) instead of "аутентификация" (authentication) | Corrected, along with other phrasing | commit `c695e8d` |
| D-05 | Review R-03 | Privacy text "no cookies" may be false on the free host | Reworded: the site sets none; the host may set a technical cookie | commit `f9699c9` |
| D-06 | Review R-05 | `overflow-x: hidden` could hide real overflow | Removed; re-measured 0 px overflow | T-05 PASS |
| D-07 | Review R-12 | `?lang=` was written into every URL | Only kept when already present | commit `c695e8d` |
| D-09 | My own check on the deployed site (screenshots, 20:40) | After re-uploading, new subject and project cards were empty. The server had the new `content.js` (verified in a fresh browser), but my browser used a cached old copy, and missing keys were rendered as empty text. | Cache-busting `?v=1.1` on CSS/JS links; `main.js` keeps the HTML default text when a key is missing | `src/index.html`, `src/js/main.js`; deployed re-test |
| D-08 | Checker | Test script crashed on Kazakh output (cp1251 console) and read `CONTENT` and the `mailto:` link wrongly | Checker fixed; site unchanged | `ai/exchange-04.md` |

## HTTPS, input validation, secrets, authentication, failure handling, backup

| Area | How it is handled | Verified by |
|------|-------------------|-------------|
| HTTPS | `.htaccess` redirects HTTP to HTTPS (301) and sends HSTS. The CSP includes `upgrade-insecure-requests`. There are no `http://` asset URLs. | T-10 on the deployed site; header check in `06_deployment.md` |
| Input validation | Contact form: name 2–60, email pattern, message 10–1000, `maxlength`, `mailto:` length guard. Messages in kk, ru and en. Input is never inserted as HTML. | T-06, T-07, T-17; code review |
| XSS / injection | All text is set with `textContent`. There is no `innerHTML` or `eval`. The CSP allows only `'self'`, with no inline scripts. | review exchange 05; `git grep innerHTML src` finds it only in a code comment (`main.js:2`) |
| Secrets | None needed. Hosting and GitHub passwords are never in files, commits or chat. | `git grep` check above |
| Authentication | Not used (`has_auth: false`). No restricted content exists. | `01_requirements.md` exclusions |
| Graceful failure | Unknown `?lang=` falls back to English. Blocked `localStorage` still allows switching. Without JavaScript the English text is shown. The form explains when the mail app does not open. | T-13 |
| Security headers | `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`, CSP, HSTS, `Permissions-Policy`, `Options -Indexes` | `curl -I` on the deployed site (`06_deployment.md`) |
| Backup of source | Full source and history on GitHub (public repository), plus a local clone. The upload ZIP can be rebuilt from `src/` at any time. | repository |

## Manual test with another person

| Item | Record |
|------|--------|
| Tester | A classmate, A. D. The full name is withheld in this public repository; he agreed to test. |
| When | 6 December 2026, after deployment (between 20:40 and 20:50) |
| Where | The public site https://nurbekturaly.freedev.app on his own device |
| What he did | Opened the site and used it, including switching languages |
| Result reported | "Everything works." No defects were reported. |
| Limitations | Only his overall verdict was recorded. I did not record a step-by-step protocol, timing or screenshots from his device, so this test is weaker evidence than the automated runs. |

The defect found during manual checking was found by me, not the tester:
D-09 (empty cards from a stale cached `content.js`), seen in my own browser
on the deployed site and fixed before his test.
