# Referee z20a: a helper that prints the context of phrases in named files (reading only).
import sys, re
width = int(sys.argv[1]); pats = sys.argv[2].split('|'); files = sys.argv[3:]
for f in files:
    s = open(f, encoding='utf-8').read()
    print("==", f)
    for p in pats:
        for mt in list(re.finditer(re.escape(p), s, flags=re.I))[:4]:
            a, b = max(0, mt.start() - width), min(len(s), mt.end() + width)
            print("   [%s] ...%s..." % (p, s[a:b].replace("\n", " ")))
