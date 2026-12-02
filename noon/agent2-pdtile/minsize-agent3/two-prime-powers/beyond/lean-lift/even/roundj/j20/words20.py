# Role J20, check (c): the shared words by their definitions as they stand in each of the seven final texts
# (each defining clause cut by program), and the names of statements that two texts of the round give to
# different statements.
import re, json
EV = "/home/agent3/lean/lift-check/even/"
ROLES = {"T20": "t20", "R16a": "r16a", "R16b": "r16b", "R866": "r866", "R884": "r884", "R1244": "r1244", "R1064": "r1064"}
txt = {k: open(EV + "round20/%s/result.final.md" % r, encoding="utf-8").read() for k, r in ROLES.items()}
flat = {k: " ".join(t.split()) for k, t in txt.items()}
part1 = {}
for k, t in txt.items():
    a = t.index("\n## 1.")
    b = t.index("\n## 2.")
    part1[k] = " ".join(t[a:b].split())

TERMS = [
 ("N and N′", [r"N\(A\) = the signings of A bad at some e prime to 3(?: \(e = 1 included\))?, N′\(A\) = N\(A\) \\ F_0\(A\)", r"F_0, N, N′, the 3-split"]),
 ("F_0", [r"F_0\(A\) = \"the signs add up to 0\"", r"F_0\(A\);", r"F_0, N, N′"]),
 ("II and III", [r"II\(B\) = bad at some d with 3\^\(j_0\) ∥ d, III\(B\) = bad at some d with 3\^\(j_0\+1\) \| d", r"the 3-split, the split level and the classes; II, III", r"II\(B\), III\(B\);", r"the split level j_0, II, III"]),
 ("the classes", [r"the 3-split, the split level j_0 and the classes of B modulo 3\^\(j_0\)", r"its classes modulo 3\^\(j_0\)", r"the classes of B modulo 3\^\(j_0\)", r"modulo 3\^\(j_0\)"]),
 ("E (equal sums)", [r"E = \"the three class sums are equal and not 0\"", r"E = the signings with three equal class sums other than 0", r"E = the signings whose three class sums are equal and not 0",
                     r"\*\*E\*\* = the signings with σ\(\w\) = σ\(\w\) = σ\(\w\) ≠ 0", r"\*\*T\*\* = the signings of II\(B\) \\ F_0\(B\) with σ\(C\) = σ\(P\) = σ\(P′\)",
                     r"T = the signings of II\(B\) \\ F_0\(B\) with[^;.]{0,60}"]),
 ("S′", [r"S′ is the set of the signings of II outside F_0 whose three sums are not all equal", r"\*{0,2}S′\*{0,2} = the signings of II\(B\) outside F_0\(B\) whose three class sums are not all equal",
         r"\*\*S′\*\* = the other signings of II\(B\) \\ F_0\(B\)", r"S′ = the other signings of II\(B\) \\ F_0\(B\)"]),
 ("III outside N′", [r"\*\*III°\*\* = III\(B\) \\ \(F_0\(B\) ∪ N′\(B\)\)", r"\*\*W\*\* = III\(B\) \\ \(F_0\(B\) ∪ N′\(B\)\)", r"\|III\(B\) \\ \(F_0\(B\) ∪ N′\(B\)\)\| ≤", r"W = III\(B\) \\ \(F_0\(B\) ∪ N′\(B\)\)"]),
 ("closed", [r"A row \(a first split\) is \*closed\* if it is proved to have at most 34434 = 219190 − 184756 bad signings outside F_0",
             r"The row is \*closed\* if every multiset of the row has at most 34434 = 219190 − 184756 bad signings outside F_0", r"a row is closed at 34434", r"\"closed\" is 34434"]),
 ("one full group at a level of 5", [r"A multiset is \*one full group s at level i of 5\* if it lies in one class modulo 5\^\(i−1\) and its classes modulo 5\^i have the five sizes s",
             r"\"B is one full group \(4,4,4,4,4\) at level i of 5\" means: B lies in one class modulo 5\^\(i−1\), and its classes modulo 5\^i are five classes c_1, …, c_5 of four elements each",
             r"\*\*B is \(4,4,4,4,4\) at 5\*\* if for some i all of B lies in one class modulo 5\^\(i−1\) and meets five classes c_1, …, c_5 modulo 5\^i in four elements each \(T20's \"one full group \(4,4,4,4,4\) at a level of 5\"\)",
             r"\*\*B is heavy with sizes s\*\* if at some level i of 5 all of B is one full group \(B lies in one class modulo 5\^\(i−1\) and meets five classes c_1, …, c_5 modulo 5\^i\) with sizes s = \(\|c_1\|, …, \|c_5\|\)",
             r"the lowest level i that has a signing outside F_0\(B\) bad at 5\^i is one full group that is all of B, with sizes",
             r"one full group \(4,4,4,4,4\) at a level of 5"]),
 ("heavy", [r"\"Heavy\" structures: for eighteen elements \*\*H18\*\* = [^;]*; for twenty \*\*H20\*\* = \{[^}]*\} \(the lists of five even sizes of at most 8\)",
            r"with one of the seven heavy lists of sizes", r"\*\*B is heavy with sizes s\*\*", r"the seven heavy lists", r"one of the six other heavy lists of sizes", r"heavy"]),
]
print("(c) the shared words: the first defining clause found in part 1 of each text (the patterns are tried in order; "
      "'—' where none of them stands in part 1)")
for term, pats in TERMS:
    print("  %s" % term)
    for k in ROLES:
        got = None
        for p in pats:
            m = re.search(p, part1[k])
            if m:
                got = m.group(0)
                break
        print("     %-6s %s" % (k, got if got else "—"))

# where a text takes its words from
print("  'Words as …' / 'As in …' (from whom each text takes its words):")
for k in ROLES:
    m = re.search(r"(Words as [^:;(]{0,90}|[Ww]ords as in [^:;(]{0,60}|As in T20's part 1[^:;]{0,40})", part1[k])
    print("     %-6s %s" % (k, m.group(0).strip() if m else "—"))

# names of numbered statements that stand as heads in two texts
heads = {}
for k, t in txt.items():
    for line in t.split("\n"):
        m = re.match(r"\*\*(?:\d+⁺?′?\. )?((?:Theorem|Lemma|Fact|Remark|Statement|Corollary|Proposition|Hypothesis|Tool) [^ (.*]+(?: \(\d′?⁺?\))?)", line)
        if m and not line.startswith("**Proof"):
            heads.setdefault(m.group(1).rstrip(":"), set()).add(k)
clash = {h: sorted(v) for h, v in heads.items() if len(v) > 1}
print()
print("(c) names that head a statement in more than one of the seven texts: %d" % len(clash))
for h in sorted(clash):
    print("     %-22s %s" % (h, ", ".join(clash[h])))
json.dump(clash, open("words20.json", "w"), ensure_ascii=False)
