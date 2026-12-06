# Design

## Sitemap and wireframes

* Sitemap: `diagrams/sitemap.mmd`. The site is one page (`index.html`) with
  eight sections reachable from the sticky navigation.
* Low-fidelity wireframes for desktop (1280 px) and mobile (375 px):
  `diagrams/wireframes.md`.

## UML diagrams

| Diagram | Type | Source |
|---------|------|--------|
| Language switching | Sequence diagram | `diagrams/sequence-language-switch.mmd` |
| Site structure | Component diagram (Mermaid flowchart) | `diagrams/component-structure.mmd` |

Both are editable Mermaid sources and render on GitHub.

## Architecture and page structure

A static front end with no server code:

```
src/                      uploaded as-is to InfinityFree htdocs/
  index.html              semantic HTML: header, nav, main, 8 <section data-section=...>, footer
  css/style.css           all presentation: layout grid, colours, focus styles, reduced motion
  js/content.js           all text: CONTENT = { kk: {...}, ru: {...}, en: {...} }
  js/main.js              behaviour: language switching, nav highlight, contact form validation
  img/favicon.svg         own icon
  .htaccess               redirect HTTP to HTTPS, security headers, UTF-8
```

* Every translatable element carries `data-i18n="key"`. `main.js` fills it
  with `textContent` from `CONTENT[lang][key]`. HTML holds the structure,
  `content.js` holds the words, and CSS holds the looks (NFR-07).
* Sections carry the grader markers `data-section="intro|education|subjects|activities|projects|plans|contact|privacy"`.

## Navigation

* A sticky header has the name, links to every section, and the three
  language buttons. Every section is one click away (NFR-02).
* On phones the section links scroll sideways inside their own bar. The
  language buttons stay visible, so no hidden menu is needed.
* A skip link ("Skip to content") is the first focusable element, and a
  back-to-top link sits in the footer (FR-12).

## Language switching

* Buttons: `data-testid="lang-kk"`, `lang-ru`, `lang-en`, with `aria-pressed`
  on the active one.
* The language is chosen in this order: `?lang=` in the URL, then the saved
  choice in `localStorage`, then the browser language, then English (FR-03).
* Switching updates all `[data-i18n]` text, form placeholders and error
  messages, `document.title`, the meta description and `<html lang>`
  (FR-02). The URL's `?lang=` is updated with `history.replaceState`, so
  a copied link opens in the same language.
* Sequence: `diagrams/sequence-language-switch.mmd`.

## Storage

* No server storage and no database.
* `localStorage` keeps one value: `lang`. If storage is blocked, the site
  still works without remembering the choice.
* The contact form does not send anything to a server. On valid input it
  opens a `mailto:` link in the visitor's own email app (FR-10, NFR-04).

## Design decisions and trade-offs

| ID | Decision | Alternatives | Trade-off |
|----|----------|--------------|-----------|
| DD-01 | **One page with client-side language switching** from a single `content.js` | Three separate HTML files per language (`/kk/`, `/ru/`, `/en/`) | Pro: one structure, so translations cannot drift apart, and switching is instant without losing scroll position. Con: text is filled by JavaScript, so without JavaScript only the default English text in the HTML is shown, and search engines index mainly the English text. |
| DD-02 | **Contact form opens `mailto:`** instead of a PHP mail script | PHP `mail()` on InfinityFree; a third-party form service | Pro: no server data, no spam storage, no third party, and InfinityFree blocks outgoing PHP mail anyway. Con: the visitor needs an email app, and the message is not sent automatically. |
| DD-03 | **No external fonts, frameworks or CDNs**; system font stack and hand-written CSS | Bootstrap or Tailwind from a CDN; Google Fonts | Pro: no third-party requests (privacy), page weight stays small, and nothing can break if a CDN fails or becomes `http://`. Con: more CSS to write by hand, and the typography is less distinctive. |
| DD-04 | **No photographs** | Profile photo | Pro: lower privacy risk and no copyright or permission questions. Con: the page feels less personal. |

## Reused components

None. No libraries, frameworks, fonts, icon packs or images from other
authors are used. The favicon and all code were written for this project,
with AI assistance as documented in `ai/`. See `../LICENSES.md`.
