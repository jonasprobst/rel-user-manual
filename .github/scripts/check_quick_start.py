#!/usr/bin/env python3
"""Fail if a Quick Start is longer than MAX_WORDS words (code blocks excluded)."""
import glob
import os
import re
import sys

MAX_WORDS = 900
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

failed = False
for path in sorted(glob.glob(os.path.join(ROOT, "*", "quick-start.md"))):
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    words = len(re.findall(r"[\w'’-]+", text))
    rel = os.path.relpath(path, ROOT)
    status = "ok" if words <= MAX_WORDS else "TOO LONG"
    print(f"{rel}: {words} words ({status}, limit {MAX_WORDS})")
    failed |= words > MAX_WORDS
sys.exit(1 if failed else 0)
