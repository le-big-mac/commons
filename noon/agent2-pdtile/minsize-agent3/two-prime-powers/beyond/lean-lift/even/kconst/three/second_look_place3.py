"""Replacement 3 of the referee's second look, in section 6 ONLY, word for word; and the paragraph "After the
referee's second look" at the end of section 10 replaced by the text of a file (the paragraph brought up to date).

The old sentence must stand exactly twice in result.md (a line break of the wrapped text read as a space): once in
section 6 (replaced) and once in section 10 (the quotation of the first round's new wording, kept as it is).
The paragraph must begin exactly once, in section 10, and run to the end of the file.  Nothing else is touched.
usage: second_look_place3.py check | apply PARAGRAPH_FILE
"""
import sys, re, hashlib

P = '/home/agent3/lean/lift-check/even/kconst/three/result.md'
OLD = ("Neither reached a value above the table's; the second has a term at 45, which no decoration of the table has, "
       "with less at 15 and less in all.")
NEW = ("Neither reached a value above the table's largest; the second has a term at 45 (1/2048), which no decoration of "
       "the table has, with 1/1024 at 15 in place of 1/512, and its K_same, 1.176161, is below the first climb's and "
       "below every row of the table but the first.")
HEAD = "**After the referee's second look**"


def pattern(text):
    return re.compile(r'\s+'.join(re.escape(w) for w in text.split(' ')))


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


def line_of(s, pos):
    return s.count('\n', 0, pos) + 1


s = open(P).read()
print("sha256 before:", sha(s))
i6 = s.index("\n## 6. "); i7 = s.index("\n## 7. "); i10 = s.index("\n## 10. ")
assert s.count("\n## 6. ") == 1 and s.count("\n## 7. ") == 1 and s.count("\n## 10. ") == 1 and i6 < i7 < i10
ms = list(pattern(OLD).finditer(s))
in6 = [m for m in ms if i6 < m.start() < i7]
in10 = [m for m in ms if m.start() > i10]
print(f"old sentence: {len(ms)} occurrences; in section 6: {[line_of(s, m.start()) for m in in6]}; "
      f"in section 10: {[line_of(s, m.start()) for m in in10]}")
print(f"new sentence: {len(list(pattern(NEW).finditer(s)))} occurrences")
h = s.count(HEAD); ih = s.find(HEAD)
print(f"paragraph head: {h} occurrence(s), at line {line_of(s, ih) if h else None}; lines after it to the end of the file: "
      f"{s.count(chr(10), ih) if h else None}")
ok = len(ms) == 2 and len(in6) == 1 and len(in10) == 1 and h == 1 and ih > i10 and '\n\n' not in s[ih:]
print("conditions met:", ok)
if sys.argv[1] == 'apply':
    if not ok:
        print("NOT APPLIED")
        sys.exit(1)
    par = open(sys.argv[2]).read()
    assert par.startswith(HEAD) and par.endswith('\n') and '\n\n' not in par
    assert not pattern(OLD).search(par) and not pattern(NEW).search(par)
    m = in6[0]
    quote_before = in10[0].group(0)
    t = s[:m.start()] + NEW + s[m.end():]
    jh = t.find(HEAD)
    t = t[:jh] + par
    open(P, 'w').write(t)
    ms2 = list(pattern(OLD).finditer(t)); ns2 = list(pattern(NEW).finditer(t))
    j6 = t.index("\n## 6. "); j7 = t.index("\n## 7. "); j10 = t.index("\n## 10. ")
    print(f"applied: section 6 sentence replaced (was at line {line_of(s, m.start())}); paragraph replaced "
          f"({len(s[ih:].split())} words before, {len(par.split())} after)")
    print(f"after: old sentence {len(ms2)} occurrence(s), in section 10: {all(x.start() > j10 for x in ms2)}, "
          f"quotation unchanged: {ms2[0].group(0) == quote_before}; new sentence {len(ns2)} occurrence(s), "
          f"in section 6: {all(j6 < x.start() < j7 for x in ns2)}")
    print("sha256 after:", sha(t))
