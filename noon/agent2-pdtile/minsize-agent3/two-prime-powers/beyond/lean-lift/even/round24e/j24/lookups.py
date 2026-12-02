# lookups.py LISTFILE -- many searches in one run (line breaks taken out): each line of LISTFILE is
#   path<TAB>regex<TAB>before<TAB>after<TAB>max
# Reads only.  Paths are under /home/agent3/lean/lift-check/even/ unless they begin with a slash.
import re
import sys
EVEN = "/home/agent3/lean/lift-check/even/"
cache = {}
for ln in open(sys.argv[1], encoding="utf-8"):
    ln = ln.rstrip("\n")
    if not ln or ln.startswith("#"):
        continue
    path, pat, before, after, mx = ln.split("\t")
    full = path if path.startswith("/") else EVEN + path
    if full not in cache:
        cache[full] = re.sub(r"\s+", " ", open(full, encoding="utf-8").read())
    s = cache[full]
    hits = list(re.finditer(pat, s))
    print(f"### {path} :: {pat} :: {len(hits)} match(es)")
    for m in hits[:int(mx)]:
        print("   ..." + s[max(0, m.start() - int(before)):m.end() + int(after)] + "...")
