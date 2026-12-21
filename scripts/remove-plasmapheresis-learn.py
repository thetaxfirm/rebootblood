#!/usr/bin/env python3
"""One-shot deterministic edit for client/src/lib/learn.ts (too large for the
GitHub connector's per-call cap, so it is edited on GitHub by the edit-learn
Actions workflow running this script).

Current edit: update pricing copy — single sessions now start at $1,250.
Replaces 'start around $1,000' with 'start around $1,250' (2 occurrences).
Idempotent: exits 0 without writing if the file already matches AFTER_SHA.
"""
import hashlib
import pathlib
import sys

PATH = pathlib.Path("client/src/lib/learn.ts")
BEFORE_SHA = "4b8cffd0c9d75cdfbd1b311753e9661ddb278ab11e4e8d28d06314c2c25bb6c8"
AFTER_SHA = "f944a9b76bcd320bb98ee26fc1cc713aa61354eb50ff8931f4166a070dd23215"
OLD = "start around $1,000"
NEW = "start around $1,250"
EXPECTED_COUNT = 2

data = PATH.read_text(encoding="utf-8")
sha = hashlib.sha256(data.encode("utf-8")).hexdigest()
if sha == AFTER_SHA:
    print("learn.ts already updated; nothing to do")
    sys.exit(0)
if sha != BEFORE_SHA:
    print(f"unexpected learn.ts sha256 {sha}; refusing to edit")
    sys.exit(1)
count = data.count(OLD)
if count != EXPECTED_COUNT:
    print(f"expected {EXPECTED_COUNT} occurrences of {OLD!r}, found {count}")
    sys.exit(1)
out = data.replace(OLD, NEW)
if hashlib.sha256(out.encode("utf-8")).hexdigest() != AFTER_SHA:
    print("post-edit sha mismatch; refusing to write")
    sys.exit(1)
PATH.write_text(out, encoding="utf-8")
print("updated learn.ts pricing copy")
