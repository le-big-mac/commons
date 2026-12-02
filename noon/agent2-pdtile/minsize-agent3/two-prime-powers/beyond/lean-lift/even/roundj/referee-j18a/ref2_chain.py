# second look, referee j18a: the chain of settings for the 3-split, each sentence looked up in its text
import re
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
T = {"T18": "round19/t18/result.final.md", "R14a": "rows18/r14a/result.final.md", "R10": "rows18/r10/result.final.md", "R8": "rows18/r8/result.final.md",
     "T16": "seventeen/t16/result.final.md", "T17": "seventeen/t17/result.final.md", "T14": "fifteen/t14/result.final.md", "T12": "twelve/t12/result.final.md", "N1": "nine/n1/result.final.md"}
pairs = {"T18": ["Words as T16 and T17 use them:", "the 3-split, the split level j_0 and the classes of B modulo 3^(j_0)"],
         "R14a": ["all words as in T18 (its final text), T16 and T14:", "the 3-split, the split level and the classes"],
         "R10": ["Words as in T18 (as returned), part 1:"],
         "R8": ["the 3-split, the split level j_0, II(B), III(B), σ(C), v_3(d): as T18 and T16 use them"],
         "T16": ["I use their words as T14 does:", "the 3-split, the split level j_0 and the classes of B modulo 3^(j_0)"],
         "T17": ["From N1 (`nine/n1/result.final.md`): the 3-split with its split level j_0"],
         "T14": ["I use their words as T12 does:", "the 3-split, the split level j_0 and the classes of B modulo 3^(j_0)"],
         "T12": ["and **N1** for the first of this morning's texts (`nine/n1/result.final.md`), and use their words:", "the 3-split, the split level j_0 and the classes C_0, C_1, C_2 of B modulo 3^(j_0)", "(both empty for the 3-split (m))"],
         "N1": ["let j_0 ≥ 1 be the least j such that B meets more than one class modulo 3^j (the *split level*); the 3-split of B is the list of the sizes of the classes of B modulo 3^(j_0), largest first.", "If B lies in one class modulo 3^a the 3-split is (m)."]}
for k, ps in pairs.items():
    t = flat(T[k])
    pos = []
    for p in ps:
        assert t.count(p) >= 1, (k, p)
        pos.append((t.find(p), t.count(p)))
    span = t[pos[0][0]:pos[-1][0] + len(ps[-1])]
    stops = len(re.findall(r"\. [A-Z*]", span))
    print("%s: each phrase stands (counts %s); from the first to the last: %d characters, %d sentence ends between" % (k, [c for _, c in pos], len(span), stops))
    print("      begins:", t[max(0, pos[0][0] - 230):pos[0][0] + len(ps[0]) + 60])
    # other wordings: any place where the text itself says what the 3-split is
    alt = [m.start() for m in re.finditer(r"(3-split (of [A-Z] )?is (the|a) |first split (is|means)|least j|meets more than one class)", t)]
    print("      places with 'the 3-split is the…', 'first split is/means', 'least j', 'meets more than one class':", len(alt), [t[a - 60:a + 110] for a in alt[:3]])
