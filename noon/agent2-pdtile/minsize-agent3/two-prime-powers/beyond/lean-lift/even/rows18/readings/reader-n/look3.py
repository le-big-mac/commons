# Reader's second look: (a) does the first text alone already give the bound below 1/sqrt(18)?  (b) are any of the 756
# family multisets one of the twelve up to an affine renaming of the classes modulo 7?  (c) uniqueness of stretches.
import sys, itertools, random
from fractions import Fraction
E = "/home/agent3/lean/lift-check/even/"
D = "/home/agent3/pq2/rule-drafts/round-sec35/"
for num, what in [(57604, "the value"), (57898, "T18 final, Corollary B18"), (58392, "T18 as returned"), (89204, "before T18 (22301/65536)")]:
    print(f"(a) {num}/262144 ({what}): {num}^2*18 = {num * num * 18} {'<' if num * num * 18 < 262144 ** 2 else '>'} {262144 ** 2} = 262144^2")
for name in ["round19/t18/result.final.md", "round19/t18/result.as-returned.md", "rows18/r14a/result.final.md", "rows18/r10/result.final.md", "rows18/r8/result.final.md"]:
    t = open(E + name, encoding="utf-8").read()
    print("   ", name, ": '1/√18' stands", t.count("1/√18"), "times; '√18'", t.count("√18"), "; 'open point (a)'", t.count("open point (a)"))
note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read()
i = note.index("\n## 34. "); j = note.index("\n## ", i + 5) if "\n## " in note[i + 5:] else len(note)
print("    section 34 of the note as posted: '√18'", note[i:j].count("√18"), "; '1/√' ", note[i:j].count("1/√"))
# (b)
sys.path.insert(0, ".")
import twist18, fam18
twelve = [B for _, B in twist18.placements(E + "eighteen/lift18.out") + twist18.OTHERS]
def key(B):
    return tuple(sorted(B))
def images(B):
    out = set()
    for a in range(1, 7):
        for b in range(7):
            out.add(key([fam18.crt(x % 405, (a * (x % 7) + b) % 7) for x in B]))
    return out
orbit12 = set()
for B in twelve:
    orbit12 |= images(B)
def family(BASE, seed):
    rng = random.Random(seed)
    choices = [(U, V) for U in itertools.combinations(range(9), 2) for V in itertools.combinations(range(9), 2)
               if not (set(U) & set(V)) and U < V]
    perms = [rng.sample(range(2, 7), 5) for _ in choices]
    out = []
    for ci, (U, V) in enumerate(choices):
        rest = [i for i in range(9) if i not in U and i not in V]
        cls = {i: 0 for i in U}; cls.update({i: 1 for i in V}); cls.update({i: c for i, c in zip(rest, perms[ci])})
        B = []
        for i in range(9):
            x = fam18.crt(BASE[i], cls[i]); B += [x, x]
        out.append(key(B))
    return out
f = family([12, 140, 153, 241, 248, 304, 340, 356, 384], 1830) + family(sorted(x % 405 for x in [81, 353, 650, 730, 901, 1757, 1869, 1947, 2773]), 1831)
print("(b) of the", len(f), "family multisets, equal to one of the twelve after an affine renaming of the classes modulo 7:", sum(1 for B in f if B in orbit12))
# (c)
for fn, s in [("read35.draft.txt", "It did not read the proofs of the four texts."),
              ("owner-note.txt", "The other recounted every count with a program of its own, all as I had them,"),
              ("section-35.draft.md", "section 18's open point (a) holds for eighteen too, given the texts;"),
              ("section-35.draft.md", "117 have least overlap 0 and can be lifted,"),
              ("section-35.draft.md", "were read at the second looks by the referee who drew them alone, the first and the second,"),
              ("section-35.draft.md", "The signings of III outside N′(B) are at most 4·(572 + m_Q) ≤ 2320 (Lemma W; m_Q ≤ 8 counts signings of twelve of the elements)"),
              ("make_pieces.py", "It did not read the proofs of the four texts."),
              ("apply_first_reading_pieces.py", "It did not read the proofs of the four texts."),
              ("apply_first_reading_pieces.py", "The other recounted every count with a program of its own, all as I had them,")]:
    print("(c)", fn, ":", open(D + fn, encoding="utf-8").read().count(s), "|", s[:80])
