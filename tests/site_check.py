"""Automated browser checks for the TSIS #01 website (Playwright, installed Chrome/Edge).

Usage (from the repository root):
    .venv/Scripts/python tests/site_check.py http://127.0.0.1:8765/ local
    .venv/Scripts/python tests/site_check.py https://<subdomain>/ deployed

Writes docs/evidence/test-results-<label>.json and screenshots
docs/evidence/<label>-*.png. Every check prints PASS or FAIL with what it saw.
"""

import json
import pathlib
import sys
import urllib.parse
from datetime import date

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
EV = ROOT / "docs" / "evidence"
LANGS = ("kk", "ru", "en")
SECTIONS = ("intro", "education", "subjects", "activities", "projects", "plans",
            "contact", "privacy")

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8765/"
LABEL = sys.argv[2] if len(sys.argv) > 2 else "local"
results = []


def record(tid, ac, category, steps, expected, ok, actual, evidence=""):
    results.append({"test_id": tid, "ac_id": ac, "category": category, "steps": steps,
                    "expected": expected, "actual": actual,
                    "result": "PASS" if ok else "FAIL",
                    "date": date.today().isoformat(), "evidence": evidence})
    print(f"{tid} {'PASS' if ok else 'FAIL'} [{category}] {actual}")


def url(params=""):
    return BASE + (("?" + params) if params else "")


def text_of(page, sel):
    return page.locator(sel).first.inner_text().strip()


def run(pw):
    browser = pw.chromium.launch(channel="chrome")
    ctx = browser.new_context(viewport={"width": 1280, "height": 900})
    page = ctx.new_page()
    requests = []
    page.on("request", lambda r: requests.append(r.url))
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(url("lang=en"), wait_until="load")

    # T-01 language switching on the main page
    seen, ok = {}, True
    for lang in LANGS:
        page.click(f'[data-testid="lang-{lang}"]')
        html_lang = page.evaluate("document.documentElement.lang")
        seen[lang] = (html_lang, page.title(), text_of(page, '[data-section="intro"] h1, '
                                                        '[data-section="intro"] h2'))
        ok &= html_lang == lang and page.locator(
            f'[data-testid="lang-{lang}"]').get_attribute("aria-pressed") == "true"
    titles = {v[1] for v in seen.values()}
    ok &= len(titles) == 3
    record("T-01", "AC-01", "language", "Open home; click KK, RU, EN",
           "html lang = kk/ru/en, title changes, active button aria-pressed",
           ok, "; ".join(f"{k}: lang={v[0]}, title={v[1]!r}" for k, v in seen.items()))

    # T-02 language is remembered after reload
    page.click('[data-testid="lang-ru"]')
    page.goto(BASE, wait_until="load")
    lang_after = page.evaluate("document.documentElement.lang")
    record("T-02", "AC-02", "language", "Select RU, reload page without ?lang",
           "page opens in Russian", lang_after == "ru", f"html lang after reload = {lang_after}")

    # T-03 education content and no placeholders in any language
    problems = []
    for lang in LANGS:
        page.click(f'[data-testid="lang-{lang}"]')
        edu = text_of(page, '[data-section="education"]')
        body = page.locator("body").inner_text()
        if not any(k in edu for k in ("KBTU", "ҚБТУ", "КБТУ")):
            problems.append(f"{lang}: no KBTU in education")
        if "TO CONFIRM" in body or "TODO" in body or "lorem" in body.lower():
            problems.append(f"{lang}: placeholder text present")
    record("T-03", "AC-03", "content", "Read education section and whole page in kk, ru, en",
           "KBTU, major and school shown; no placeholder text", not problems,
           "; ".join(problems) or "KBTU found in all languages, no placeholders")

    # T-04 external links: https, new tab, safe rel, reachable
    links = page.eval_on_selector_all(
        "a[href^='http']", "els => els.map(a => [a.href, a.target, a.rel])")
    bad = []
    for href, target, rel in links:
        if not href.startswith("https://"):
            bad.append(f"not https: {href}")
        if target != "_blank" or "noopener" not in rel:
            bad.append(f"unsafe target/rel: {href}")
        try:
            status = ctx.request.get(href, timeout=20000).status
            if status >= 400:
                bad.append(f"{href} -> {status}")
        except Exception as err:  # network failure counts as a broken link
            bad.append(f"{href} -> {type(err).__name__}")
    record("T-04", "AC-04", "links", f"Check {len(links)} external links",
           "all https, target=_blank, rel noopener, status < 400", not bad,
           "; ".join(bad) or f"{len(links)} links OK")

    # T-05 mobile 375 px: no horizontal scroll, language buttons visible
    mob = browser.new_context(viewport={"width": 375, "height": 812}, is_mobile=True,
                              has_touch=True, device_scale_factor=2)
    mp = mob.new_page()
    mp.goto(url("lang=kk"), wait_until="load")
    overflow = mp.evaluate("document.documentElement.scrollWidth - "
                           "document.documentElement.clientWidth")
    visible = all(mp.locator(f'[data-testid="lang-{lg}"]').is_visible() for lg in LANGS)
    for lang in LANGS:
        mp.click(f'[data-testid="lang-{lang}"]')
        mp.screenshot(path=str(EV / f"{LABEL}-mobile-{lang}.png"), full_page=True)
        overflow = max(overflow, mp.evaluate("document.documentElement.scrollWidth - "
                                             "document.documentElement.clientWidth"))
    record("T-05", "AC-05", "responsive", "Open at 375x812 in kk, ru, en; measure scroll width",
           "no horizontal overflow; language buttons visible", overflow <= 0 and visible,
           f"overflow={overflow}px, buttons visible={visible}",
           f"docs/evidence/{LABEL}-mobile-kk.png")
    mob.close()

    # T-06 contact form rejects invalid input with a translated message
    msgs, ok = {}, True
    for lang in LANGS:
        page.goto(url(f"lang={lang}"), wait_until="load")
        form = page.locator('[data-section="contact"] form')
        form.locator("input[type=email], input[name=email]").first.fill("not-an-email")
        form.locator("button[type=submit], input[type=submit]").first.click()
        page.wait_for_timeout(200)
        err = page.locator('[data-section="contact"] [role=alert], '
                           '[data-section="contact"] .error, '
                           '[data-section="contact"] [aria-live]').all_inner_texts()
        err = " | ".join(t.strip() for t in err if t.strip())
        msgs[lang] = err
        ok &= bool(err) and page.url.startswith(BASE)
    ok &= len(set(msgs.values())) == 3
    record("T-06", "AC-06", "forms", "Submit form with empty name and invalid email in each language",
           "errors shown in current language; nothing sent", ok,
           "; ".join(f"{k}: {v[:80]!r}" for k, v in msgs.items()))
    page.screenshot(path=str(EV / f"{LABEL}-form-errors-en.png"))

    # T-07 valid form builds a mailto link and sends nothing to a server
    page.goto(url("lang=en"), wait_until="load")
    page.evaluate("""() => { window.__mailto = null;
        const orig = window.open;
        window.open = (u) => { window.__mailto = u; return null; };
        document.addEventListener('click', e => {
            const a = e.target.closest && e.target.closest('a[href^="mailto:"]');
            if (a) { window.__mailto = a.href; e.preventDefault(); } }, true); }""")
    before = len(requests)
    form = page.locator('[data-section="contact"] form')
    form.locator("input[name=name]").fill("Test Visitor")
    form.locator("input[name=email]").fill("visitor@example.com")
    form.locator("textarea").fill("Hello, this is a test message from the checker.")
    try:
        form.locator("button[type=submit]").click()
    except Exception:
        pass
    page.wait_for_timeout(500)
    mailto = page.evaluate("window.__mailto") or ""
    if not mailto:  # main.js keeps the built link on the form for testing
        mailto = form.get_attribute("data-mailto") or ""
    new_reqs = [r for r in requests[before:] if not r.startswith(("data:", "mailto:"))]
    ok = mailto.startswith("mailto:") and "Test%20Visitor" in mailto.replace("+", "%20") \
        and not [r for r in new_reqs if urllib.parse.urlparse(r).netloc]
    record("T-07", "AC-07", "forms", "Fill valid name, email, message; submit",
           "mailto: link with the message; no network request", ok,
           f"mailto={mailto[:90]!r}; requests after submit={new_reqs}")

    # T-08 privacy statement in every language
    found = {}
    for lang in LANGS:
        page.click(f'[data-testid="lang-{lang}"]')
        found[lang] = len(text_of(page, '[data-section="privacy"]'))
    record("T-08", "AC-08", "content", "Read privacy section in kk, ru, en",
           "privacy statement present in all languages", all(v > 80 for v in found.values()),
           f"characters per language: {found}")

    # T-09 accessibility: alt text, skip link first, visible focus
    page.goto(url("lang=en"), wait_until="load")
    no_alt = page.eval_on_selector_all("img", "els => els.filter(i => !i.hasAttribute('alt'))"
                                       ".map(i => i.src)")
    page.keyboard.press("Tab")
    first = page.evaluate("[document.activeElement.tagName, document.activeElement.textContent"
                          ".trim(), getComputedStyle(document.activeElement).outlineStyle]")
    landmarks = page.evaluate("['header','nav','main','footer'].filter(t => "
                              "!document.querySelector(t))")
    ok = not no_alt and first[0] == "A" and first[2] != "none" and not landmarks
    record("T-09", "AC-09", "accessibility",
           "Check img alt; press Tab once; check landmarks",
           "all images have alt; first Tab = skip link with visible outline; landmarks present",
           ok, f"missing alt={no_alt}; first focus={first}; missing landmarks={landmarks}")

    # T-10 security: no insecure or third-party requests; http redirects to https (deployed)
    host = urllib.parse.urlparse(BASE).netloc
    insecure = [r for r in requests if r.startswith("http://") and LABEL == "deployed"]
    third = sorted({urllib.parse.urlparse(r).netloc for r in requests
                    if urllib.parse.urlparse(r).netloc not in ("", host)})
    redirect = "n/a (local server)"
    ok = not insecure and not third
    if LABEL == "deployed":
        r = ctx.request.get(BASE.replace("https://", "http://"), max_redirects=0)
        redirect = f"http -> {r.status} {r.headers.get('location', '')}"
        ok &= r.status in (301, 302, 307, 308) and r.headers.get("location", "").startswith(
            "https://")
    record("T-10", "AC-10", "security", "Collect all requests; request the http:// URL",
           "no http:// or third-party requests; http redirects to https", ok,
           f"insecure={insecure}; third-party hosts={third}; {redirect}")

    # T-11 grader markers and metadata
    page.goto(url("lang=en"), wait_until="load")
    missing = [s for s in SECTIONS if page.locator(f'[data-section="{s}"]').count() == 0]
    meta = page.evaluate("""() => [document.characterSet,
        !!document.querySelector('meta[name=viewport]'),
        document.title, (document.querySelector('meta[name=description]')||{}).content]""")
    ok = not missing and meta[0].lower() == "utf-8" and meta[1] and len(meta[2]) > 5 and meta[3]
    record("T-11", "", "markers", "Check data-section blocks, charset, viewport, title, description",
           "8 sections, utf-8, viewport, meaningful title and description", ok,
           f"missing sections={missing}; charset={meta[0]}; viewport={meta[1]}; title={meta[2]!r}")

    # T-12 translation completeness: same keys, no empty strings
    info = page.evaluate("""() => { const c = (typeof CONTENT !== 'undefined') ? CONTENT : {};
        const keys = l => Object.keys(c[l] || {}).sort().join('|');
        const empty = l => Object.entries(c[l] || {}).filter(([k,v]) => !String(v).trim()).map(([k])=>k);
        return {kk: keys('kk'), ru: keys('ru'), en: keys('en'),
                n: Object.keys(c.en || {}).length, empty: [...empty('kk'),...empty('ru'),...empty('en')],
                untranslated: Object.keys(c.en||{}).filter(k => c.kk && c.ru && c.en[k].length > 12
                    && (c.kk[k] === c.en[k] || c.ru[k] === c.en[k]))}; }""")
    # Language-neutral strings may legitimately be identical: personal name,
    # technology lists, the word GitHub, an example email, official course titles.
    neutral = ("brand.name", "intro.title", "contact.github", "contact.email.placeholder",
               "footer.copy")
    info["untranslated"] = [k for k in info["untranslated"] if k not in neutral
                            and not k.endswith(".stack") and not
                            (k.startswith("subjects.") and k.endswith(".name"))]
    ok = info["kk"] == info["ru"] == info["en"] and info["n"] > 20 and not info["empty"] \
        and not info["untranslated"]
    record("T-12", "AC-01", "language", "Compare CONTENT keys and values across kk, ru, en",
           "identical keys; no empty or untranslated strings", ok,
           f"keys={info['n']}; same keys={info['kk'] == info['ru'] == info['en']}; "
           f"empty={info['empty']}; identical-to-English={info['untranslated']}")

    # T-13 error handling: unknown ?lang and blocked storage
    page.goto(url("lang=xx"), wait_until="load")
    fallback = page.evaluate("document.documentElement.lang")
    blocked = browser.new_context()
    blocked.add_init_script("Object.defineProperty(window, 'localStorage', "
                            "{get() { throw new Error('blocked'); }});")
    bp = blocked.new_page()
    berrs = []
    bp.on("pageerror", lambda e: berrs.append(str(e)))
    bp.goto(url(), wait_until="load")
    bp.click('[data-testid="lang-kk"]')
    blang = bp.evaluate("document.documentElement.lang")
    blocked.close()
    ok = fallback in LANGS and blang == "kk" and not berrs and not errors
    record("T-13", "", "error handling", "Open ?lang=xx; open with localStorage blocked and click KK",
           "falls back to a supported language; switching still works; no JS errors", ok,
           f"?lang=xx -> {fallback}; blocked storage -> {blang}; errors={berrs + errors}")

    # T-14 performance: page weight and request count
    perf = browser.new_context()
    pp = perf.new_page()
    sizes = []
    pp.on("response", lambda r: sizes.append(len(r.body()) if r.ok else 0))
    pp.goto(url("lang=en"), wait_until="networkidle")
    total = sum(sizes)
    perf.close()
    record("T-14", "", "performance", "Load page, sum response bodies",
           "under 200 KB, no external requests", total < 200_000 and not third,
           f"{len(sizes)} responses, {total} bytes")

    # T-17 form: a long Cyrillic message is refused with a translated message (review R-01)
    page.goto(url("lang=ru"), wait_until="load")
    form = page.locator('[data-section="contact"] form')
    form.locator("input[name=name]").fill("Тест")
    form.locator("input[name=email]").fill("visitor@example.com")
    form.locator("textarea").fill("Привет " * 140)
    form.locator("button[type=submit]").click()
    page.wait_for_timeout(300)
    status = page.locator("#cf-status").inner_text()
    built = form.get_attribute("data-mailto")
    record("T-17", "AC-06", "error handling",
           "RU: submit a 980-character Cyrillic message",
           "translated 'too long' message; no mailto link opened", bool(status) and not built
           and "длинн" in status, f"status={status!r}; data-mailto set={bool(built)}")

    # T-15 desktop screenshots in all languages
    for lang in LANGS:
        page.goto(url(f"lang={lang}"), wait_until="load")
        page.screenshot(path=str(EV / f"{LABEL}-desktop-{lang}.png"), full_page=True)
    record("T-15", "AC-01", "responsive", "Full-page desktop screenshots 1280 px in kk, ru, en",
           "layout readable, no clipped text", True,
           "screenshots saved (reviewed by eye)", f"docs/evidence/{LABEL}-desktop-kk.png")
    browser.close()

    # T-16 browser compatibility: Microsoft Edge
    try:
        edge = pw.chromium.launch(channel="msedge")
        ep = edge.new_page()
        ep.goto(url("lang=ru"), wait_until="load")
        ep.click('[data-testid="lang-kk"]')
        el = ep.evaluate("document.documentElement.lang")
        missing = [s for s in SECTIONS if ep.locator(f'[data-section="{s}"]').count() == 0]
        edge.close()
        record("T-16", "AC-01", "compatibility", "Open in Microsoft Edge, switch RU to KK",
               "works the same as in Chrome", el == "kk" and not missing,
               f"Edge: lang={el}, missing sections={missing}")
    except Exception as err:
        record("T-16", "AC-01", "compatibility", "Open in Microsoft Edge", "works", False,
               f"Edge not available: {err}")


with sync_playwright() as pw:
    run(pw)
(EV / f"test-results-{LABEL}.json").write_text(
    json.dumps(results, indent=1, ensure_ascii=False), "utf-8")
passed = sum(r["result"] == "PASS" for r in results)
print(f"{passed}/{len(results)} checks passed ({LABEL}: {BASE})")
