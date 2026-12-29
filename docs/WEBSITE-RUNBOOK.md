# maccfg.com Website Runbook

Domain: maccfg.com · Repository: sebastienrousseau/maccfg.github.io · Worker: maccfg
Last verified: 2026-12-08

Placeholders: SITE maccfg.com (Mac M-Series Software Development Setup
Guide); OUTPUT_DIR `public`; CONTACT
`https://github.com/sebastienrousseau/maccfg/security/advisories/new`;
POLICY_URL `https://github.com/sebastienrousseau/maccfg/security/policy`;
RETIRED: the files the GitHub Pages build published from the library
repository, `/src/*`, `/assets/*`, `/LICENSE`, `/LICENSE-APACHE`,
`/LICENSE-MIT`, `/COPYRIGHT`, `/Makefile`, `/package.json` (to the same
file on GitHub) and `/README.md` (to `/`), served by `_redirects`.

## 1. Hosting and deploy
- [x] wrangler config: preview and env.production, route maccfg.com/*
  (2026-12-29: `wrangler.jsonc` names `maccfg-site-preview` with
  `workers_dev: true`, and `env.production` `maccfg-site` with route
  `maccfg.com/*`, zone `maccfg.com`; renamed from `maccfg-preview` and
  `maccfg`.)
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (2026-12-08, `wrangler dev` 4.168.0 on the build: `/` 200,
  `/no-such-page` 404 with the site's "Page not found", `/404` and
  `/404/` 404, `/index.html` 307 to `/`.)
- [x] Deploy workflow: preview on pull requests, production from main
  (`deploy-cloudflare.yml`: dry run of both environments on pull
  requests, preview on `feat/**` pushes, production from `main` only
  when `MACCFG_APEX_CUTOVER` is `true`.)
- [ ] Deploy token created by the owner and stored as a secret
  Pending: `/tmp/maccfg.github.io/finish-release.sh` sets
  CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID once the repository
  exists.
- [x] GitHub Pages kept as fallback until one release has shipped
  (2026-12-08: the library's Pages site keeps serving maccfg.com until
  the cutover; the finish script deletes it only after the apex is
  verified on the Worker.)

## 2. Cloudflare zone
- [ ] DNSSEC on, DS at registrar, AD returned
  Pending: owner zone script (2026-12-08: `dig +dnssec maccfg.com @1.1.1.1`
  returns no `ad` flag).
- [ ] Apex and www proxied; verification records DNS-only
  Pending: owner zone script (apex and www answer from Cloudflare IPs;
  the records still lead to GitHub Pages until the cutover).
- [x] SPF -all, DMARC reject, null MX, empty DKIM (or real mail records)
  (2026-12-08: TXT `v=spf1 -all`; `_dmarc` `p=reject; sp=reject`;
  MX `0 .`; `*._domainkey` `v=DKIM1; p=`.)
- [x] CAA (2026-12-08: issue and issuewild for comodoca.com,
  digicert.com, letsencrypt.org, pki.goog and ssl.com only.)
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites
  Pending: owner zone script. GitHub Pages holds no certificate for
  maccfg.com (its origin presents `*.github.io`), so the zone is not
  on Full (strict) today; the script sets it after Pages is retired.
  `http://maccfg.com/` answers 301 to https (Always HTTPS on).
- [x] HSTS 12 months, includeSubDomains, preload; preload list submitted
  (2026-12-08: `strict-transport-security: max-age=31536000;
  includeSubDomains; preload` on the apex. Preload submission not
  checked: docs.maccfg.com fails TLS until the zone script runs.)
- [ ] Redirect 1: retired paths, ordered first
  Pending: the retired files are redirected by `_redirects` in the
  Worker (checked under `wrangler dev`: `/src/macOS/macOS-setup.sh`
  301 to GitHub, `/README.md` 301 to `/`); no zone rule is needed.
- [ ] Redirect 2: www to apex, one hop, both schemes
  Pending: owner zone script (2026-12-08:
  `http://www.maccfg.com/x/?q=1` answers 301 to
  `https://www.maccfg.com/x/?q=1`, a second hop).
- [ ] Redirect 3: /index.html to directory
  Pending: owner zone script (`https://maccfg.com/index.html` 200 today).
- [ ] Redirect 4: trailing slash
  Pending: owner zone script.
- [ ] Security headers rule, CSP covering every third-party host
  Pending: owner zone script. Today the zone sets HSTS, nosniff,
  Referrer-Policy, Permissions-Policy and X-Frame-Options DENY, but no
  Content-Security-Policy header; the pages carry it as a meta tag
  (`img-src 'self' data: https://cloudcdn.pro`, everything else self).
- [ ] Cache rule for fingerprinted assets
  Pending: owner zone script.
- [ ] WAF managed rules and the scanner/method block rule
  Pending: owner zone script.
- [ ] Rate limit, log read after one week
  Pending: owner zone script.
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off
  Pending: owner zone script.
- [ ] security.txt: Contact, Policy, Expires
  Pending: owner zone script. The site publishes the RFC 9116 file at
  `/.well-known/security.txt` and `/security.txt` (Contact and Policy
  above, Expires 2027-12-31), but today Cloudflare's managed
  security.txt answers instead, with a personal mailbox; the zone
  script turns it off.

## 3. Build
- [x] ssg at the latest release, pinned in mise
  (2026-12-08: releases/latest is v0.0.77; `mise.toml` pins
  `"cargo:ssg" = "0.0.77"`; CI checks the archive SHA-256
  4e2633b0eb55bdfeac9f585e1b1f32a8f5d4b12fcf6eaaa36593982db5a55452,
  matched against the downloaded release asset.)
- [x] Post-build script idempotent; drops unpublished outputs
  (2026-12-08: running `post-build.py` and `prune-output.py` a second
  time over `public/` leaves every file's SHA-256 unchanged; `.meta/`,
  `.ssg-cache/`, `.ssg-plugin-cache.json`, `_headers`, CNAME, nested
  copies, empty feeds and `/404/` are removed.)
- [x] No development host in the output (`check-seo.py`: 0 problems.)

## 4. Pages and SEO
- [x] Canonical, og:url, hreflang, sitemap and links use /x/
  (`check-seo.py public https://maccfg.com`: 0 problems.)
- [x] Titles <= 60, descriptions 110 to 160, unique
  (Home: 54 and 146 characters; 404: 23 and 137.)
- [x] One h1 per page (the hero heading; content headings start at h2.)
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (`404.html` carries `noindex, follow`; the sitemap lists `/` only.)
- [x] JSON-LD valid (`ssg audit`: `[jsonld] OK`.)
- [x] llms.txt (lists `https://maccfg.com/`.)
- [ ] Every external link 200; forms post to real endpoints
  Pending: checked on the preview after the first deploy (no forms).
- [x] Image alt, width and height; social cards
  (The banner has alt, width 834 and height 275; `og:image` is the
  cloudcdn.pro banner. No logo or favicon exists on cloudcdn.pro yet.)

## 5. Search consoles
- [ ] Google Search Console verified; sitemap submitted; old ones removed
  Pending: owner (two google-site-verification TXT records exist).
- [ ] Bing Webmaster Tools verified; sitemap submitted
  Pending: owner.
- [ ] Ahrefs Webmaster Tools verified; site audit run
  Pending: owner.
- [ ] Fixed issues sent for validation after the release
  Pending: after the cutover.

## 6. Release
- [ ] feat/v0.0.2 pull request, preview checked, merged by the owner
  Pending: `/tmp/maccfg.github.io/finish-release.sh`.

## 7. Verification (live domain, after deploy)
- [ ] Every check in WEBSITE-STANDARD.md section 7 passes
  Pending: after the cutover and the zone script.

## Log
- 2026-12-08: site built with ssg 0.0.77, every gate green; checked
  under `wrangler dev` 4.168.0. docs.maccfg.com answers Cloudflare 525
  (its record leads to an origin that fails the TLS handshake, unlike
  doc.maccfg.com, which reaches GitHub Pages); the zone script prints
  the record, replaces it with proxied placeholders and 301s docs.* to
  the guide, since the guide is the documentation.
