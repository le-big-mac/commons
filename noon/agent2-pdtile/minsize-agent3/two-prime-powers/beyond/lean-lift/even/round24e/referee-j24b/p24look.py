# does P24's final text hold the elements of the record multiset (its block "How the record lies at 25")?
import re, collections
E = "/home/agent3/lean/lift-check/even/"
flat = lambda p: re.sub(r"\s+", " ", open(E + p, encoding="utf-8").read())
brief = flat("round24b/brief-twenty-four-b-COMMON.md")
rec = [int(x) for x in re.search(r"for the multiset \[([0-9, ]+)\]", brief).group(1).split(", ")]
cnt = collections.Counter(rec)
s = flat("round24e/p24/result.final.md")
i = s.index("How the record lies at 25")
j = s.index("```", i + 60)
blk = s[i:j]
print(blk[:300], "...")
print("...", blk[-500:])
els = re.findall(r"(?<!\d)(\d+) mod 3: \d+ mod 9: \d+ mod 27: \d+ mod 25: \d+ \(second digit \d\) mod 7: \d+ mod 11: \d+ mod 93555: \d+ (single|pair|twice|double|[a-z]+)", blk)
print("elements listed in the block:", len(els))
got = collections.Counter()
for v, w in els:
    got[int(v)] += 1
print("distinct values listed:", len(got), " distinct values of the record:", len(cnt))
print("values of the record missing in the block:", sorted(set(cnt) - set(got)))
print("values in the block not of the record:", sorted(set(got) - set(cnt)))
words = collections.Counter(w for v, w in els)
print("the words after each element:", dict(words))
mism = [(v, w, cnt[int(v)]) for v, w in els if (w == "single") != (cnt[int(v)] == 1)]
print("element lines whose word (single / other) disagrees with the multiplicity in the record:", mism)
# where in P24 is the block, and what is said of it
print("context before:", s[max(0, i - 700):i])
# every text: each of the 18 distinct values searched as a number
texts = ["round24e/" + t for t in ("t24", "r1644", "r1464", "r1284", "r10104", "r1266", "r1086", "r888", "p24")] + ["round24d/" + t for t in ("r20h", "r20a", "r20b", "z20b")]
print("number of the 18 distinct values of the record that stand as numbers in each final text (and total hits):")
for t in texts:
    u = flat(t + "/result.final.md")
    h = {v: len(re.findall(r"(?<!\d)%d(?!\d)" % v, u)) for v in cnt}
    print("  %s: %d of %d values; hits in all %d" % (t, sum(1 for v in h if h[v]), len(cnt), sum(h.values())), {v: h[v] for v in h if h[v]} if 0 < sum(h.values()) < 60 else "")
