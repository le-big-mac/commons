"""Makes the replacements of the referee's second look in result.md.  The old and new strings are taken from its report by
program; each old string must be found exactly once in the place the report names, else the program stops and writes nothing.
usage: python edit_after_second_look.py HH:MM"""
import sys, re
from fractions import Fraction as Fr
NOW = sys.argv[1]
rep_text = open('../report-referee-p2-2.md', encoding='utf-8').read()
R = rep_text.splitlines()
i0 = R.index("## Replacements"); i1 = R.index("## (5) Your two questions"); i2 = R.index("## Not read at this look")
items = {}; cur = None
for line in R[i0:i1]:
    s = line.strip()
    m = re.match(r"^(\d+)\. \*\*(.*?)\*\*\s*(.*)$", s)
    if m: cur = int(m.group(1)); items[cur] = {"title": m.group(2), "says": m.group(3), "pairs": [], "olds": [], "news": []}; continue
    if cur is None: continue
    if s.startswith('- Old: "'): assert s.endswith('"'); items[cur]["olds"].append(s[len('- Old: "'):-1])
    elif s.startswith('- New: "'): assert s.endswith('"'); items[cur]["news"].append(s[len('- New: "'):-1])
    elif '. Old: "' in s:
        tag, rest = s[2:].split('. Old: "', 1); assert rest.count('" New: "') == 1 and rest.endswith('"')
        o, n = rest[:-1].split('" New: "'); items[cur]["pairs"].append((tag, o, n))
for k in (1, 2, 3, 6, 7): assert len(items[k]["olds"]) == len(items[k]["news"]) >= 1, k
assert len(items[1]["olds"]) == 1 and len(items[2]["olds"]) == 2 and len(items[3]["olds"]) == 1 and len(items[4]["pairs"]) == 4
m5 = re.search(r"They are (\{[0-9, ]+\}) on Z_35\.", items[5]["says"]); SET = m5.group(1); n30 = len(SET.strip("{}").split(","))
m8 = re.match(r'^"(.*?)" cites three runs\. Write "(.*?)"\.$', items[8]["says"]); O8, N8 = m8.group(1), m8.group(2)
G = {}
for line in R[i1:i2]:
    s = line.strip()
    for name in ("Lemma J′", "Theorem 2"):
        pre = "- **" + name + ".** \""
        if s.startswith(pre): assert s.endswith('"'); G[name] = s[len(pre):-1]
assert set(G) == {"Lemma J′", "Theorem 2"} and all(g.startswith("*Given:*") for g in G.values())
# the values of kappa in replacement 1, checked
kap = lambda q: Fr(2, 4**(q - 1)) / (1 - Fr(1, 2**(q - 1)))
assert (kap(5), kap(7), kap(11), kap(13)) == (Fr(1, 120), Fr(1, 2016), Fr(1, 523776), Fr(1, 8386560))
# the two sums of replacement 3, read in my own output
so = open('sums_joint2.out').read()
assert "hypothesis c_5 = kappa_5, c_7 = kappa_7: sum = 0.009272208," in so and "hypothesis c_q = kappa_q for q = 5, 7, 11, 13: sum = 0.009270181," in so

t = open('result.md', encoding='utf-8').read()
M8 = "## 8. Changes after the referee's report"; assert t.count(M8) == 1
body, sec8 = t[:t.index(M8)], t[t.index(M8):]
LOG = []     # (label, place, whose, old, new)
def region(a, b):
    assert body.count(a) == 1 and body.count(b) == 1, (a, b); return body.index(a), body.index(b)
def rep_body(a, b, old, new, label, place, whose):
    global body
    x, y = region(a, b); seg = body[x:y]
    assert seg.count(old) == 1, ("NOT FOUND ONCE in the place named", label, place, seg.count(old), old[:70])
    assert body.count(old) == 1, ("found elsewhere in the text too", label, body.count(old), old[:70])
    body = body[:x] + seg.replace(old, new) + body[y:]; LOG.append((label, place, whose, old, new))
def rep_sec8(old, new, label, place, whose):
    global sec8
    assert sec8.count(old) == 1, ("NOT FOUND ONCE in §8", label, sec8.count(old), old[:70]); sec8 = sec8.replace(old, new); LOG.append((label, place, whose, old, new))
ST3a, ST3b = "> **Statement 3 (from below; exact values).**", "> **Conjecture.**"
W1 = "the author's sentence made for change 5 of the first report; the referee's second look: \"" + items[1]["says"] + "\""
rep_body(ST3a, ST3b, items[1]["olds"][0], items[1]["news"][0], "Required 1", "Statement 3 (b), the \"Given\" bracket", W1)
W2 = "two sentences of the referee's own first report, which the text had followed; the referee's second look: \"" + items[2]["says"] + "\""
for o, n in zip(items[2]["olds"], items[2]["news"]):
    rep_body("## 5. Whose is what", "## 6. What I am least sure of", o, n, "Required 2", "§5, the item on Hölder", W2)
    rep_sec8(o, n, "Required 2", "§8, the entry \"Change 7; place: §5, the item on Lemma E7 and Hölder\", its line \"New\"", W2)
W3 = "the author's sentence as returned; the referee's second look: \"" + items[3]["says"] + "\" Before the replacement I read the two numbers in my `sums_joint2.out`: its lines \"hypothesis c_5 = kappa_5, c_7 = kappa_7: sum = 0.009272208, K' < 1.009273\" and \"hypothesis c_q = kappa_q for q = 5, 7, 11, 13: sum = 0.009270181, K' < 1.009271\""
rep_body("### 2.7 Theorem 2", "### 2.8 Statement 3", items[3]["olds"][0], items[3]["news"][0], "Required 3", "§2.7, the end of the proof", W3)
W4 = "the author's sentence, true when written (the referee's second look: \"" + items[4]["title"] + "\")"
for tag, o, n in items[4]["pairs"]:
    if tag == "Head": rep_body("**Status after the referee's report", "**Status (of the text as returned).**", o, n, "Required 4", "the head paragraph", W4)
    elif tag == "§8": rep_sec8(o, n, "Required 4", "§8, its first paragraph", W4)
    elif tag == "§3": rep_body("**By the referee's report**", "## 4. What is used from the texts", o, n, "Required 4", "§3, \"By the referee's report\"", W4)
    else: raise SystemExit("unknown place " + tag)
WO = "the author's sentence; offered by the referee at its second look"
rep_body("**By the referee's report**", "## 4. What is used from the texts", "(the report does not list those 30 elements)",
         "(the report does not list those 30 elements; by the referee's second look they are " + SET + " on Z_35)", "Offered 5", "§3, \"By the referee's report\", the nearest case with one cell (%d elements by my count of the list)" % n30, WO)
rep_body("## 6. What I am least sure of", "## 7. What I tried that failed", items[6]["olds"][0], items[6]["news"][0], "Offered 6", "§6, point 1", WO)
rep_body("### 2.6 Theorem 1", "### 2.7 Theorem 2", items[7]["olds"][0], items[7]["news"][0], "Offered 7", "§2.6, the remark on the tail", "the author's sentence telling the referee's remark; offered by the referee at its second look (how its figure was got)")
rep_body("### 2.2 Lemma J (i)", "### 2.3 Lemma J (ii)", O8, N8, "Offered 8", "§2.2, the bracket after the converse", WO)
MARK = " (This line \"Given\" is the referee's wording, given at its second look in answer to a question of mine; checked against the proof before it was added.)"
WG = "an addition, in the referee's words (its second look, \"(5) Your two questions\", (a))"
rep_body("> **Lemma J′ (p = 5, q = 7).**", "> **Lemma E7.**", "W′_α(3) = 294957/2147483648, decreasing.", "W′_α(3) = 294957/2147483648, decreasing. " + G["Lemma J′"] + MARK, "Added", "Lemma J′, the end of its statement", WG + "; against §2.4: it uses (F1) to (F4) of Lemma J (ii), Hölder for Q = 6 and Q = 7 sequences, and c*_m = P_m(2) with c*_m ≤ c*_10 for m ≥ 10")
rep_body("> **Theorem 2 (with a hypothesis on one prime).**", ST3a, "Without any hypothesis this is Theorem 1.", "Without any hypothesis this is Theorem 1. " + G["Theorem 2"] + MARK, "Added", "Theorem 2, the end of its statement", WG + "; against §2.7: it uses the hypotheses, the events M_d ⊆ N_d and, for them, what §2.6 uses")
# the sub-list
verdict = [x for x in R if x.startswith("**Verdict: pass with sentences to replace.**")]; assert len(verdict) == 1
out = ["", "### After the referee's second look (29 November 2026, " + NOW + " UTC)", "",
       "The referee's second look is `../report-referee-p2-2.md` (the state it read is kept as `result.as-at-second-look.md`). Its verdict, in its words: \"" + verdict[0].replace("**", "") + "\" Its required replacements 1 to 4 are made word for word, its offered replacements 5 to 8 are taken, and the two lines \"Given\" that it gave are added; nothing else is changed. They were made by the program `edit_after_second_look.py`, which takes the old and new strings from the report and stops if an old string is not found exactly once in the place named. The entries of the list above give the wording after the first report; where a place is changed again here (Statement 3 (b), §2.2, §2.6, the head), the present wording is the one given here. The referee has not read these last replacements.", ""]
for label, place, whose, old, new in LOG:
    out += ["- **%s; place: %s.**" % (label, place), "    - Whose sentence: " + whose + ("" if whose.endswith((".", "\"", ")")) else "."), "    - Old: " + old, "    - New: " + new, ""]
t2 = body + sec8.rstrip("\n") + "\n" + "\n".join(out)
open('result.md', 'w', encoding='utf-8').write(t2)
print("entries:", len(LOG), [l[0] for l in LOG]); print("elements in the list of replacement 5:", n30)
