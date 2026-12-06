---
id: 3
date: 2026-12-06
tool: Claude Code (CLI, main session)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: testing
---
## Prompt summary

There was no new human prompt for this step. The agent continued the plan
from exchange 01 ("carry out TSIS #01"). It was guided by the acceptance
criteria AC-01 to AC-10 in `docs/requirements.csv` and the automated-check
rules in the submission guide. It wrote a browser test script and ran it
against the first version.

## Exact prompt

The standing instruction from exchange 01 (`клауд осыны орындау қажет`) plus
the context the agent loaded:

* `docs/requirements.csv` (AC-01 to AC-10);
* the "Website rules for automated checks" section of the submission guide;
* `AGENTS.md`.

## Complete response

The agent created `tests/site_check.py`, 16 checks using Playwright 1.49.1
with the installed Chrome and Edge. It served `src/` with
`python -m http.server 8765 --directory src` and ran:

```
.venv/Scripts/python tests/site_check.py http://127.0.0.1:8765/ v1local
```

Complete output of the first successful run (`docs/evidence/test-results-v1local.json`):

```
T-01 PASS [language] kk: lang=kk, title='Nurbek Khojabergen — ҚБТУ студенті'; ru: lang=ru, title='Nurbek Khojabergen — студент КБТУ'; en: lang=en, title='Nurbek Khojabergen — KBTU student'
T-02 PASS [language] html lang after reload = ru
T-03 FAIL [content] kk: placeholder text present; ru: placeholder text present; en: placeholder text present
T-04 FAIL [links] https://github.com/Nurbaa11/tsis01-24B032100 -> 404
T-05 PASS [responsive] overflow=0px, buttons visible=True
T-06 PASS [forms] kk: 'Атыңызды 2–60 таңба аралығында жазыңыз. | Дұрыс электрондық пошта мекенжайын енг'; ru: 'Введите имя длиной от 2 до 60 символов. | Введите корректный адрес эл. почты, на'; en: 'Please enter a name of 2 to 60 characters. | Please enter a valid email address,'
T-07 FAIL [forms] mailto=''; requests after submit=[]
T-08 PASS [content] characters per language: {'kk': 470, 'ru': 452, 'en': 434}
T-09 PASS [accessibility] missing alt=[]; first focus=['A', 'Skip to content', 'solid']; missing landmarks=[]
T-10 PASS [security] insecure=[]; third-party hosts=[]; n/a (local server)
T-11 PASS [markers] missing sections=[]; charset=UTF-8; viewport=True; title='Nurbek Khojabergen — KBTU student'
T-12 FAIL [language] keys=0; same keys=True; empty=[]; identical-to-English=[]
T-13 PASS [error handling] ?lang=xx -> en; blocked storage -> kk; errors=[]
T-14 PASS [performance] 6 responses, 46364 bytes
T-15 PASS [responsive] screenshots saved (reviewed by eye)
T-16 PASS [compatibility] Edge: lang=kk, missing sections=[]
12/16 checks passed (v1local: http://127.0.0.1:8765/)
```

The agent's interpretation:

* T-03 fails correctly, because the placeholders are still there.
* T-04 fails because the GitHub repository did not exist yet.
* T-07 and T-12 failed because of the checker itself (see exchange 04).

## Output used

`tests/site_check.py`, the results file and screenshots of the first version.

## Problems found

* Two failures were caused by the test code, not the site.
* The first run crashed before printing results (see exchange 04).

## Changes made

The checker was fixed in commits after this run. The site itself was not
changed for T-07 and T-12.

## Verification sources

`docs/evidence/test-results-v1local.json`; screenshots
`docs/evidence/v1local-*.png`; I opened them and compared them with the
results.
