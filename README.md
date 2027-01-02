# Pluminate IDE

**A lightweight native IDE for Android, Kotlin and backend projects, built in Rust and Qt 6 so you can keep multiple projects open at once without freezing your machine.**

- **Website & Downloads:** https://pluminate.com/download.html
- **Latest Release:** https://github.com/Pluminate/pluminate-ide/releases/latest
- **Benchmarks:** [benchmarks/README.md](benchmarks/README.md)
- **Bug Reports & Feature Requests:** [Issues](https://github.com/Pluminate/pluminate-ide/issues) · [Discussions](https://github.com/Pluminate/pluminate-ide/discussions)

---

## Screenshots

**Keep several projects open and search across them**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="screenshots/shot-projects-search-dark.webp">
  <img alt="Keep several projects open and search across them" src="screenshots/shot-projects-search-light.webp">
</picture>

**Kotlin completion with documentation**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="screenshots/detail-kotlin-completion-dark.webp">
  <img alt="Kotlin completion with documentation" src="screenshots/detail-kotlin-completion-light.webp">
</picture>

**Android Layout Inspector**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="screenshots/detail-android-layout-dark.webp">
  <img alt="Android Layout Inspector" src="screenshots/detail-android-layout-light.webp">
</picture>

**Outdated Gradle dependencies, with Update All**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="screenshots/shot-gradle-versions-dark.webp">
  <img alt="Outdated Gradle dependencies, with Update All" src="screenshots/shot-gradle-versions-light.webp">
</picture>

**Side-by-side Git diff**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="screenshots/detail-git-diff-dark.webp">
  <img alt="Side-by-side Git diff" src="screenshots/detail-git-diff-light.webp">
</picture>

---

## Why Pluminate?

Opening 3–5 repositories at once in JVM-based IDEs (Android Studio / IntelliJ) routinely consumes 8–20 GB of RAM and makes your laptop hang. Lightweight text editors stay fast, but drop the everyday IDE workflows you rely on.

Pluminate combines a **Rust core** (tree-sitter structural editing, fast search, snippet engine) with a **native Qt 6** desktop shell:

- **Multi-project workspace without the hang** — open multiple repositories side by side; adding 3 more projects only adds ~92 MB of RAM (~31 MB per project) in our [reproducible benchmark](benchmarks/README.md).
- **Works even when Gradle sync fails (or is off)** — Rust + Tree-sitter syntax highlighting, structural selection, postfix completion, code generation, and project-wide search work immediately on any repo, even offline or mid-refactor.
- **No AGP ↔ Android Studio version lock-in** — open and work across multiple repos on different Android Gradle Plugin (AGP) and Gradle versions in one IDE without juggling Stable, Beta, and Canary installs.
- **Android, Gradle & Flutter workflows** — Gradle navigation & sync, Build Variants, and outdated dependency checks in `gradle/libs.versions.toml` with `Alt+Enter` fixes and one-click **Update All**.
- **JetBrains-style fast coding (no AI needed)** — `Alt+Enter` quick fixes, postfix completion (`.if`, `.for`, `.nn`, `.return`), `Cmd+N` deterministic Generate menu, `Alt+Up`/`Alt+Down` expand/shrink selection, LSP auto-completion/auto-import, signature help, and atomic single-step `Cmd+Z` undo.
- **Built-in essentials** — integrated terminal, Git & GitHub tools, Markdown/Mermaid preview, and fast project-wide search.
- **AI commit messages (optional)** — uses your own AI CLI (`agy`, `claude`, `codex`, `opencode`) or your own Gemini API key.
- **Local-first** — no account required. Anonymous usage counts (totals only, no identifier) are on by default and can be switched off in Settings; crash reports are sent only if you opt in. See the [privacy policy](https://pluminate.com/privacy.html).

---

## Download (Pluminate Free)

Grab the latest direct download from [pluminate.com/download.html](https://pluminate.com/download.html) or directly from the [latest GitHub release](https://github.com/Pluminate/pluminate-ide/releases/latest):

<!-- downloads:start -->
| Platform | Asset | Size (v1.0.13) | Direct Link |
|---|---|---|---|
| **macOS** (Apple Silicon) | `Pluminate-arm64.dmg` | ~168 MB | [Download](https://github.com/Pluminate/pluminate-ide/releases/latest/download/Pluminate-arm64.dmg) |
| **macOS** (Intel) | `Pluminate-x86_64.dmg` | ~187 MB | [Download](https://github.com/Pluminate/pluminate-ide/releases/latest/download/Pluminate-x86_64.dmg) |
| **Windows** (x64 Installer) | `Pluminate-x64-setup.exe` | ~106 MB | [Download](https://github.com/Pluminate/pluminate-ide/releases/latest/download/Pluminate-x64-setup.exe) |
| **Windows** (x64 Portable ZIP) | `Pluminate-x64.zip` | ~147 MB | [Download](https://github.com/Pluminate/pluminate-ide/releases/latest/download/Pluminate-x64.zip) |
| **Linux** (Debian / Ubuntu, amd64) | `pluminate_amd64.deb` | ~28 MB | [Download](https://github.com/Pluminate/pluminate-ide/releases/latest/download/pluminate_amd64.deb) |
<!-- downloads:end -->

> macOS builds are signed and notarized by Apple and need macOS 26 or later.

### Homebrew (macOS)

```sh
brew install --cask pluminate/tap/pluminate
```

---

## Editions

| Edition | Distribution | What's Included |
|---|---|---|
| **Pluminate Free** | Direct download (macOS, Windows, Linux) | Full native IDE: Rust core, LSP, terminal, Git/GitHub, Android/Gradle/Flutter tools, `libs.versions.toml` version checks, fast search, no login required. |
| **Pluminate Lite** | Mac App Store (sandboxed) | Focused editor with syntax highlighting, fast search, and Markdown preview. |
| **Pluminate Pro** | Not yet available | AI add-ons: inline `Cmd+K` diffs, local (Ollama/MLX) and cloud ghost-text completion, Next-Edit Prediction. |

---

## Multi-Project Memory Snapshot

![Pluminate vs Android Studio Memory Usage](benchmarks/memory-comparison.svg)

Measured on **Apple M1 Pro (32 GB RAM, macOS)** via Activity Monitor and full process-tree RSS (including integrated shell + Qt WebEngine helpers):

| Scenario | Memory | Notes |
|---|---:|---|
| **Pluminate** (IDE process, Activity Monitor) | **418.3 MB** | Native Rust + Qt 6 |
| **Pluminate** (1 project, full process tree) | **538.3 MB** | Includes shell + QtWebEngine |
| **Pluminate** (4 projects simultaneously, full tree) | **630.7 MB** | **+30.8 MB per added project** |
| **Android Studio** (1 project, IDE process) | **2.57 GB** | ~6.3× Pluminate IDE process |

> **Transparency note:** Shared Gradle build daemons (`java`) are excluded from both sides. When you opt in to Gradle/Kotlin LSP navigation in Pluminate, JetBrains' `intellij-server` runs on demand (~1.4–1.6 GB) and stays off by default until enabled per project.

See [benchmarks/README.md](benchmarks/README.md) for the exact per-process breakdown and [benchmarks/measure_memory.py](benchmarks/measure_memory.py) to run the test on your own repositories.

---

## Links & Legal

- Website: https://pluminate.com
- Support: https://pluminate.com/support.html
- Privacy: https://pluminate.com/privacy.html
- Open-source notices: https://pluminate.com/notices.html

This repository hosts official Pluminate releases, reproducible benchmarks, and the public issue tracker. Pluminate is a product of Landoulsi Technologies FZE LLC.
