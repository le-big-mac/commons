# sec_ref.py -- second look: the quotations of the revised text from the coordinator's note (sections 35, 36, 41 ONLY) held
# against those sections, line breaks taken out; and the sentences of each section on the one line and on who read it.
import re, sys
NOTE = "/home/agent3/pq2/rule/beyond-up-sets.md"
J2 = "/home/agent3/lean/lift-check/even/round24e/j24/result.as-at-second-look.md"
def flat_s(s): return " ".join(s.split())
raw = open(NOTE, encoding="utf-8").read().split("\n")
heads = [(i, l) for i, l in enumerate(raw) if l.startswith("## ")]
sec = {}
for k, (i, l) in enumerate(heads):
    m = re.match(r"## (\d+)\. ", l)
    if m and m.group(1) in ("35", "36", "41"):
        end = heads[k + 1][0] if k + 1 < len(heads) else len(raw)
        sec[m.group(1)] = (l, flat_s(" ".join(raw[i:end])))
for k in ("35", "36", "41"):
    print(f"section {k}: head '{sec[k][0][:110]}'; {len(sec[k][1].split())} words")
j = open(J2, encoding="utf-8").read()
a = j.index("*What that takes that stands in no refereed text.*"); b = j.index("*Where the three values enter")
seg = j[a:b]
what = sys.argv[1]
if what == "quotes":
    # block quotations
    order = ["35", "36", "41"]
    bq = [flat_s(l[1:]) for l in seg.split("\n") if l.startswith(">")]
    assert len(bq) == 3, len(bq)
    for k, q in zip(order, bq):
        print(f"block quotation said to be of section {k}: {len(q.split())} words; whole there: {q in sec[k][1]}; in the two other sections: {[q in sec[o][1] for o in order if o != k]}")
        if q in sec[k][1]:
            p = sec[k][1].index(q)
            print(f"   BEFORE in the note: '...{sec[k][1][max(0,p-700):p]}'")
            print(f"   AFTER in the note: '{sec[k][1][p+len(q):p+len(q)+900]}...'")
    # the quotations in curly marks
    for q in re.findall(r"“(.*?)”", seg, flags=re.S):
        q = flat_s(q)
        where = [k for k in order if q in sec[k][1]]
        print(f"curly quotation, {len(q.split())} words, '{q[:70]}...': whole in section(s) {where}")
        for k in where:
            p = sec[k][1].index(q)
            print(f"   BEFORE: '...{sec[k][1][max(0,p-900):p]}'")
            print(f"   AFTER: '{sec[k][1][p+len(q):p+len(q)+700]}...'")
if what == "who":
    for k in ("35", "36", "41"):
        t = sec[k][1]
        print(f"=== section {k}")
        for m in re.finditer(r"[^.]*\b(one line|that line|my line|the line|refereed|briefed|fresh reader|fresh instance|reader of|readers|read by|nobody)\b[^.]*\.", t):
            s = m.group(0).strip()
            print("   - " + s[:900])
if what == "given":
    for k in ("35", "36", "41"):
        t = sec[k][1]
        hits = [m.start() for m in re.finditer(r"Given|It holds given|given the", t)]
        print(f"=== section {k}: hits of 'Given' / 'It holds given' / 'given the': {len(hits)}")
        last = -1000
        for p in hits:
            if p - last < 260: continue
            last = p
            print("   ..." + t[max(0, p-170): p+230] + "...")
        for w in ["fresh", "two readers", "words reader", "numbers reader", "reader of the numbers", "refereed"]:
            print(f"   count of '{w}': {t.count(w)}")
        for m in list(re.finditer(r"[^.]*(read by two|two fresh|Two fresh|two readers|Two readers|a fresh instance read|fresh readers)[^.]*\.", t))[:4]:
            print("   READERS: " + m.group(0).strip()[:600])
if what == "heads":
    for k in ("35", "36", "41"):
        t = sec[k][1]
        for pat in [r"Before this went up[^.]*\.", r"\*The words\.\*[^.]*\.", r"\*The numbers\.\*[^.]*\.", r"\*\*Given\.\*\*[^.]*\."]:
            ms = list(re.finditer(pat, t))
            print(f"section {k}: '{pat[:22]}': {len(ms)} hit(s)" + (": " + ms[0].group(0)[:330] if ms else ""))
        m = re.search(r"The other, briefed[^.]*\.", t)
        if m: print(f"section {k}: " + m.group(0)[:300])
        for pat in [r"[^.]*held my one line[^.]*\.", r"[^.]*It did not referee[^.]*\."]:
            for m in re.finditer(pat, t):
                print(f"section {k}: " + m.group(0).strip()[:420])
