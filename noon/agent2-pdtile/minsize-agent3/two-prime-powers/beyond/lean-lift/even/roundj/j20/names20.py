# Role J20, check (d) and searches.  Line breaks are taken out of every text before a search.
#  (1) which text names which other text of round20: in the whole text, and inside "Given" spans
#      (a span: from "*Given" to the closing "*" of the italics; and the paragraph that begins "**Given**");
#  (2) the stems of the joined value for eighteen elements in each text;
#  (3) the elements of the box's multiset in each text and in the two briefs of round20.
import re, json
EV = "/home/agent3/lean/lift-check/even/"
ROLES = ["t20", "r16a", "r16b", "r866", "r884", "r1244", "r1064"]
NAME = {"t20": "T20", "r16a": "R16a", "r16b": "R16b", "r866": "R866", "r884": "R884", "r1244": "R1244", "r1064": "R1064"}
txt = {r: open(EV + "round20/%s/result.final.md" % r, encoding="utf-8").read() for r in ROLES}
flat = {r: " ".join(t.split()) for r, t in txt.items()}


def given_spans(t):
    """(head of the statement, span) for every '*Given...*' in a paragraph, and the '**Given**' paragraphs."""
    out = []
    for line in t.split("\n"):
        if line.startswith("**Given**"):
            out.append(("the paragraph 'Given' of part 1", line))
            continue
        for m in re.finditer(r"(?<!\*)\*Given", line):
            rest = line[m.start() + 1:]
            # the end of the italics: a single '*' that is not part of '**'
            k = 0
            end = None
            while k < len(rest):
                if rest[k] == "*":
                    if k + 1 < len(rest) and rest[k + 1] == "*":
                        k += 2
                        continue
                    end = k
                    break
                k += 1
            span = rest if end is None else rest[:end]
            hm = re.match(r"\*\*(.{0,90}?)(\*\*|\.|\()", line)
            head = hm.group(1).strip() if hm else line[:60]
            out.append((head, span))
    return out


# other names by which a text of the round is called in the texts
ALIAS = {"t20": [r"T20", r"table text", r"Lemma N20\b", r"Theorem A20", r"Remark R1\b", r"Remark R2\b", r"Lemma P88′", r"Lemma S884"],
         "r16a": [r"R16a", r"first text on \(16,2,2\)"],
         "r16b": [r"R16b", r"second text on (the row|\(16,2,2\))"],
         "r866": [r"R866", r"text on \(8,6,6\)"],
         "r884": [r"(?<![A-Za-z])R884(?! \(the row)", r"text on \(8,8,4\)"],
         "r1244": [r"R1244", r"text on \(12,4,4\)"],
         "r1064": [r"R1064", r"text on \(10,6,4\)"]}

print("(d1) the stem of each role's name in each final text (whole text; line breaks taken out)")
print("     in text    " + "  ".join("%6s" % NAME[r] for r in ROLES))
for r in ROLES:
    print("     %-8s   " % NAME[r] + "  ".join("%6d" % len(re.findall(NAME[q], flat[r])) for q in ROLES))

print()
print("(d2) 'Given' spans of each final text that name another text of round20 (by its name or by the words "
      "'table text', 'text on (..)'); own lemma names of T20 are counted for the others only")
mat = {r: {q: 0 for q in ROLES} for r in ROLES}
detail = []
for r in ROLES:
    spans = given_spans(txt[r])
    for head, span in spans:
        for q in ROLES:
            if q == r:
                continue
            pats = ALIAS[q] if q != "t20" else ALIAS[q]
            hit = [p for p in pats if re.search(p, span)]
            # T20's own Theorem R884 is not the role R884
            if q == "r884" and r == "t20":
                hit = [p for p in hit if p != ALIAS["r884"][0]]
            if hit:
                mat[r][q] += 1
                detail.append((NAME[r], NAME[q], head, [re.search(p, span).group(0) for p in hit]))
    print("     %-6s: %3d 'Given' spans; naming " % (NAME[r], len(spans)) +
          ", ".join("%s: %d" % (NAME[q], mat[r][q]) for q in ROLES if q != r))
print()
print("     the statements whose 'Given' names another text of the round:")
for a, b, head, hit in detail:
    print("       %-6s <- %-6s  [%s]  (%s)" % (a, b, head[:80], "; ".join(sorted(set(hit)))))

# a circle: a directed cycle in 'a is given a statement of b'
edges = {r: {q for q in ROLES if mat[r][q]} for r in ROLES}
def reach(a):
    seen, st = set(), [a]
    while st:
        x = st.pop()
        for y in edges[x]:
            if y not in seen:
                seen.add(y); st.append(y)
    return seen
cyc = [NAME[r] for r in ROLES if r in reach(r)]
print()
print("     the relation 'a Given span of X names Y': " + "; ".join("%s -> %s" % (NAME[r], ", ".join(NAME[q] for q in sorted(edges[r])) or "none") for r in ROLES))
print("     texts that lie on a circle of that relation: %s" % (", ".join(cyc) or "none"))

print()
print("(2) the joined value for eighteen elements: stems in each final text (line breaks taken out)")
for stem in ["β(18)", "57604", "14401", "8984", "β(16)", "15218", "2348", "β(14)", "4046"]:
    print("     %-8s " % stem + "  ".join("%s: %d" % (NAME[r], flat[r].count(stem)) for r in ROLES))

print()
print("(3) the box's multiset: its elements in the seven final texts and the two briefs of round20")
jb = open(EV + "roundj/brief-j-COMMON.md", encoding="utf-8").read()
jb = " ".join(jb[jb.index("**Role J20"):jb.index("**Role J22")].split())
L = [int(x) for x in re.search(r"\[(\d+(?:, \d+){19})\] on Z_2835", jb).group(1).split(", ")]
vals = sorted(set(L))
others = dict(flat)
others["brief-twenty"] = " ".join(open(EV + "round20/brief-twenty-COMMON.md", encoding="utf-8").read().split())
others["brief-rows20"] = " ".join(open(EV + "round20/brief-rows20-COMMON.md", encoding="utf-8").read().split())
for k, t in others.items():
    hits = {v: len(re.findall(r"(?<![\d.])%d(?![\d])" % v, t)) for v in vals}
    pairs = sum(1 for v in vals if re.search(r"(?<!\d)%d, %d(?!\d)" % (v, v), t))
    print("     %-13s the ten values %s as whole numbers: %s; values that stand doubled ('v, v'): %d" %
          (NAME.get(k, k), vals, [hits[v] for v in vals], pairs))
bl = [int(x) for x in re.search(r"\[(\d+(?:, \d+){19})\] on Z_2835", others["brief-twenty"]).group(1).split(", ")]
print("     the brief's multiset of round20 (ten values %s): the list in brackets stands in: %s" %
      (sorted(set(bl)), ", ".join(NAME.get(k, k) for k, t in others.items() if ("[" + ", ".join(map(str, bl)) + "]") in t)))
print("     the box's list in brackets stands in: %s" %
      (", ".join(NAME.get(k, k) for k, t in others.items() if ("[" + ", ".join(map(str, L)) + "]") in t) or "none of the nine"))

print()
print("(4) stems in section 36 of the coordinator's note (line breaks taken out)")
note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read().split("\n")
a = [i for i, l in enumerate(note) if l.startswith("## 36. ")][0]
b = [i for i, l in enumerate(note) if l.startswith("## 37. ")][0]
n36 = " ".join("\n".join(note[a:b]).split())
for stem in ["B′", "Proposition", "(8.11)", "Remark H", "Remark 18", "N14′", "O10⁺", "T12's Theorem A", "not the one of the box", "R866⁺ (i)", "has still not read the corollary"]:
    print("     %-34s %d" % (stem, n36.count(stem)))

print()
print("(5) added after the reports: stems in the seven final texts (line breaks taken out)")
for stem in ["wording", "two wordings", "> 1024", "more than 1024", "219160", "34404", "Remark S1", "34406", "219142", "219154", "2835 divides", "divides its modulus", "divides the modulus"]:
    print("     %-22s " % stem + "  ".join("%s: %d" % (NAME[r], flat[r].count(stem)) for r in ROLES))
