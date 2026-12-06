# Agent instructions

Read this before changing anything. It applies to every AI coding agent
(Claude Code, Bolt.new, Cursor and others) and to humans.

## Scope

* Personal website of Nurbek Khojabergen (KBTU) for Software Engineering
  TSIS #01.
* Static site in `src/`, uploaded unchanged to InfinityFree `htdocs/`.
* Three languages, `kk`, `ru` and `en`, with identical content.
* No login, no database, no server-side code, no analytics.
* Documentation in `docs/`, AI evidence in `ai/`, release files in `submission/`.

## Commands

```bash
# local preview (from repository root)
python -m http.server 8765 --directory src        # open http://127.0.0.1:8765/

# automated browser checks (Chrome and Edge must be installed)
python -m venv .venv && .venv/Scripts/python -m pip install playwright==1.49.1
.venv/Scripts/python tests/site_check.py http://127.0.0.1:8765/ local
.venv/Scripts/python tests/site_check.py https://<site>/ deployed
```

There is no build step. The files in `src/` are the release.

## Conventions

* **Text:** all visible text lives in `src/js/content.js`, in
  `CONTENT.kk`, `CONTENT.ru` and `CONTENT.en`, which must have the same keys.
  HTML uses `data-i18n="key"`. Never hard-code text that only exists in one
  language.
* **Inserting text:** use `textContent`. Never use `innerHTML`, `eval` or
  inline event handlers. Content-Security-Policy allows only `'self'`.
* **Grader markers must not be removed:**
  * `data-testid="lang-kk|lang-ru|lang-en"`;
  * the eight `data-section` names;
  * `<html lang>` updates;
  * UTF-8 and viewport meta tags.
* **Assets:** no external fonts, scripts, CDNs or images, and no `http://` URLs.
  External links use `target="_blank" rel="noopener noreferrer"`.
* **Facts:** only facts confirmed by the owner. Never invent achievements,
  grades or experience.
* **Privacy:** never add a phone number, address, grades, documents, private
  photos or photos of other people.
* **Commits:** small, meaningful commit messages, one concern per commit.

## Forbidden actions

* Committing passwords, API keys, tokens, hosting or FTP credentials, or
  test logins (also in history).
* Pushing, tagging `v1.0` or uploading to hosting without the owner's
  approval.
* Adding dependencies or third-party components without listing them in
  `LICENSES.md`.

## Acceptance criteria

The release is done when all of these are true. `docs/requirements.csv`
holds AC-01 to AC-10, and `docs/tests.csv` holds their results.

1. AC-01, AC-02: language buttons on the page switch all text and `<html lang>`, and the choice is remembered.
2. AC-03: education names KBTU, the major and the previous school in all three languages, with no placeholder text.
3. AC-04: every external link is HTTPS, opens in a new tab and works.
4. AC-05: no horizontal scrolling at 375 px.
5. AC-06, AC-07: the contact form shows translated errors for invalid input and opens `mailto:` for valid input, sending nothing to a server.
6. AC-08: a privacy statement exists in all languages.
7. AC-09: every image has alt text, the first Tab reaches the skip link, and focus is visible.
8. AC-10: the public URL works over HTTPS, `http://` redirects to HTTPS, and there are no insecure assets.
9. `tests/site_check.py` passes against the deployed URL.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
