"""Second look at combination-pairs.md (the state kept as combination-pairs.as-at-second-look.md).
(1) the "Given" bullets of its section 2 against the three FINAL texts, line by line;
(2) every quotation of the Status paragraph and of section 6 against the referee's first report as saved
    (report-referee-combination.md): maximal stretches between quotation marks that stand word for word in the report;
(3) the statements, the proof and the table: which lines of sections 1, 3, 4 differ from the text as refereed.
Reads only; writes nothing.  Run with -B."""
import re, sys
K = "/home/agent3/lean/lift-check/even/kpairs/"
new = open(K + "combination-pairs.as-at-second-look.md", encoding="utf-8").read()
old = open(K + "combination-pairs.as-refereed.md", encoding="utf-8").read()
rep = open(K + "report-referee-combination.md", encoding="utf-8").read()
finals = {"P1": K + "p1/result.final.md", "P2": K + "p2/result.final.md", "P3": K + "p3/result.final.md"}

print("=== (1) Given bullets of section 2 against the final texts")
sec2 = new.split("\n## 2. ")[1].split("\nBehind these lines")[0]
role = None; n = 0; bad = 0
for line in sec2.split("\n"):
    m = re.match(r"\*\*Role (P[123]) ", line)
    if m: role = m.group(1); src = open(finals[role], encoding="utf-8").read().split("\n"); continue
    if not line.startswith("- *"): continue
    n += 1
    j = line.find("*Given")
    label, body = line[2:j].strip(), line[j:].strip()
    hits = [i for i, s in enumerate(src) if body in s]
    if len(hits) != 1:
        bad += 1; print(f"  {n:2d} {role} {label[:60]!r}: body found in {len(hits)} lines  <-- LOOK"); continue
    i = hits[0]; s = src[i]
    to_end = s.rstrip().endswith(body)
    # the heading of the statement: the last line at or above i that begins a statement
    h = i
    while h >= 0 and not re.match(r"\s*(?:> )?\*\*([^*]{3,90})", src[h]): h -= 1
    head = re.match(r"\s*(?:> )?\*\*([^*]{3,90})", src[h]).group(1).strip() if h >= 0 else "?"
    part = re.match(r"\s*\((i+)\)", s); part = part.group(1) if part else ""
    lab = label.strip("*").strip()
    ok_label = lab.rstrip(".").startswith(head.rstrip("."))
    print(f"  {n:2d} {role} line {i+1:3d} of the final text; body to the end of that line: {to_end}; heading there: {head[:70]!r}{' part (' + part + ')' if part else ''}; label in the combination: {lab[:90]!r}; label begins with heading: {ok_label}")
    if not (to_end and ok_label): bad += 1
print(f"  bullets: {n}; not in order: {bad}")

print("\n=== (2) quotations of the Status and of section 6 against the saved report")
lines = new.split("\n")
targets = [("Status", lines[2])] + [("§6 bullet %d" % (k + 1), l) for k, l in enumerate(new.split("\n## 6. ")[1].split("\n")[2:]) if l.startswith("- ")]
for name, l in targets:
    if name == "Status": l = l[l.find("Refereed on 29 November"):]
    q = [i for i, ch in enumerate(l) if ch == '"']
    print(f"[{name}] quotation marks: {len(q)}")
    a = 0
    while a < len(q) - 1:
        best = None
        for b in range(len(q) - 1, a, -1):
            t = l[q[a] + 1:q[b]]
            if len(t) >= 3 and t in rep: best = b; break
        if best is None:
            print(f"    NOT in the report as a quotation starting here: \"{l[q[a]+1:q[a+1]][:90]}\""); a += 1
        else:
            t = l[q[a] + 1:q[best]]
            print(f"    in the report word for word ({len(t.split())} words): \"{t[:70]}{' … ' + t[-40:] if len(t) > 110 else t[70:]}\""); a = best + 1

print("\n=== (3) sections 1, 3, 4: lines that differ from the text as refereed")
def sec(t, k):
    m = re.search(r"\n## %d\. [^\n]*\n" % k, t); e = re.search(r"\n## %d\. " % (k + 1), t)
    return t[m.end():e.start()].split("\n")
import difflib
for k in (1, 3, 4):
    a, b = sec(old, k), sec(new, k)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal": continue
        for x, y in zip(a[i1:i2], b[j1:j2]):
            wa, wb = x.split(" "), y.split(" ")
            s2 = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
            for t2, a1, a2, b1, b2 in s2.get_opcodes():
                if t2 == "equal": continue
                print(f"  §{k} [{x[:38]}…]  old: «{' '.join(wa[a1:a2])[:330]}»  new: «{' '.join(wb[b1:b2])[:700]}»")
        if (i2 - i1) != (j2 - j1): print(f"  §{k}: {i2 - i1} old lines against {j2 - j1} new lines at old {i1}, new {j1}")
# numbers of sections 1, 3, 4: the multisets of decimal numbers
num = lambda t: sorted(re.findall(r"\d+\.\d+|\d+/\d+", t))
for k in (1, 3, 4):
    a, b = num("\n".join(sec(old, k))), num("\n".join(sec(new, k)))
    onlya = [x for x in set(a) if a.count(x) > b.count(x)]; onlyb = [x for x in set(b) if b.count(x) > a.count(x)]
    print(f"  §{k}: numbers in the old text {len(a)}, in the new {len(b)}; fewer in the new: {sorted(onlya)}; more in the new: {sorted(onlyb)}")
