# checks_bd.py -- checks (b) and (d), from the final texts.
# (b) each used statement: the words by which it names its multisets, and its number against 501954;
# (d) who names whom: for each of the thirteen texts, how often it names each of the others
#     (line breaks taken out), and the places where a text of the round names another one.
import json
import re

EVEN = "/home/agent3/lean/lift-check/even/"
Q = json.load(open("quotes.json", encoding="utf-8"))
F = {
    "T24": "round24e/t24/result.final.md", "R1644": "round24e/r1644/result.final.md",
    "R1464": "round24e/r1464/result.final.md", "R1284": "round24e/r1284/result.final.md",
    "R10104": "round24e/r10104/result.final.md", "R1266": "round24e/r1266/result.final.md",
    "R1086": "round24e/r1086/result.final.md", "R888": "round24e/r888/result.final.md",
    "P24": "round24e/p24/result.final.md", "R20h": "round24d/r20h/result.final.md",
    "R20a": "round24d/r20a/result.final.md", "R20b": "round24d/r20b/result.final.md",
    "Z20b": "round24d/z20b/result.final.md",
}
flat = {k: re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read()) for k, p in F.items()}

# ---------- (b) ----------
used = [
    ("(16,4,4)", "R1644", Q["R1644.stmt"] + " " + Q["R1644.iv"], r"every multiset of the row has at most (\d+) bad signings outside F_0"),
    ("(14,6,4)", "R1464", Q["R1464.stmt"], r"= (\d+) bad signings outside F_0"),
    ("(12,8,4)", "R1284", Q["R1284.stmt"], r"= (\d+) bad signings outside F_0"),
    ("(10,10,4)", "R10104", Q["R10104.stmt"], r"= (\d+) bad signings outside F_0"),
    ("(12,6,6)", "R1266", Q["R1266.stmt"], r"= (\d+) bad signings outside F_0"),
    ("(10,8,6)", "R1086", Q["R1086.stmt"], r"= (\d+) bad signings outside F_0"),
    ("(8,8,8)", "R888", Q["R888.stmt"], r"= (\d+) bad signings outside F_0"),
    ("(16,6,2)", "P24", Q["P24.stmt"], r"= \*\*(495776)\*\*"),
    ("(14,8,2)", "P24", Q["P24.stmt"], r"= \*\*(488432)\*\*"),
    ("(12,10,2)", "P24", Q["P24.stmt"], r"= \*\*(493296)\*\*"),
    ("(20,2,2)", "R20h", Q["R20h.stmt"], r"at most (\d+) bad signings outside \"sum 0\""),
]
print("(b) the eleven row statements, by their own words:")
rows_b = ["| row | text | twenty-four elements | every odd modulus | names the row as | counts | its number | at most 501954 |", "|---|---|---|---|---|---|---|---|"]
okb = True
for row, text, q, pn in used:
    n = int(re.search(pn, q).group(1))
    c24 = "twenty-four elements" in q
    odd = ("on an odd modulus" in q) or ("n odd" in q)
    how = [w for w in ("3-split " + row, "first split " + row, "3-split is " + row) if w in q]
    if text == "P24":
        how = [w for w in ("first split (16,6,2), (14,8,2), (12,10,2)",) if w in q]
    cnt = [w for w in ("bad signings outside F_0", "bad signings outside \"sum 0\"") if w in q]
    okrow = c24 and odd and bool(how) and bool(cnt) and n <= 501954
    okb &= okrow
    rows_b.append(f"| {row} | {text} | {'yes' if c24 else 'NO'} | {'yes' if odd else 'NO'} | `{how[0] if how else 'NOT FOUND'}` | `{cnt[0] if cnt else 'NOT FOUND'}` | {n} | {'yes' if n <= 501954 else 'NO'} |")
print("\n".join(rows_b))
print(f"all eleven: twenty-four elements, an odd modulus, the row by its name, the same set, at most 501954: {okb}")
open("table_b.md", "w", encoding="utf-8").write("\n".join(rows_b) + "\n")

# how each text defines the words (one line each, cut): the row is closed at ...; N'; heavy
print("the number at which a row is called closed, by text:")
for k in ("T24", "R1644", "R1464", "R1284", "R10104", "R1266", "R1086", "R888", "P24"):
    hits = set(re.findall(r"(?:closed\*? (?:if|at)[^.]{0,120}?|closed\" is at most )(\d{6})", flat[k]))
    print(f"  {k}: {sorted(hits)}")
print("N'(A) = N(A) \\ F_0(A) written out, by text:")
for k in F:
    print(f"  {k}: {'yes' if re.search(r'N′\((A|U|X)\) = N\((A|U|X)\) . F_0\((A|U|X)\)', flat[k]) else 'by reference (its Setting names the texts whose words it takes)'}")
print("'heavy' as N24's word, by text:")
for k in F:
    m = re.search(r"[^.]{0,160}(?:N24.s word|as in N24|N24.s words|\(thirteen lists for twenty-four elements, N24)[^.]{0,200}", flat[k])
    print(f"  {k}: {'...' + m.group(0)[:330] + '...' if m else 'the word is not defined by N24 here' if 'heavy' in flat[k] else 'does not use the word'}")

# ---------- (d) ----------
names = {
    "T24": [r"T24.s (?!and)", r"role T24", r"\bT24, "], "R1644": [r"R1644"], "R1464": [r"R1464"], "R1284": [r"R1284"],
    "R10104": [r"R10104"], "R1266": [r"R1266"], "R1086": [r"R1086"], "R888": [r"R888"],
    "P24": [r"role P24", r"P24.s Theorem", r"P24.s Lemma P1", r"P24.s Statement", r"above\); P24 \(P", r"\(12,10,2\) \(P24\)", r"\(P24 is asked"],
    "R20h": [r"R20h"], "R20a": [r"R20a"], "R20b": [r"R20b"], "Z20b": [r"Z20b"],
}
print("(d) how often each final text names each other text of the two rounds (rows: the text; columns: the name):")
keys = list(F)
tab = ["| text | " + " | ".join(keys) + " |", "|---|" + "---|" * len(keys)]
cross = {}
for k in keys:
    cells = []
    for o in keys:
        c = sum(len(re.findall(p, flat[k])) for p in names[o])
        cross[(k, o)] = c
        cells.append("·" if k == o else str(c))
    tab.append(f"| {k} | " + " | ".join(cells) + " |")
print("\n".join(tab))
open("table_d.md", "w", encoding="utf-8").write("\n".join(tab) + "\n")
print("every place where a text of round24e names another text of round24e or of round24d, and every place where a text of round24d names another:")
for k in keys:
    for o in keys:
        if k != o and cross[(k, o)] and not (k == "R20b"):
            for p in names[o]:
                for m in list(re.finditer(p, flat[k]))[:3]:
                    a, b = max(0, m.start() - 130), min(len(flat[k]), m.end() + 130)
                    print(f"  {k} names {o}: ...{flat[k][a:b]}...")
            if cross[(k, o)] > 3:
                print(f"  ({k} names {o} {cross[(k, o)]} times in all; the first three of each pattern are shown)")
print("'Given' lines of the round24e texts that hold a name of a text of round24e or round24d:")
n_given = 0
for k in keys[:9]:
    for m in re.finditer(r"\*Given: [^*]*\*", flat[k]):
        g = m.group(0)
        for o in keys:
            if o != k and any(re.search(p, g) for p in names[o]):
                n_given += 1
                print(f"  {k}: a 'Given' line names {o}: {g[:300]}")
print(f"  count: {n_given}")
