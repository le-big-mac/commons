# Referee: every quoted block (lines that begin with "> ") and every phrase between curly quotation marks of the
# J18 text, held against the files (line breaks taken out).  Prints, for each, the files in which it stands.
# Also: every sum, product and equal fraction of the J18 text formed again.
import re, sys, json
from fractions import Fraction
ROOT = "/home/agent3/lean/lift-check/even/"
TEXT = ROOT + "roundj/j18/result.as-at-second-look.md"
OLD = ROOT + "roundj/j18/result.as-returned.md"
FILES = {
    "T18": "round19/t18/result.final.md", "T18@2": "round19/t18/result.as-at-second-look.md", "T18@0": "round19/t18/result.as-returned.md",
    "R14a": "rows18/r14a/result.final.md", "R14a@2": "rows18/r14a/result.as-at-second-look.md",
    "R10": "rows18/r10/result.final.md", "R10@2": "rows18/r10/result.as-at-second-look.md",
    "R8": "rows18/r8/result.final.md", "R8@2": "rows18/r8/result.as-at-second-look.md",
    "T12": "twelve/t12/result.final.md", "T13": "twelve/t13/result.final.md", "T14": "fifteen/t14/result.final.md",
    "T15": "fifteen/t15/result.final.md", "T16": "seventeen/t16/result.final.md", "T17": "seventeen/t17/result.final.md",
    "N1": "nine/n1/result.final.md", "Q3": "quarter/three/result.md", "S17-1": "quarter/one/result.md",
    "briefJ": "roundj/brief-j-COMMON.md", "brief19": "round19/brief-nineteen-COMMON.md", "briefrows18": "rows18/brief-rows18-COMMON.md",
    "note35": "roundj/referee-j18b/note35-ref.txt", "N2": "nine/n2/result.final.md", "t18b2": "round19/report-referee-t18b-2.md", "t18c": "round19/report-referee-t18c.md", "j18a": "roundj/report-referee-j18a.md",
}
flat = {}
for k, p in FILES.items():
    try:
        flat[k] = " ".join(open(ROOT + p, encoding="utf-8").read().split())
    except FileNotFoundError:
        print("NOT THERE:", k, p)
lines = open(TEXT, encoding="utf-8").read().split("\n")
old = " ".join(open(OLD, encoding="utf-8").read().split())

# parts of the text by line number (1-based), for the report
def part_of(ln):
    heads = [(1, "title/first sentence"), (5, "part 0"), (46, "part 1"), (176, "part 2"), (316, "part 3"), (457, "part 4"), (575, "part 5"), (598, "part 6"), (606, "part 7")]
    name = None
    for a, nm in heads:
        if ln >= a:
            name = nm
    return name

mode = sys.argv[1]
if mode == "blocks":
    nb = 0; bad = 0
    for i, l in enumerate(lines, 1):
        if l.startswith("> "):
            nb += 1
            b = " ".join(l[2:].split())
            if b in old: continue
            where = [k for k in flat if b in flat[k]]
            if not where:
                bad += 1
                # longest prefix that stands in a final text
                best = (0, None)
                for k in ("T18", "R14a", "R10", "R8"):
                    lo, hi = 0, len(b)
                    while lo < hi:
                        mid = (lo + hi + 1) // 2
                        if b[:mid] in flat[k]: lo = mid
                        else: hi = mid - 1
                    if lo > best[0]: best = (lo, k)
                print("BLOCK line %d (%s) %d chars: IN NO FILE; longest prefix %d in %s; then: %r" % (i, part_of(i), len(b), best[0], best[1], b[best[0]:best[0] + 80]))
            else:
                print("BLOCK line %d (%s) %d chars: %r ... in: %s" % (i, part_of(i), len(b), b[:70], ", ".join(where)))
    print("RESULT refquotes blocks: %d quoted blocks; %d in no file" % (nb, bad))
elif mode == "phrases":
    npz = 0; bad = 0
    out = []
    for i, l in enumerate(lines, 1):
        if l.startswith("> ") or l.startswith("```"):
            continue
        for mo in re.finditer(r"“([^”]*)”", l):
            npz += 1
            p = " ".join(mo.group(1).split())
            if ("“" + p + "”") in old: continue
            where = [k for k in flat if p in flat[k]]
            if not where: bad += 1
            ctx = l[max(0, mo.start() - 90):mo.start()]
            out.append((i, part_of(i), p, where, ctx))
            print("PHRASE line %d (%s): …%s “%s” | in: %s" % (i, part_of(i), ctx[-70:], p, ", ".join(where) if where else "NO FILE"))
    print("RESULT refquotes phrases: %d phrases between curly marks outside blocks; %d in no file" % (npz, bad))
elif mode == "sums":
    # every a (+|−|·) b ... = c of the text, and equal fractions
    tok = r"\d+(?:\^\d+)?"
    pat = re.compile(r"(?<![\d/^_.,])(%s(?: ?[+−·] ?%s)+) = (%s(?: ?[+−·] ?%s)*)(?![\d/^])" % (tok, tok, tok, tok))
    def val(expr):
        expr = expr.replace(" ", "")
        total = 0
        # split on + and − keeping the sign
        terms = re.findall(r"[+−]?[^+−]+", expr)
        for t in terms:
            sign = -1 if t.startswith("−") else 1
            t = t.lstrip("+−")
            prod = 1
            for f in t.split("·"):
                if "^" in f:
                    a, b = f.split("^"); prod *= int(a) ** int(b)
                else:
                    prod *= int(f)
            total += sign * prod
        return total
    n = 0; wrong = 0; seen = {}
    for i, l in enumerate(lines, 1):
        for mo in pat.finditer(l):
            n += 1
            lhs, rhs = val(mo.group(1)), val(mo.group(2))
            ok = (lhs == rhs)
            wrong += (not ok)
            key = mo.group(0)
            seen.setdefault(key, []).append(i)
            if not ok:
                print("SUM DIFFERENT line %d: %s (left %d, right %d) ctx: %r" % (i, mo.group(0), lhs, rhs, l[max(0, mo.start() - 60):mo.end() + 30]))
    fr = re.compile(r"(?<![\d^])(\d+)/(\d+) = (\d+)/(\d+)(?!\d)")
    nf = 0
    for i, l in enumerate(lines, 1):
        for mo in fr.finditer(l):
            nf += 1
            a, b, c, d = map(int, mo.groups())
            ok = Fraction(a, b) == Fraction(c, d)
            wrong += (not ok)
            seen.setdefault(mo.group(0), []).append(i)
            if not ok: print("FRACTION DIFFERENT line %d: %s" % (i, mo.group(0)))
    for k, v in seen.items():
        print("   %s   (lines %s)" % (k, ", ".join(map(str, sorted(set(v))))))
    print("RESULT refquotes sums: %d sums and products (%d distinct with the fractions) and %d equal fractions formed again; different: %d" % (n, len(seen), nf, wrong))
