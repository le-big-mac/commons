# usage: rn_find.py FILE REGEX [before] [after] [max]   -- prints matches with context (characters), with line numbers
import sys, re
path, pat = sys.argv[1], sys.argv[2]
before = int(sys.argv[3]) if len(sys.argv) > 3 else 200
after = int(sys.argv[4]) if len(sys.argv) > 4 else 400
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 6
text = open(path, encoding="utf-8").read()
n = 0
for m in re.finditer(pat, text):
    line = text.count("\n", 0, m.start()) + 1
    a = max(0, m.start() - before)
    b = min(len(text), m.end() + after)
    print("[line %d] ...%s<<%s>>%s..." % (line, text[a:m.start()].replace("\n", " ¶ "), m.group(0), text[m.end():b].replace("\n", " ¶ ")))
    print()
    n += 1
    if n >= mx:
        break
print("matches shown:", n, "of", len(re.findall(pat, text)))
