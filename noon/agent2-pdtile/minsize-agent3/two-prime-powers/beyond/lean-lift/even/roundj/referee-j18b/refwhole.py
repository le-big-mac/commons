# Referee: are given statements of T18's final text whole in its copies as at the second looks and as returned?
import re
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
fin = flat("round19/t18/result.final.md"); sec = flat("round19/t18/result.as-at-second-look.md"); ret = flat("round19/t18/result.as-returned.md")
def stmt(head, end):
    a = fin.index(head); b = fin.index(end, a + 10)
    return fin[a:b].strip()
items = {"Lemma 666": ("**Lemma 666 (three classes of six bad at one divisor).**", "**Lemma E666 (the row"),
         "Theorem M": ("**Theorem M (the row (6,6,6) is closed).**", "**Remark E666′"),
         "Lemma K6": ("**Lemma K6 (a class of six, by its 3-split).**", "**Lemma 666 (three"),
         "Lemma E666, the items (1) to (7) after its 'Given'": ("Let B have 3-split (6,6,6) with classes K_1, K_2, K_3; let S′ be", "**Theorem M (the row"),
         "Lemma C18": ("**Lemma C18 (eighteen elements at divisors prime to 3, prime by prime).**", "**Lemma N18 (eighteen"),
         "Lemma N18 (c)": ("- (c) always |N′(B)|", "- (d) if 168"),
         "Lemma N18 (d)": ("- (d) if 168 < |N_5(B)", "**Remark C18′"),
         "Lemma N18 (b)": ("- (b) if |N_5(B) \\ F_0(B)| > 256", "- (c) always"),
         "Fact E": ("**Fact E (an even number", "**Lemma A13"),
         "Tool 1": ("**Tool 1 (", "**Tool 2 ("), "Tool 2": ("**Tool 2 (", "**Fact E (an even"),
         "Corollary M′": ("**Corollary M′ (who can have", "**Lemma 15s"),
         }
for k, (h, e) in items.items():
    s = stmt(h, e)
    print("%-52s %5d characters | whole as at the second looks: %-5s | whole as returned: %s" % (k, len(s), s in sec, s in ret))
r8 = flat("rows18/r8/result.final.md"); r8s = flat("rows18/r8/result.as-at-second-look.md")
p = "T18's Fact E with (F2) gives it too"
print("R8: %r in the final text: %d; in its copy as at the second looks: %d" % (p, r8.count(p), r8s.count(p)))
t12 = flat("twelve/t12/result.final.md")
p = 'Two things that the proof gives and the statement as returned did not say, by the referee\'s remark; proved under "Exactness" at the end of the proof'
print("T12: %r in its final text: %d" % (p, t12.count(p)))
