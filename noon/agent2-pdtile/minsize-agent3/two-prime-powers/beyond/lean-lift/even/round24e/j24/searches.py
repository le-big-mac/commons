# searches.py -- is the record multiset written out in one of the thirteen final texts?
# The list is cut from the common brief of round24b; searched: the whole list as the brief has it,
# and three of its elements, in each final text (line breaks taken out).
import re
EVEN = "/home/agent3/lean/lift-check/even/"
flat = lambda p: re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())
brief = flat("round24b/brief-twenty-four-b-COMMON.md")
lst = re.search(r"for the multiset \[([0-9, ]+)\]", brief).group(1)
els = lst.split(", ")
assert len(els) == 24
print(f"the list as the brief of round24b has it: {lst}")
texts = ["round24e/" + t for t in ("t24", "r1644", "r1464", "r1284", "r10104", "r1266", "r1086", "r888", "p24")] + \
        ["round24d/" + t for t in ("r20h", "r20a", "r20b", "z20b")]
tot = 0
for t in texts:
    s = flat(t + "/result.final.md")
    whole = s.count(lst)
    tot += whole
    three = [len(re.findall(r"(?<!\d)" + e + r"(?!\d)", s)) for e in (els[0], els[3], els[-1])]
    runs = len(re.findall(r"\[(?:\d+, ){23}\d+\]", s))
    print(f"{t}: the whole list: {whole} matches; the elements {els[0]}, {els[3]}, {els[-1]}: {three} matches; bracketed lists of twenty-four numbers: {runs}")
print(f"final texts that hold the whole list: {tot}")
distinct = sorted(set(els), key=int)
print(f"the {len(distinct)} different values of the list, each searched as a number of its own (no digit before or after):")
for t in texts:
    s = flat(t + "/result.final.md")
    found = [e for e in distinct if re.search(r"(?<!\d)" + e + r"(?!\d)", s)]
    hits = sum(len(re.findall(r"(?<!\d)" + e + r"(?!\d)", s)) for e in distinct)
    print(f"{t}: {len(found)} of the {len(distinct)} values stand there ({hits} hits){': ' + ', '.join(found) if 0 < len(found) < len(distinct) else ''}")
print("the numbers 3206100, 3205230 and 501944 by their digits (line breaks taken out):")
more = texts + ["round24b/z20", "round-n24/n24"]
for t in more:
    s = flat(t + "/result.final.md")
    print(f"{t}: 3206100: {len(re.findall(r'(?<![0-9])3206100(?![0-9])', s))}; 3205230: {len(re.findall(r'(?<![0-9])3205230(?![0-9])', s))}; 501944: {len(re.findall(r'(?<![0-9])501944(?![0-9])', s))}")
for name in ("round24e/brief-j24.md", "round24e/brief-twenty-four-e-COMMON.md", "round24d/brief-twenty-four-d-COMMON.md", "round24b/brief-twenty-four-b-COMMON.md"):
    s = flat(name)
    print(f"{name}: 3206100: {len(re.findall(r'(?<![0-9])3206100(?![0-9])', s))}; 3205230: {len(re.findall(r'(?<![0-9])3205230(?![0-9])', s))}; names the brief of round24b: {'brief-twenty-four-b-COMMON' in s}; names the brief of round24d: {'brief-twenty-four-d-COMMON' in s}")
print("the stem R20b in R20h's final text, capitals and small letters:")
s = flat("round24d/r20h/result.final.md")
for m in re.finditer(r"[Rr]20b", s):
    print("   ..." + s[max(0, m.start() - 60):m.end() + 40] + "...")

print("the three joined values by their stems, in the thirteen final texts and in five earlier texts that the main row takes (line breaks taken out):")
stems = ["β(18)", "β(20)", "β(22)", "b(18)", "b(20)", "b(22)", "57604", "219190", "836930", "14401/65536", "109595/524288", "418465/2097152"]
for t in texts + ["round-n24/n24", "round24b/z20", "round24b/h24", "round24b/u22", "round23/n22"]:
    s = flat(t + "/result.final.md")
    hits = {st: len(re.findall(r"(?<![0-9])" + re.escape(st) + r"(?![0-9])", s)) for st in stems}
    got = {k: v for k, v in hits.items() if v}
    print(f"{t}: {got if got else 'none of the twelve stems'}")
