# Requirements baseline

Written before any website code was generated (commit history: this file
precedes `src/`). IDs are stable and used in `requirements.csv`,
`tests.csv` and the traceability table in `04_testing.md`.

## Target audience

1. **Course teacher and graders** who check the TSIS #01 requirements on
   desktop and on a phone, partly with an automated browser script.
2. **Classmates and KBTU staff** who want a short overview of my studies and
   projects.
3. **Future internship recruiters** who need my skills, projects and a safe
   way to contact me, in Kazakh, Russian or English.

## User goals

| Audience | Goal |
|----------|------|
| Teacher / grader | Find every required section quickly, switch language anywhere, verify HTTPS and mobile layout. |
| Classmate | See what I study at KBTU and which projects I built. |
| Recruiter | Understand my skills and plans, open my public project links, contact me without needing my phone number. |

## Scope

* One public, static, responsive personal website in **Kazakh (kk), Russian
  (ru) and English (en)**.
* Sections: intro, education (KBTU, major, previous school), completed
  subjects, activities and achievements, projects, future plans, contact,
  privacy statement.
* A contact form that validates input in the browser and hands the message
  to the visitor's own email app. No data is stored on the server.
* Hosting on InfinityFree with a free HTTPS subdomain; source on a public
  GitHub repository.

## Constraints

* No purchases: free InfinityFree hosting and subdomain, free AI usage.
* InfinityFree free plan: static files and PHP only, no outgoing mail from
  PHP, occasional downtime, an "unreachable IP" notice on the dashboard.
* Public repository: no secrets, phone number, address, grades, documents or
  private photos, including in history.
* Automated grader markers are mandatory: `data-testid="lang-kk|ru|en"`,
  `<html lang>` update, `data-section` names, UTF-8, viewport, alt text, no
  horizontal scroll at 375 px, no `http://` assets.
* Deadline: 6 December 2026, 23:59 (UTC+5).

## Risks

| ID | Risk | Mitigation |
|----|------|------------|
| RK-01 | Oversharing personal data on a public site | Content classification in `02_content_privacy.md`; no phone, address, grades or photos of others |
| RK-02 | AI-generated text contains false claims about me | Every claim checked against facts I supplied; unknown facts left out |
| RK-03 | Machine translation errors in Kazakh or Russian | All three languages reviewed; same keys in every language file |
| RK-04 | Free hosting downtime or HTTPS not active yet | Test HTTPS after upload; keep the GitHub source as backup |
| RK-05 | Third-party assets break or leak visitor data | No external fonts, scripts or images; everything self-hosted |
| RK-06 | Deadline pressure leads to untested release | Automated browser tests run before tagging `v1.0` |

## Exclusions

* No login or authentication (`has_auth: false`), so no private area.
* No database, no server-side form storage, no analytics or tracking.
* No photographs of me or other people.
* No grades, transcripts, certificates as files, ID numbers other than the
  student ID required by the course form.
* No additional languages beyond kk, ru and en in this release.

## Requirements

### Functional requirements

| ID | Requirement | Priority | Iteration |
|----|-------------|----------|-----------|
| FR-01 | Visitor can switch between Kazakh, Russian and English on every main page with visible buttons. | high | 1 |
| FR-02 | Switching language updates all visible text, the page title, the meta description and `<html lang>`. | high | 1 |
| FR-03 | The chosen language is remembered on the next visit and can be set with `?lang=kk|ru|en`. | medium | 2 |
| FR-04 | The home page shows a short introduction (name, KBTU, focus). | high | 1 |
| FR-05 | An education section shows KBTU, my major and my previous school. | high | 1 |
| FR-06 | A subjects section lists completed subjects with short, accurate descriptions. | high | 1 |
| FR-07 | An activities section shows hobbies, achievements and extracurricular activities. | high | 1 |
| FR-08 | A projects section shows projects with safe public links only. | high | 1 |
| FR-09 | A plans section describes future study or career plans. | medium | 1 |
| FR-10 | A contact section offers public professional links and a form that validates name, email and message and shows errors in the current language. | high | 2 |
| FR-11 | A privacy section states what the site collects (nothing) and what it does not publish. | high | 1 |
| FR-12 | Navigation links jump to each section; a "back to top" link is available. | medium | 2 |

### Non-functional requirements

| ID | Category | Requirement |
|----|----------|-------------|
| NFR-01 | Responsiveness | Layout works from 320 px to 1920 px; no horizontal scrolling at 375 px. |
| NFR-02 | Usability | Any section is reachable in at most two clicks or taps from the top of the page. |
| NFR-03 | Accessibility | Semantic HTML landmarks, alt text on every image, visible keyboard focus, colour contrast at least 4.5:1, works without animations (`prefers-reduced-motion`). |
| NFR-04 | Privacy | No phone, address, grades, documents, photos of others or tracking; the form stores nothing. |
| NFR-05 | Security | Served only over HTTPS; no secrets in the repository; no `http://` or third-party assets; text inserted with `textContent`, never `innerHTML` from input. |
| NFR-06 | Performance | Total page weight under 200 KB; no external requests; first content visible in under 2 s on the free host. |
| NFR-07 | Maintainability | Content lives in one translation file separate from HTML and CSS; adding a language means adding one object. |
| NFR-08 | Compatibility | Works in current Chrome, Edge and Firefox on desktop and Chrome on Android. |

### User stories and acceptance criteria

| ID | Parent | Story / criterion |
|----|--------|-------------------|
| US-01 | FR-01 | As a visitor I want to read the site in Kazakh, Russian or English so that I understand it in my language. |
| AC-01 | US-01 | Given any main page, When I select KK, RU or EN, Then all visible text changes to that language and `<html lang>` becomes kk, ru or en. |
| AC-02 | US-01 | Given I chose RU, When I reload the page, Then it opens in Russian. |
| US-02 | FR-05 | As a teacher I want to see my student's education so that I can verify the required content. |
| AC-03 | US-02 | Given the education section, When I read it, Then it names KBTU, the major and the previous school in the chosen language. |
| US-03 | FR-08 | As a recruiter I want to see projects with links so that I can judge practical skills. |
| AC-04 | US-03 | Given the projects section, When I open a project link, Then it opens a public HTTPS page in a new tab without errors. |
| US-04 | NFR-01 | As a phone user I want the site to fit my screen so that I can read it without zooming. |
| AC-05 | US-04 | Given a 375 px wide screen, When I scroll the whole page, Then there is no horizontal scrolling and the language buttons stay reachable. |
| US-05 | FR-10 | As a recruiter I want to send a message so that I can contact the student without a phone number. |
| AC-06 | US-05 | Given the contact form, When I submit it with an empty name or an invalid email, Then I see an error message in the current language and nothing is sent. |
| AC-07 | US-05 | Given valid input, When I submit, Then my own email app opens with the message filled in. |
| US-06 | FR-11 | As a visitor I want to know what data the site handles so that I can trust it. |
| AC-08 | US-06 | Given the privacy section, When I read it, Then it says the site stores and tracks nothing and lists what is not published. |
| US-07 | NFR-03 | As a keyboard or screen-reader user I want to navigate the site so that I can use it without a mouse. |
| AC-09 | US-07 | Given only a keyboard, When I press Tab from the top, Then every link and button receives a visible focus outline in order, and every image has alt text. |
| US-08 | NFR-05 | As the site owner I want the site served securely so that visitors are not exposed to tampering. |
| AC-10 | US-08 | Given the public URL, When I open it with http://, Then the HTTPS version loads and no insecure asset is requested. |

## Backlog and iterations

| Rank | Item | Iteration | Status |
|------|------|-----------|--------|
| 1 | Requirements, privacy classification, design and diagrams | 1 | done |
| 2 | First AI-generated version: structure, sections, kk/ru/en switching (FR-01, FR-02, FR-04 to FR-09, FR-11) | 1 | done |
| 3 | Automated browser tests for grader markers, mobile width and language switching | 1 | done |
| 4 | Agentic code review and fixes | 2 | done |
| 5 | Language memory and `?lang=` (FR-03), navigation and back-to-top (FR-12) | 2 | done |
| 6 | Contact form with translated validation (FR-10) | 2 | done |
| 7 | Deployment to InfinityFree over HTTPS and hosted-site tests | 2 | done (17/17 on the deployed site) |
| 8 | Manual test with another person | 2 | done (M-01, overall verdict only) |

Iteration 1 produced a working local version. Iteration 2 added the items
ranked 4 to 8 after reviewing iteration 1. What changed at each teacher
checkpoint is recorded honestly in `08_checkpoints.md`.
