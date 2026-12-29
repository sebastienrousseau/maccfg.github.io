<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# maccfg.com

The website for [maccfg](https://github.com/sebastienrousseau/maccfg),
the Mac M-Series Software Development Setup Guide: shell scripts and
steps that get an Apple Silicon Mac ready for software development with
Homebrew, its casks, fonts, formulae and Quick Look plugins, and macOS
defaults.

## Build

The site is built with [ssg](https://github.com/sebastienrousseau/static-site-generator)
0.0.77, pinned in `mise.toml`, and Python 3.11 or newer for the build
scripts.

```shell
mise install
make build   # build into public/ and run every check
make serve   # build, then serve public/ on http://127.0.0.1:8000
```

`make build` fails on a page whose brand keys are stale, a colour
token under its WCAG floor, a failed ssg quality gate or audit, a dangling `#fragment`, an SRI mismatch or a
non-canonical URL.

## Layout

| Path | What it is |
| --- | --- |
| `_posts/` | The guide (`index.md`) and the 404 page |
| `brand.yml` | The site's name, links, images and labels, copied into every page's front matter by `make brand` |
| `_layouts/` | The anonymous Handbook theme, kept identical to `themes/handbook` in [ssg-themes](https://github.com/sebastienrousseau/ssg-themes.github.io) (`make theme-sync`) |
| `scripts/` | Post-build steps and checks |
| `_redirects` | Old URLs of the GitHub Pages build |
| `wrangler.jsonc`, `worker/` | Cloudflare Workers static assets |
| `docs/WEBSITE-RUNBOOK.md` | The site's runbook (WEBSITE-STANDARD part 2) |

## Deploy

`.github/workflows/deploy-cloudflare.yml` deploys `public/` to
`maccfg-site-preview` on workers.dev from `feat/**` branches and to `maccfg-site`
on `maccfg.com/*` from `main`. Production also needs the repository
variable `MACCFG_APEX_CUTOVER` set to `true`.

## License

Dual-licensed under either of [Apache License, Version 2.0](LICENSE-APACHE)
or [MIT](LICENSE-MIT), at your option.
