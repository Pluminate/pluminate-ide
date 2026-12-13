#!/usr/bin/env python3
"""
Reproducible full-process-tree RSS memory benchmark for Pluminate (macOS & Linux).

Usage:
  python3 benchmarks/measure_memory.py \
    --bin /Applications/Pluminate.app/Contents/MacOS/pluminate \
    --projects /path/to/repo1 /path/to/repo2 /path/to/repo3 /path/to/repo4
"""

import argparse
import os
import platform
import subprocess
import sys
import time


def process_tree_rss(root_pid: int):
    """Return (total_mb, [(pid, mb, comm), ...]) for root_pid and all descendants."""
    out = subprocess.check_output(["ps", "-eo", "pid=,ppid=,rss=,comm="], text=True)
    procs = {}
    children = {}
    for line in out.splitlines():
        parts = line.split(None, 3)
        if len(parts) == 4:
            pid, ppid, rss_kb, comm = int(parts[0]), int(parts[1]), int(parts[2]), parts[3]
            procs[pid] = (rss_kb, comm)
            children.setdefault(ppid, []).append(pid)

    stack = [root_pid]
    seen = set()
    rows = []
    total_kb = 0
    while stack:
        cur = stack.pop()
        if cur in seen:
            continue
        seen.add(cur)
        if cur in procs:
            rss_kb, comm = procs[cur]
            total_kb += rss_kb
            rows.append((cur, rss_kb / 1024.0, comm))
        stack.extend(children.get(cur, []))

    return total_kb / 1024.0, rows


def measure(bin_path: str, projects: list[str], settle_seconds: float, verbose: bool) -> float:
    proc = subprocess.Popen(
        [bin_path] + projects,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        time.sleep(settle_seconds)
        total_mb, rows = process_tree_rss(proc.pid)
        if verbose:
            for pid, mb, comm in rows:
                print(f"    pid={pid:<6} {mb:6.1f} MB  {comm}")
        return total_mb
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


def main():
    parser = argparse.ArgumentParser(description="Measure Pluminate multi-project RSS memory.")
    parser.add_argument(
        "--bin",
        default="/Applications/Pluminate.app/Contents/MacOS/pluminate",
        help="Path to the pluminate executable",
    )
    parser.add_argument(
        "--projects",
        nargs="+",
        required=True,
        help="One or more project directories to open",
    )
    parser.add_argument(
        "--settle",
        type=float,
        default=3.0,
        help="Seconds to wait after launch before sampling RSS (default: 3.0)",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Print per-process RSS breakdown",
    )
    args = parser.parse_args()

    if not os.path.exists(args.bin):
        sys.exit(f"Error: binary not found at {args.bin}")

    for p in args.projects:
        if not os.path.isdir(p):
            sys.exit(f"Error: project directory not found: {p}")

    print(f"System: {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Binary: {args.bin}")
    print(f"Settle: {args.settle:.1f}s\n")

    results = []
    counts = sorted({1, len(args.projects)})
    for count in counts:
        subset = args.projects[:count]
        label = f"{count} project" if count == 1 else f"{count} projects simultaneously"
        print(f"Measuring {label}...")
        total_mb = measure(args.bin, subset, args.settle, args.verbose)
        results.append((count, label, total_mb))

    print("\n| Scenario | Total RSS (Full Process Tree) | Delta vs. 1 Project |")
    print("|---|---:|---:|")
    base = results[0][2]
    for count, label, mb in results:
        delta = "—" if count == 1 else f"+{mb - base:.1f} MB (+{(mb - base) / (count - 1):.1f} MB/project)"
        print(f"| {label} | {mb:.1f} MB | {delta} |")


if __name__ == "__main__":
    main()
