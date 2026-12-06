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
