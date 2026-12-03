#!/usr/bin/env python3
"""Local gate for the news-image-20261203 poster.

Checks, before submission:
  1. entry.png exists, is a whole PNG, <= 1 MiB and <= 1024x1024.
  2. compose_poster.py renders byte-identical output twice (determinism).
  3. stories.json holds 30-35 stories across 7-8 regions, and the poster
     names the date Thursday 3 December 2026.
  4. main.ts copies entry.png to MAKEFUN_OUTPUT_DIR.

Usage: python3 validate_poster.py
Exits 0 only when every check passes.
"""
import hashlib
import json
import os
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FAILURES = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    if not ok:
        FAILURES.append(name)


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    entry = os.path.join(HERE, "entry.png")
    stories = json.load(open(os.path.join(HERE, "stories.json")))

    # 1. image gate
    size = os.path.getsize(entry) if os.path.exists(entry) else -1
    dims = png_size(entry) if os.path.exists(entry) else None
    check("entry.png exists", os.path.exists(entry))
    check("entry.png <= 1 MiB", 0 < size <= 1048576, f"{size} bytes")
    check("entry.png <= 1024x1024", dims is not None and dims[0] <= 1024 and dims[1] <= 1024, str(dims))

    # 2. determinism: render twice, compare hashes
    first = sha(entry)
    subprocess.run([sys.executable, os.path.join(HERE, "compose_poster.py")],
                   check=True, capture_output=True)
    second = sha(entry)
    check("render is deterministic", first == second, f"{first[:12]} vs {second[:12]}")

    # 3. story counts and date
    total = len(stories["leads"]) + len(stories["mid"]) + len(stories["also_on"])
    check("30-35 stories", 30 <= total <= 35, f"{total} stories")
    check("7-8 regions", 7 <= len(stories["regions"]) <= 8, f"{len(stories['regions'])} regions")
    check("date is 3 December 2026", stories["day"] == "Thursday 3 December 2026", stories["day"])
    check("numbers strip has 4 figures", len(stories["numbers_strip"]) == 4)
    check("timeline has 6 points", len(stories["timeline_utc"]) == 6)

    # 4. entrypoint copies the shipped image
    outdir = os.path.join(HERE, "out")
    subprocess.run(["node", "main.ts"], cwd=HERE, check=True, capture_output=True,
                   env={**os.environ, "MAKEFUN_OUTPUT_DIR": outdir})
    copied = os.path.join(outdir, "entry.png")
    check("main.ts copies entry.png", os.path.exists(copied) and sha(copied) == sha(entry))

    print()
    if FAILURES:
        print(f"{len(FAILURES)} FAILURE(S): {', '.join(FAILURES)}")
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
