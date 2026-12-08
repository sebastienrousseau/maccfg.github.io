# Changelog

All notable changes to maccfg.com are documented here. The format is
based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.0.2]

### Added

- The maccfg.com guide, built with ssg 0.0.77 on its own maccfg theme:
  the Mac M-Series Software Development Setup Guide on one page, ported
  from the library's README (the page GitHub Pages built), with every
  section keeping its old `#fragment`, and a 404 page served with a 404
  status.
- Redirects (`_redirects`) for the files the GitHub Pages build
  published from the library repository (`/src/*`, `/assets/*`,
  `/LICENSE*`, `/COPYRIGHT`, `/Makefile`, `/package.json`) to the same
  files on GitHub, and `/README.md` to the guide.
- Hosting on Cloudflare Workers static assets: `maccfg-preview` on
  workers.dev for feature branches and `maccfg` on `maccfg.com/*` from
  `main`, held back until `MACCFG_APEX_CUTOVER` is `true`.
- Build checks: colour-token contrast, ssg's quality gate and audit,
  fragment and SRI checks, and canonical URL checks; CodeQL and
  Dependabot for the workflows' actions.

### Fixed

- The banner image moves from kura.pro, which now redirects elsewhere,
  to cloudcdn.pro.
- The licence is stated as Apache-2.0 OR MIT, as the library ships it,
  and the repository tree lists the scripts that exist.

## [0.0.1]

### Added

- The repository: README, licences and VERSION.
