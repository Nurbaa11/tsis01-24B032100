# TSIS #01 personal website

## Student

Nurbek Khojabergen, KBTU, student ID 24B032100, group `Thu, 14 - 17`.

## Links

* Website: see `submission.json` (`site_url`), served over HTTPS on InfinityFree
* Repository: https://github.com/Nurbaa11/tsis01-24B032100
* Vibe-coding platform: Claude (Claude Code, model Claude Opus 5.5). There is no public project link.

## Scope

A static personal website in Kazakh, Russian and English with these sections:

* introduction;
* education (KBTU, major, previous school);
* completed subjects;
* activities and achievements;
* projects;
* future plans;
* contact;
* privacy statement.

It has no login, database, analytics or third-party assets. The contact
form validates input in the browser and opens the visitor's email app.
Requirements, design, tests, AI evidence and deployment notes are in
`docs/` and `ai/`. The submission files are in `submission/`.

## How to run

```bash
python -m http.server 8765 --directory src     # then open http://127.0.0.1:8765/
```

Automated browser checks (Playwright with the installed Chrome and Edge):

```bash
python -m venv .venv
.venv/Scripts/python -m pip install playwright==1.49.1
.venv/Scripts/python tests/site_check.py http://127.0.0.1:8765/ local
```

Deployment: upload the contents of `src/`, including `.htaccess`, to
`htdocs/` with the InfinityFree File Manager. See `docs/06_deployment.md`.

## Repository map

| Path | Content |
|------|---------|
| `src/` | Website exactly as uploaded to `htdocs/` (`index.html`, `css/`, `js/content.js` with all three languages, `js/main.js`, `img/`, `.htaccess`) |
| `tests/site_check.py` | Automated browser checks used for `docs/tests.csv` |
| `docs/01_requirements.md` … `08_checkpoints.md` | Tasks T1–T8 |
| `docs/requirements.csv`, `docs/tests.csv` | Requirements, stories, acceptance criteria; executed tests |
| `docs/diagrams/` | Mermaid sources: sitemap, sequence, component; wireframes |
| `docs/evidence/` | Initial prompt, first AI output, screenshots, test results |
| `ai/` | AI exchanges with exact prompts and responses |
| `submission/` | `01_Report.pdf`, `02_Source.txt`, `03_AI_Evidence.pdf`, `04_Demo.txt`, `05_presentation.pptx` |
| `AGENTS.md`, `LICENSES.md`, `submission.json` | Agent rules, sources and licences, form data |

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
