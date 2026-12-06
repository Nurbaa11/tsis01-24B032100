# Content, privacy and ethics

## Content inventory (kk, ru, en)

All text is in `src/js/content.js` under the same keys in `kk`, `ru` and
`en`. The keys, not the words, are listed here, so the inventory is
identical for all three languages.

| Section (`data-section`) | Content | kk | ru | en | Source / owner |
|---|---|---|---|---|---|
| intro | Name, KBTU, short focus line, two buttons | ✓ | ✓ | ✓ | Me |
| education | KBTU, major, previous school | ✓ | ✓ | ✓ | Me (facts I confirmed) |
| subjects | Completed subjects (PP1, PP2, Databases, Statistics, ADS, Web Development, Software Engineering) with one-line descriptions | ✓ | ✓ | ✓ | Me (course names as taught at KBTU) |
| activities | Hobbies, achievements, extracurricular activities | ✓ | ✓ | ✓ | Me |
| projects | Phonebook (PostgreSQL), event registration checker, EventHub team project, this website, skills list | ✓ | ✓ | ✓ | Me; EventHub is a team project, and only my own part is described; skills are limited to tools used in my own projects |
| plans | Future study and career plans | ✓ | ✓ | ✓ | Me |
| contact | GitHub profile link, contact form | ✓ | ✓ | ✓ | Me |
| privacy | Privacy statement | ✓ | ✓ | ✓ | Me |
| metadata | Page title, meta description, button labels, form labels, placeholders, validation messages | ✓ | ✓ | ✓ | Me |

| External item | Source | Owner | Licence |
|---|---|---|---|
| Favicon `img/favicon.svg` (letters "NK") | Drawn in SVG for this site | Me | MIT |
| Photographs | None used | n/a | n/a |
| Icons, fonts, frameworks | None used (system fonts, CSS only) | n/a | n/a |
| Certificates or documents | None published | n/a | n/a |
| Link: GitHub profile `github.com/Nurbaa11` | GitHub | Me (my account) | n/a |

## Public / private / omitted

| Personal detail | Class | Reason |
|---|---|---|
| Full name | Public | Needed for a personal site and the course |
| University (KBTU), major, year of study | Public | Required content |
| Previous school: IQanat High School of Burabay (grades 10–11) | Public | Required content; it identifies only a school, not a home |
| Lyceum attended in grades 5–9 | Public (type only) | The name is not published. It is not needed and identifies my home town. |
| Completed subjects (names only) | Public | Required content |
| Grades, GPA, transcripts | **Omitted** | Forbidden by the task; private |
| Student ID 24B032100 | **Omitted from the site** | Private identifier. It appears only in the repository name and form, because the course requires it. |
| Phone number, home address, date of birth | **Omitted** | Forbidden by the task; not needed |
| Email address khodjabergen@gmail.com | Public | I chose to publish it (decision on 2026-12-06) as the main contact. It is shown as a mailto link and used by the form. Risk: spam. Accepted. |
| GitHub username | Public | Professional link I control |
| Photos of me | Omitted | Not needed; lowers risk |
| Photos or names of other people (EventHub teammates) | **Omitted** | No permission collected; teammates are not named |
| Hobbies and achievements | Public | Only items I confirmed |
| Login-protected content | n/a | No login on this site |

## Permissions

No information or photographs about other people are published. The
EventHub team project is described by its purpose and my own role only,
without naming teammates, so no permission is needed. If a teammate is ever
named, written permission will be requested first.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| **Oversharing.** A public page reveals data that enables tracking or identity misuse. | Medium | High | Classification table above. No phone, address, birth date, grades, ID or photos. Repository and history checked for secrets before release. |
| **Copyright.** Reusing photos, icons or text from others without a licence. | Low | Medium | No third-party assets. Every item is listed in `LICENSES.md`. Course names are factual titles. |
| **False claims.** The AI invents skills, awards or experience to make the page look better. | Medium | High | The first AI version had to mark unknown facts as `[TO CONFIRM]`. Every claim was replaced only with facts I confirmed. Test T-03 fails if any placeholder remains. |
| **Bias in generated text.** The AI uses inflated or stereotyped wording, or uneven quality between languages (Kazakh weaker than English). | Medium | Medium | Plain, factual wording. All three languages read and corrected by me. Test T-12 checks that no string is left untranslated. |
| **Account security.** Hosting, GitHub or email accounts taken over and the site defaced. | Low | High | Strong unique passwords and 2FA on GitHub. Hosting password never written in the repository or chat. No FTP credentials in files. `.htaccess` forces HTTPS. |

## Contact method

* A visible email link, `khodjabergen@gmail.com`, published by my choice.
* A link to my public GitHub profile, which opens in a new tab.
* A contact form that checks name, email and message in the browser and
  then opens the visitor's own email app with a message to that address
  (`mailto:`). The site stores and sends nothing, and needs no server
  script.
* No phone number or home address anywhere.
