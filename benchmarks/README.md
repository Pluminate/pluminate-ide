# Pluminate Benchmarks

Transparent, reproducible memory and package-size benchmarks for **Pluminate**.

We measure **total process-tree RSS** (the main IDE process plus every child process it spawns—including the integrated terminal and Qt WebEngine helpers) so nothing is hidden.

---

## Test Environment

- **Machine:** Apple M1 Pro, 32 GB Unified Memory
- **OS:** macOS (Apple Silicon)
- **Pluminate build:** `Pluminate.app` (v0.2.0, `arm64`)
- **Methodology:** Launch Pluminate from the command line with 1 project vs. 4 projects simultaneously, wait 3 seconds for the UI and project trees to settle, and sum `ps` RSS across the entire process tree.

---

## Results

![Pluminate vs Android Studio Memory Usage](memory-comparison.svg)

### 1. Side-by-Side Activity Monitor Snapshot (Active Session)

Captured on the same **Apple M1 Pro (32 GB RAM, macOS)** machine from macOS Activity Monitor:

| IDE Process | Memory | Notes |
|---|---:|---|
| **Pluminate** (IDE process) | **418.3 MB** | Native Rust + Qt 6 process |
| **Android Studio** (1 project, IDE process) | **2.57 GB** | Main JVM IDE process (~6.3× Pluminate) |

> **Transparency note on LSPs & build daemons:** Shared Gradle daemons (`java`) are excluded from both sides. When you opt in to Gradle/Kotlin LSP navigation in Pluminate, Pluminate launches JetBrains' `intellij-server` on demand (~1.4–1.6 GB)—it is off by default so you only pay that memory cost on projects where you explicitly enable it.

### 2. Multi-Project Memory Scaling (Full Process Tree)

| Scenario | Total RSS (Full Process Tree) | Delta vs. 1 Project | Extra RAM / Project |
|---|---:|---:|---:|
| **1 project open** (monorepo) | **538.3 MB** | — | — |
| **4 projects open simultaneously** | **630.7 MB** | **+92.4 MB** | **~30.8 MB** |

#### Per-process breakdown (1 project open)

| Process | RSS |
|---|---:|
| `pluminate` (main Rust + Qt 6 process) | 357.9 MB |
| `QtWebEngineProcess` (×2, built-in preview/browser) | 167.6 MB |
| Integrated terminal (`zsh`) | 9.9 MB |
| **Total** | **535.4 MB** |

> **Why this matters:** Opening additional repositories in Pluminate does not spin up a new JVM or Electron renderer per window. Going from 1 project to 4 simultaneous projects added less than 100 MB total.

---

### 3. Download Sizes (v0.2.0)

| Platform | Package | Size |
|---|---|---:|
| Linux (arm64) | `pluminate_arm64.deb` | 21.9 MB |
| Linux (amd64) | `pluminate_amd64.deb` | 22.5 MB |
| Windows (x64 Installer) | `Pluminate-x64-setup.exe` | 96.3 MB |
| Windows (x64 ZIP) | `Pluminate-x64.zip` | 137.3 MB |
| macOS (Apple Silicon DMG) | `Pluminate-arm64.dmg` | 155.2 MB |

---

## Reproduce on Your Own Machine

Run [`measure_memory.py`](measure_memory.py) against your own repositories (zero external dependencies, Python 3 standard library only):

```bash
# Measure Pluminate with 1 project vs. 4 projects
python3 benchmarks/measure_memory.py \
  --bin /Applications/Pluminate.app/Contents/MacOS/pluminate \
  --projects /path/to/repo1 /path/to/repo2 /path/to/repo3 /path/to/repo4
```

On Linux, pass `--bin /usr/bin/pluminate` (or wherever `pluminate` is installed).

If you run a side-by-side comparison against Android Studio, IntelliJ IDEA, or VS Code on your own repositories, feel free to share your numbers and hardware specs in [Discussions](https://github.com/Pluminate/pluminate-ide/discussions)!
