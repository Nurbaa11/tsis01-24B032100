# Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Use | URL | HTTPS |
|----------|-----|-----|-------|
| InfinityFree (free plan, free subdomain) | Hosting of `src/` in `htdocs/` | https://nurbekturaly.freedev.app/ | Yes; http redirects with 301 to https (T-10) |
| GitHub | Public source repository | https://github.com/Nurbaa11/tsis01-24B032100 | Yes |

Nothing was bought, and no custom domain was registered.

## Public URL

https://nurbekturaly.freedev.app/ (language links: `?lang=kk`, `?lang=ru`, `?lang=en`)

## Release tag

* **Tag:** `v1.0` on `main` in https://github.com/Nurbaa11/tsis01-24B032100.
* **Commit:** the full 40-character SHA is `git rev-parse v1.0` and is entered in the submission form.
* **Upload:** the files on the server are the contents of `src/` at that tag, uploaded as a ZIP with File Manager "Upload & Unzip".

## Launch date

6 December 2026. The first upload was at about 20:30 (UTC+5). The final
re-upload with the D-09 fix was at about 20:45. The deployed check ran at
20:50.

## Screenshots

Taken automatically by `tests/site_check.py` on the deployed site (real
Chrome):

| View | kk | ru | en |
|------|----|----|----|
| Desktop 1280 px, full page | `evidence/deployed-desktop-kk.png` | `evidence/deployed-desktop-ru.png` | `evidence/deployed-desktop-en.png` |
| Mobile 375 px, full page | `evidence/deployed-mobile-kk.png` | `evidence/deployed-mobile-ru.png` | `evidence/deployed-mobile-en.png` |
| Form validation errors | | | `evidence/deployed-form-errors-en.png` |

<p class="shots"><img src="evidence/deployed-mobile-kk.png" alt="Deployed site on a 375 px screen in Kazakh"><img src="evidence/deployed-mobile-ru.png" alt="Deployed site on a 375 px screen in Russian"><img src="evidence/deployed-mobile-en.png" alt="Deployed site on a 375 px screen in English"></p>

## Checks on hosted site

* **Automated:** `tests/site_check.py https://nurbekturaly.freedev.app/ deployed` passed **17/17** (`evidence/test-results-deployed.json`). It covers every language, navigation markers, all external links, the form, the mobile layout, assets (7 responses, about 58 KB, no third-party or `http://` requests), the http→https redirect and Edge.
* **Response headers**, read in real Chrome (`evidence/deployed-headers.txt`):
  * `content-type: text/html; charset=utf-8`;
  * HSTS `max-age=31536000`;
  * CSP `default-src 'self' …`;
  * `nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`.
* **Directory listing:** `GET /css/` returns 403.
* **Kazakh and Cyrillic characters** display correctly. Checked in the deployed screenshots and in T-01 titles such as "ҚБТУ студенті".
* **Manual:** I checked all three languages on my laptop and found and fixed D-09. A classmate tested on their own device and reported that everything works (`04_testing.md`, M-01).

## Hosting limitations

* **Anti-bot challenge:** InfinityFree serves a JavaScript challenge (`/aes.js`) and sets a `__test` cookie before the first page view. Simple tools without JavaScript, such as `curl`, receive the challenge page instead of the site. Real browsers pass automatically. The privacy text says that the host may set a technical cookie.
* **Free plan:** no guaranteed uptime, and the dashboard warns that some server IP addresses are occasionally unreachable. The source on GitHub is the backup.
* **No PHP mail:** this is why the contact form uses `mailto:`.
* **Caching:** browsers cached old JavaScript after the first re-upload (D-09). Asset URLs now carry a version (`?v=1.1`), which must be raised on every release.
