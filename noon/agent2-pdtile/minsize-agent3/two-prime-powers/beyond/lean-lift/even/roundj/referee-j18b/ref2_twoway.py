# Referee j18b, second look: the three lemmas of T18's third referee, final text against the copy as at the
# second looks, by words in both directions (difflib); the head, the "Given" span and the rest told apart.
import re, difflib
ROOT = "/home/agent3/lean/lift-check/even/round19/t18/"
fin = " ".join(open(ROOT + "result.final.md", encoding="utf-8").read().split())
sec = " ".join(open(ROOT + "result.as-at-second-look.md", encoding="utf-8").read().split())
def stmt(t, head):
    i = t.index(head)
    j = min(x for x in (t.find(" **Lemma ", i + 10), t.find(" **Theorem ", i + 10), t.find(" **Corollary ", i + 10), t.find(" **Remark ", i + 10), t.find(" **The Rules", i + 10)) if x > 0)
    return t[i:j]
def parts(s):
    g = s.index("*Given:")
    # the closing single star of the Given span
    k = g + 7
    while True:
        k = s.index("*", k)
        if s[k:k + 2] == "**": k += 2; continue
        break
    return s[:g], s[g:k + 1], s[k + 1:]
for head in ("**Lemma L153 (the row (15,3)).", "**Lemma P106 (", "**Lemma P88 ("):
    a = stmt(sec, head); b = stmt(fin, head)
    print("=====", head, "| characters as at the second looks %d, final %d; the same: %s" % (len(a), len(b), a == b))
    for name, x, y in zip(("head", "'Given'", "statement after the 'Given'"), parts(a), parts(b)):
        wa, wb = x.split(), y.split()
        sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
        out = [(tag, " ".join(wa[i1:i2]), " ".join(wb[j1:j2])) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
        print("  -- %s: the same: %s; places that differ: %d" % (name, x == y, len(out)))
        for tag, o, n in out:
            print("       TAKEN OUT: %r" % o[:330] if o else "       TAKEN OUT: nothing")
            print("       PUT IN   : %r" % n[:330] if n else "       PUT IN   : nothing")
