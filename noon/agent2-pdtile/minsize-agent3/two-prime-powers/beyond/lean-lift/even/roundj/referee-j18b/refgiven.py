# Referee, check (d): which text of the round is given a statement of which other; over the "Given" lines.
# Own program: the italic spans that begin with "*Given:" are cut by a scan for the closing single star
# (a star that is not doubled and not escaped), and the paragraph "**Given** (by name and place" of part 1.
import re, sys, json
ROOT = "/home/agent3/lean/lift-check/even/"
F = {"T18": "round19/t18/result.final.md", "R14a": "rows18/r14a/result.final.md",
     "R10": "rows18/r10/result.final.md", "R8": "rows18/r8/result.final.md"}
raw = {k: open(ROOT + p, encoding="utf-8").read() for k, p in F.items()}
flat = {k: " ".join(v.split()) for k, v in raw.items()}


def given_spans(t):
    out = []
    for mo in re.finditer(r"\*Given:", t):
        i = mo.end()
        while i < len(t):
            c = t[i]
            if c == "\\":
                i += 2; continue
            if c == "*":
                if i + 1 < len(t) and t[i + 1] == "*":
                    i += 2; continue
                break
            i += 1
        out.append((mo.start(), t[mo.start():i + 1]))
    return out


def given_list(k):
    # the paragraph of part 1 that begins "**Given** (by name and place"
    paras = [p for p in raw[k].split("\n\n") if p.lstrip().startswith("**Given** (by name and place")]
    assert len(paras) == 1, (k, len(paras))
    return " ".join(paras[0].split())


# the stems of the roles; R8 the role, not "Theorem R8", "Remark R8′", "Lemma R8"
ROLE = {"T18": r"\bT18\b|\bt18\b", "R14a": r"\b[Rr]14a\b", "R14b": r"\b[Rr]14b\b", "R10": r"\bR10\b|\br10\b",
        "R8": r"(?<!Theorem )(?<!Remark )(?<!Lemma )\bR8\b(?![′″⁺])|\br8\b", "rows18": r"rows18", "round19": r"round19"}
# stems of statements that belong to one text only (to find a statement taken without the role's name)
OWN = {"T18": [r"C18", r"N18", r"\bFact E\b(?!16)", r"\bK6\b", r"Lemma 666|Lemmas 666", r"E666", r"Theorem M\b", r"Corollary M′", r"\bTool[s]? [12]", r"\bA13\b", r"\b15s\b", r"L153", r"P106", r"P88\b", r"A18\b", r"B18\b", r"\(R[0-6]\)"],
       "R14a": [r"Proposition 1\b", r"Lemma I\b", r"Lemma H1", r"U16", r"Statement 10⁺", r"Fact E16", r"Lemma V\b", r"Remark R″", r"Remark T\b", r"Corollary R′", r"Corollary B\b(?!18)"],
       "R10": [r"O10⁺", r"Lemma III\b", r"Lemma S\b", r"Lemma S⁺", r"Lemma H\b", r"Theorem R⁺", r"Remark U\b", r"Remark V\b", r"Remark R′"],
       "R8": [r"Theorem R8", r"E864", r"N14⁺⁺", r"Remark R8"]}

res = {}
for k in F:
    t = flat[k]
    spans = given_spans(t)
    gl = given_list(k)
    print("=" * 20, k, ": %d spans that begin with *Given:; the 'Given' paragraph of part 1 has %d characters" % (len(spans), len(gl)))
    for s, pat in ROLE.items():
        if s == k:
            continue
        n_all = len(re.findall(pat, t))
        hits = [(pos, sp, mo) for pos, sp in spans for mo in re.finditer(pat, sp)]
        n_list = len(re.findall(pat, gl))
        res[(k, s)] = (n_all, len(hits), n_list)
        print("  role stem %-7s: whole text %3d | inside *Given: spans %2d | inside the 'Given' paragraph %2d" % (s, n_all, len(hits), n_list))
        if s in ("R14a", "R14b", "R10", "R8") or (k == "T18" and s == "rows18"):
            for mo in re.finditer(pat, t):
                print("        hit in the whole text: …%s…" % t[max(0, mo.start() - 110):mo.end() + 90])
    # statements of the other texts by their own stems, inside the Given spans and the Given paragraph
    for s in F:
        if s == k:
            continue
        for pat in OWN[s]:
            hs = [(pos, sp, mo) for pos, sp in spans for mo in re.finditer(pat, sp)]
            nl = len(re.findall(pat, gl))
            if hs or nl:
                print("  statement stem of %s %-16r: inside *Given: spans %2d | inside the 'Given' paragraph %2d | whole text %d" % (s, pat, len(hs), nl, len(re.findall(pat, t))))
    if k != "T18":
        print("  --- what the *Given: spans of %s name of T18 (each span that has 'T18' or a stem of a statement of T18):" % k)
        for pos, sp in spans:
            if re.search(ROLE["T18"], sp) or any(re.search(p, sp) for p in OWN["T18"]):
                head = t[max(0, pos - 150):pos]
                mo = re.findall(r"\*\*([^*]{3,90})", head)
                found = sorted(set(m.group(0) for p in OWN["T18"] for m in re.finditer(p + r"[^;,.*]{0,40}", sp)))
                print("     span at %d, after …%s: %s" % (pos, (mo[-1] if mo else head[-60:]), " | ".join(found)))
        print("  --- the 'Given' paragraph of part 1, its part on T18:")
        for mo in re.finditer(r"From T18[^.]*(?:\.[^.]*){0,6}", gl):
            print("     ", mo.group(0)[:900])
print()
# T18's own words on the texts of the round on the rows: every hit of the row texts' statement stems in T18
t = flat["T18"]
for s in ("R14a", "R10", "R8"):
    for pat in OWN[s]:
        n = len(re.findall(pat, t))
        if n:
            ctx = [t[max(0, mo.start() - 60):mo.end() + 60] for mo in re.finditer(pat, t)][:3]
            print("in T18, stem %r of %s: %d hits; first: %s" % (pat, s, n, ctx))
circle = [(k, s) for (k, s), v in res.items() if k == "T18" and s in ("R14a", "R14b", "R10", "R8", "rows18") and (v[1] or v[2])]
cross = [(k, s) for (k, s), v in res.items() if k != "T18" and s in ("R14a", "R14b", "R10", "R8") and (v[1] or v[2])]
print("T18 named in a 'Given' of T18 a role of the round on the rows:", circle)
print("a row text names another row role in a 'Given':", cross)
assert not circle and not cross
for k in ("R14a", "R10", "R8"):
    assert res[(k, "T18")][1] > 0
print("RESULT refgiven: ASSERTED: no *Given: span and no 'Given' paragraph of T18 names R14a, R14b, R10, R8 or rows18; none of R14a, R10, R8 names another row role there; each of the three names T18 there")
json.dump({"%s<-%s" % k: v for k, v in res.items()}, open("refgiven.json", "w"))
