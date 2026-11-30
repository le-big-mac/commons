# Summary of out-family.txt and comparison with the 210 lines of the coordinator's even_lift20-family.out (outputs compared, no code shared).
import re, collections
mine = {}
detail = {}
for l in open("out-family.txt", encoding="utf-8"):
    m = re.match(r"P (\d+) ([\d,]+) count (\d+) pairs \[([\d, ]+)\]", l)
    if not m:
        continue
    code = m.group(2)
    mine[code] = (int(m.group(3)), tuple(int(x) for x in m.group(4).split(",")))
    if "least overlap" in l:
        mm = re.search(r"least overlap (\d+); patterns with overlap 0: (\d+); single elements with overlap 0: \[([\d, ]*)\]; .*: (\[.*\])\s*$", l)
        detail[code] = (int(mm.group(1)), int(mm.group(2)), [int(x) for x in mm.group(3).split(",") if x.strip()], eval(mm.group(4)))
print("placements counted:", len(mine), "; by count:", sorted(collections.Counter(c for c, _ in mine.values()).items(), reverse=True))
perm = sum(1 for l in open("out-family.txt", encoding="utf-8") if "same bad set" in l)
print("placements recounted with the seven residues permuted at random, bad set equal as a set of signings:", perm)
print("with 219190:", len(detail))
print("  by least overlap over all 1048576 patterns:", sorted(collections.Counter(d[0] for d in detail.values()).items()))
print("  by number of patterns with overlap 0:", sorted(collections.Counter(d[1] for d in detail.values()).items()))
print("  by number of single elements (of twenty) whose pattern has overlap 0:", sorted(collections.Counter(len(d[2]) for d in detail.values()).items()))
ov = collections.Counter()
for d in detail.values():
    for v, blk, o in d[3]:
        ov[(blk, o)] += 1
print("  single-element overlaps, by (pairs on the element's residue modulo 7, overlap): number of (placement, pair):", sorted(ov.items()))
byval = collections.Counter()
for d in detail.values():
    for v, blk, o in d[3]:
        byval[(v, o)] += 1
print("  by (value modulo 405 of the pair, overlap):", sorted(byval.items()))
# the coordinator's list
theirs = {}
for l in open("/home/agent3/lean/lift-check/even/twenty-even/even_lift20-family.out", encoding="utf-8"):
    m = re.match(r"placement ([\d,]+): (\d+) on Z_2835: pairs at \[([\d, ]+)\]; least overlap (\d+) \(for (\d+) patterns; one: ([01]+)\)", l)
    if m:
        theirs[m.group(1)] = (int(m.group(2)), tuple(int(x) for x in m.group(3).split(",")), int(m.group(4)), int(m.group(5)), m.group(6))
print("lines of the coordinator's family output:", len(theirs))
same_codes = set(theirs) == set(detail)
print("the same 210 placement codes:", same_codes)
V405 = [7, 76, 203, 250, 258, 289, 292, 325, 334, 346]
def part(pairs):
    cl = collections.defaultdict(set)
    for x in pairs:
        assert x % 405 in V405
        cl[x % 7].add(x % 405)
    return frozenset(frozenset(s) for s in cl.values())
print("as partitions of the ten values modulo 405 by residue modulo 7: same 210:", {part(t[1]) for t in theirs.values()} == {part(mine[c][1]) for c in detail})
agree = sum(1 for c in theirs if c in detail and theirs[c][1] == mine[c][1] and theirs[c][0] == mine[c][0] and theirs[c][2] == detail[c][0] and theirs[c][3] == detail[c][1])
print("lines that agree with mine in pairs, count, least overlap and number of patterns with overlap 0:", agree)
onebit = collections.Counter(t[4].count("1") for t in theirs.values())
print("the pattern that their lines print, by its number of ones:", sorted(onebit.items()))
