---
title: "Mac M-Series Software Development Setup Guide | maccfg"
description: "Set up an Apple Silicon Mac for software development: Homebrew, casks, fonts, formulae, Quick Look plugins, App Store apps and macOS defaults."
keywords: "maccfg, mac setup, apple silicon, m-series, homebrew, macos defaults, development setup"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "index"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://maccfg.com/"
permalink: "https://maccfg.com/"
name: "maccfg"
short_name: "maccfg"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "maccfg"
headline: "Mac M-Series Software Development Setup Guide"
subtitle: "Shell scripts and steps that get an Apple Silicon Mac ready for software development: Homebrew, the tools and apps it installs, and macOS preferences."
banner_alt: "A silver MacBook Pro with an Apple M-Series chip, seen from behind"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
---
<h2 id="table-of-contents">Table of contents</h2>

<nav class="toc" aria-labelledby="table-of-contents">

- [What's inside?](#whats-inside)
- [Mac M-Series at a glance](#mac-m-series-at-a-glance)
- [Repository contents](#repository-contents)
- [Setting up your Mac](#setting-up-your-mac)
- [Kickstart your development setup](#kickstart-your-development-setup)
  - [1. Initial steps](#1-initial-steps)
  - [2. Install macOS preferences](#2-install-macos-preferences)
  - [3. Add Homebrew to your PATH](#3-add-homebrew-to-your-path)
  - [4. Add Homebrew to your .zshrc file](#4-add-homebrew-to-your-zshrc-file)
- [Enhancing your Mac with Homebrew configurations](#enhancing-your-mac-with-homebrew-configurations)
  - [1. GUI applications with Homebrew Casks](#1-gui-applications-with-homebrew-casks)
  - [2. Font management with Caskroom Fonts](#2-font-management-with-caskroom-fonts)
  - [3. Browse packages with Homebrew Formulae](#3-browse-packages-with-homebrew-formulae)
  - [4. Enhanced file preview with Homebrew QLPlugins](#4-enhanced-file-preview-with-homebrew-qlplugins)
- [Customizing your macOS experience](#customizing-your-macos-experience)
  - [1. Setting macOS defaults](#1-setting-macos-defaults)
  - [2. Discover App Store software](#2-discover-app-store-treasures)
- [Versioning and updates](#versioning--updates)
- [How to contribute](#how-to-contribute)
- [Community and values](#community--values)
- [Licensing](#licensing)
- [Credits](#shoutouts--credits)

</nav>

<h2 id="whats-inside">What's inside?</h2>

- Essential tool installations: Homebrew, the Xcode Command Line Tools,
  and more.
- Terminal and shell configuration.
- Software and Quick Look plugins for development work.
- macOS preferences that tune the system for productivity.

<h2 id="mac-m-series-at-a-glance">Mac M-Series at a glance</h2>

Apple moved its Mac computers from Intel processors to its own Apple
Silicon chips in late 2020, starting the Mac M-Series. This guide and its
scripts target those Macs.

<h2 id="repository-contents">Repository contents</h2>

The [maccfg repository](https://github.com/sebastienrousseau/maccfg) holds
the scripts this guide runs. Download a
[release](https://github.com/sebastienrousseau/maccfg/releases) or clone the
repository, then run the commands below from its top-level folder.

```shell
git clone https://github.com/sebastienrousseau/maccfg.git
cd maccfg
```

```text
src
├── homebrew
│   ├── homebrew-casks.sh
│   ├── homebrew-fonts.sh
│   ├── homebrew-formulae.sh
│   └── homebrew-qlplugins.sh
└── macOS
    ├── macOS-appstore.sh
    ├── macOS-defaults.sh
    └── macOS-setup.sh
```

<h2 id="setting-up-your-mac">Setting up your Mac</h2>

Before the development setup, make sure your Mac itself is set up: follow
[Apple's guide to setting up a MacBook Pro](https://support.apple.com/en-gb/guide/macbook-pro/apd831707cb3/mac).

<h2 id="kickstart-your-development-setup">Kickstart your development setup</h2>

Once your Mac is set up, install the essential tools for software
development.

<h3 id="1-initial-steps">1. Initial steps</h3>

- **Open Terminal**: from Launchpad, or in `/Applications/Utilities`.
- **Install the Xcode Command Line Tools**: run `xcode-select --install`.
- **Install Rosetta 2**: run
  `/usr/sbin/softwareupdate --install-rosetta --agree-to-license`.

<h3 id="2-install-macos-preferences">2. Install macOS preferences</h3>

In Terminal, run:

```shell
chmod +x ./src/macOS/macOS-setup.sh && sh ./src/macOS/macOS-setup.sh
```

The script installs or updates:

- **Homebrew**, the package manager for macOS (and Linux); when Homebrew is
  already there, it runs `brew update`, `brew upgrade` and `brew cleanup`;
- the **Xcode Command Line Tools**;
- the **`locate` command**, to find files by name.

It then downloads iTerm2 profiles and opens iTerm.

<h3 id="3-add-homebrew-to-your-path">3. Add Homebrew to your PATH</h3>

Add Homebrew to your `PATH` environment variable. In Terminal, run:

```shell
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
eval "$(/opt/homebrew/bin/brew shellenv)"
```

Then restart Terminal.

<h3 id="4-add-homebrew-to-your-zshrc-file">4. Add Homebrew to your .zshrc file</h3>

Edit your `.zshrc` file and add these lines at the bottom:

```shell
export PATH=/opt/homebrew/bin:$PATH
export PATH=/opt/homebrew/sbin:$PATH
```

<h2 id="enhancing-your-mac-with-homebrew-configurations">Enhancing your Mac with Homebrew configurations</h2>

Each script below installs a curated list with Homebrew.

<h3 id="1-gui-applications-with-homebrew-casks">1. GUI applications with Homebrew Casks</h3>

Homebrew Cask installs and manages macOS applications with a graphical
interface, such as Google Chrome and Visual Studio Code. To install the
list:

```shell
chmod +x ./src/homebrew/homebrew-casks.sh && sh ./src/homebrew/homebrew-casks.sh
```

<h3 id="2-font-management-with-caskroom-fonts">2. Font management with Caskroom Fonts</h3>

Fonts install from Terminal as Homebrew casks, so you can search for,
install and remove them like any other cask. To install a selection of
fonts:

```shell
chmod +x ./src/homebrew/homebrew-fonts.sh && sh ./src/homebrew/homebrew-fonts.sh
```

<h3 id="3-browse-packages-with-homebrew-formulae">3. Browse packages with Homebrew Formulae</h3>

[Homebrew Formulae](https://formulae.brew.sh/) is the package browser for
Homebrew, on macOS and Linux. To install the list of command-line packages:

```shell
chmod +x ./src/homebrew/homebrew-formulae.sh && sh ./src/homebrew/homebrew-formulae.sh
```

<h3 id="4-enhanced-file-preview-with-homebrew-qlplugins">4. Enhanced file preview with Homebrew QLPlugins</h3>

Quick Look previews almost any file without opening it: select the file in
Finder and press the space bar. Quick Look plugins add file types.

List the plugins you have now:

```shell
qlmanage -m plugins
```

Install a list of Quick Look plugins for developers:

```shell
chmod +x ./src/homebrew/homebrew-qlplugins.sh && sh ./src/homebrew/homebrew-qlplugins.sh
```

<h2 id="customizing-your-macos-experience">Customizing your macOS experience</h2>

Tailor your Mac's settings and preferences, step by step.

<h3 id="1-setting-macos-defaults">1. Setting macOS defaults</h3>

The macOS `defaults` tool reads and writes the preferences system that
macOS and many apps use for their settings. To apply the maccfg defaults,
run:

```shell
chmod +x ./src/macOS/macOS-defaults.sh && sh ./src/macOS/macOS-defaults.sh
```

<h3 id="2-discover-app-store-treasures">2. Discover App Store software</h3>

A list of Mac App Store software, installed with `mas`, the Mac App
Store's command-line interface (the script installs `mas` first if it is
missing):

```shell
chmod +x ./src/macOS/macOS-appstore.sh && sh ./src/macOS/macOS-appstore.sh
```

<h2 id="versioning--updates">Versioning and updates</h2>

Each release and its changes are listed on
[GitHub Releases](https://github.com/sebastienrousseau/maccfg/releases).

<h2 id="how-to-contribute">How to contribute</h2>

Contributions are welcome: start with the
[contributing guidelines](https://github.com/sebastienrousseau/maccfg/blob/main/.github/CONTRIBUTING.md).

<h2 id="community--values">Community and values</h2>

maccfg values diversity and inclusion. Please read the
[code of conduct](https://github.com/sebastienrousseau/maccfg/blob/main/.github/CODE-OF-CONDUCT.md).

<h2 id="licensing">Licensing</h2>

maccfg is dual-licensed under either the
[Apache License, Version 2.0](https://github.com/sebastienrousseau/maccfg/blob/main/LICENSE-APACHE)
or the [MIT License](https://github.com/sebastienrousseau/maccfg/blob/main/LICENSE-MIT),
at your option.

<h2 id="shoutouts--credits">Credits</h2>

maccfg is made by [Sebastien Rousseau](https://sebastienrousseau.com/) and
its [contributors](https://github.com/sebastienrousseau/maccfg/graphs/contributors),
in London.
