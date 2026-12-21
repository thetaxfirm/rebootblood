# One-shot, idempotent edit: remove the plasmapheresis-tpe article and all
# plasmapheresis references from client/src/lib/learn.ts. The file is too
# large to push through the editing tools in use, so the edit ships as this
# deterministic script, run once by .github/workflows/edit-learn.yml.
# The result is verified against a known sha256 before anything is written.
import hashlib, sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "client/src/lib/learn.ts"
EXPECTED = "4b8cffd0c9d75cdfbd1b311753e9661ddb278ab11e4e8d28d06314c2c25bb6c8"

s = open(PATH, encoding="utf-8").read()

if hashlib.sha256(s.encode()).hexdigest() == EXPECTED:
    print("learn.ts already updated - nothing to do.")
    sys.exit(0)

start = s.index('  {\n    slug: "plasmapheresis-tpe"')
end = s.index('  {\n    slug: "eboo-comparison-guide"')
s = s[:start] + s[end:]

reps = [
    ('related: ["uvbi-ultraviolet-blood-irradiation", "eboo-comparison-guide", "plasmapheresis-tpe"],',
     'related: ["uvbi-ultraviolet-blood-irradiation", "eboo-comparison-guide"],'),
    ('related: ["ebo3-eboo-blood-therapy", "uvbi-ultraviolet-blood-irradiation", "plasmapheresis-tpe"],',
     'related: ["ebo3-eboo-blood-therapy", "uvbi-ultraviolet-blood-irradiation"],'),
    ('related: ["ebo3-eboo-blood-therapy", "plasmapheresis-tpe"],',
     'related: ["ebo3-eboo-blood-therapy"],'),
    (' Plasmapheresis is different again: it removes and replaces plasma rather than treating the blood in place.',
     ''),
]
for old, new in reps:
    assert old in s, "missing: " + old[:60]
    s = s.replace(old, new)

got = hashlib.sha256(s.encode()).hexdigest()
if got != EXPECTED:
    print("sha mismatch after edit: " + got)
    sys.exit(1)

open(PATH, "w", encoding="utf-8").write(s)
print("learn.ts updated and verified (" + got + ").")
