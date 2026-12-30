import sys
from collections import Counter

quiet = "-q" in sys.argv
paths = [l.strip("- \n") for l in open(sys.argv[-1]) if l.strip().startswith("- ")]
counts = Counter()
for p in paths:
    raw = open(p, "rb").read(4096)
    enc = "utf-8" if raw.startswith(b"\xef\xbb\xbf") or raw.decode("utf-8", "ignore") else "latin-1"
    counts[enc] += 1
if not quiet:
    for k, v in counts.items(): print(f"{k}: {v}")