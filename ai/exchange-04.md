---
id: 4
date: 2026-12-06
tool: Claude Code (CLI, main session)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: debugging
---
## Prompt summary

The agent debugged three failures that came from the test tooling, not from
the website. No new human prompt; it continued exchange 01.

## Exact prompt

Standing instruction from exchange 01. The trigger was the agent's own
failed command output.

## Complete response

**Bug 1: the checker crashed on Kazakh text.** The first command printed:

```
UnicodeEncodeError: 'charmap' codec can't encode character 'Қ' in position 62: character maps to <undefined>
```

The agent's diagnosis: "The console is in cp1251, so it cannot print Kazakh
letters (Қ = U+049A)." Fix: run with `PYTHONIOENCODING=utf-8`. This is now
documented in the test commands.

**Bug 2: T-12 reported `keys=0`.** The agent's diagnosis: the checker read
`window.CONTENT`, but `content.js` declares `const CONTENT`, which does not
become a property of `window`. Fix: read
`(typeof CONTENT !== 'undefined') ? CONTENT : {}`. After the fix T-12 saw
81 keys in each language.

**Bug 3: T-07 found no `mailto:` link.** The agent's diagnosis: the page
builds the link in `main.js` and stores it on the form as `data-mailto`, but
the checker only looked at `window.open` and link clicks. Fix: also read the
form's `data-mailto`. Result after the fix:

```
T-07 PASS [forms] mailto='mailto:%5BTO%20CONFIRM%3A%20public%20email%5D?subject=Message%20from%20personal%20website&'; requests after submit=[]
```

**Follow-up: T-12 then flagged 10 identical strings.** These were the
personal name, technology lists, "GitHub", the example email and course
titles. The agent kept the check strict but allowed these language-neutral
keys explicitly, with a comment explaining why:

```
T-12 PASS [language] keys=81; same keys=True; empty=[]; identical-to-English=[]
14/16 checks passed (v1local-recheck: http://127.0.0.1:8765/)
```

## Output used

The fixes in `tests/site_check.py`.

## Problems found

An initial version of T-07 contained a leftover `expect_event` block that
would always time out. The agent removed it before the first run.

## Changes made

Commits "Test results of the first version (12/16) and fixes to the checker
(T-07, T-12)" and "Checker: allow language-neutral keys".

## Verification sources

`docs/evidence/test-results-v1local.json` (before the fix) and
`docs/evidence/test-results-v1local-recheck.json` (after the fix).
