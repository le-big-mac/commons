"""List every \\lean{...} argument in the paper's sources that ends in .lean or names a folder (ends in /),
and say for each whether the file is in the clone of the public site's library folder."""
import re, sys, os, glob
src, lib = sys.argv[1], sys.argv[2]
names = {}
for path in sorted(glob.glob(os.path.join(src, '*.tex')) + glob.glob(os.path.join(src, '*.txt'))):
    s = open(path, encoding='utf-8').read()
    for m in re.finditer(r'\\lean\{([^{}]*)\}', s):
        a = m.group(1).replace('\\_', '_').replace('\\allowbreak', '').replace('\\-', '').strip()
        names.setdefault(a, set()).add(os.path.basename(path))
files = sorted(a for a in names if a.endswith('.lean'))
others = sorted(a for a in names if not a.endswith('.lean') and ('/' in a))
print(len(files), "different names ending in .lean;", len(names), "different \\lean arguments in all")
missing = 0
for a in files:
    cands = [os.path.join(lib, a)]
    ok = any(os.path.isfile(c) for c in cands)
    if not ok:
        # a bare file name: look for it anywhere in the library
        hits = glob.glob(os.path.join(lib, '**', os.path.basename(a)), recursive=True) if '/' not in a else []
        ok = bool(hits)
        note = ("(bare name; found as " + ", ".join(os.path.relpath(h, lib) for h in hits) + ")") if hits else ""
    else:
        note = ""
    if not ok: missing += 1
    print(("  in clone   " if ok else "  MISSING    ") + a + "   [" + ", ".join(sorted(names[a])) + "] " + note)
print("missing:", missing)
print("arguments with a slash that are not .lean files:", others)
