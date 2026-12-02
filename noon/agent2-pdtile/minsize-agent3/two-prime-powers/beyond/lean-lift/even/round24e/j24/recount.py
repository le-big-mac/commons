# recount.py -- multisets of twelve pairs that the final texts write out with their counts, counted
# again by count24.py (each element twice), with the first split by the definition; each is held
# against the count that its text gives and against the number of its row in the table of the twelve
# numbers (table_e.md).  A check of the counter on other authors' counts, and of the rows on known
# multisets; no bound is proved by it.
import re
import count24 as c

EVEN = c.EVEN
row_number = {}
for ln in open("table_e.md", encoding="utf-8"):
    m = re.match(r"\| \((\d+), (\d+), (\d+)\) \| [^|]* \| (\d+) \|", ln)
    if m:
        row_number[tuple(int(m.group(i)) for i in (1, 2, 3))] = int(m.group(4))
assert len(row_number) == 11

cases = []
t24 = c.flat(EVEN + "round24e/t24/result.final.md")
for m in re.finditer(r"Z_(\d+), first split \(([\d,]+)\): (\d+) bad signings[^\[\]]*?pairs at \[((?:\d+, ){11}\d+|(?:\d+, ){23}\d+)\]", t24):
    cases.append(("T24, part 3", m.group(4), int(m.group(1)), tuple(int(x) for x in m.group(2).split(",")), int(m.group(3))))
r1086 = c.flat(EVEN + "round24e/r1086/result.final.md")
m = re.search(r"the twelve pairs at \[((?:\d+, ){11}\d+)\] on Z_(\d+) \(each element twice\) have \*\*(\d+) =", r1086)
cases.append(("R1086, Remark B", m.group(1), int(m.group(2)), (10, 8, 6), int(m.group(3))))
r888 = c.flat(EVEN + "round24e/r888/result.final.md")
m = re.search(r"The twelve pairs on Z_(\d+) = Z_\(81·25·7\) at \*\*\[((?:\d+, ){11}\d+)\]\*\* \(each element twice; \"D0\"\) have \*\*(\d+) bad signings\*\*", r888)
cases.append(("R888, Remark X", m.group(2), int(m.group(1)), (8, 8, 8), int(m.group(3))))
r1266 = c.flat(EVEN + "round24e/r1266/result.final.md")
m = re.search(r"The twelve pairs at \[((?:\d+, ){11}\d+)\] on Z_(\d+) = Z_\(3\^5·5\^2·7·11\) \(each element twice\) have \*\*(\d+)\*\* bad signings outside F_0 \((\d+) in all\)", r1266)
cases.append(("R1266, Remark B", m.group(1), int(m.group(2)), (12, 6, 6), int(m.group(4))))

bad = 0
for where, lst, n, split, said in cases:
    B = [int(x) for x in lst.split(", ")]
    B = sorted(B * 2 if len(B) == 12 else B)        # twelve numbers: each element twice; twenty-four: as written
    assert len(B) == 24
    fs = c.first_split(B, n)[0]
    total, per_d = c.count(B, n, verbose=False)
    out = total - per_d[1]
    if split not in row_number:                     # a closed row: its number from T24's table
        mm = re.search(r"\| \(" + ",".join(map(str, split)) + r"\) \| \d+ \| \d+ \| \d+ \| \d+ \| (\d+) \|", t24)
        row_number[split] = int(mm.group(1))
    ok = (fs == split) and (total == said) and (out <= row_number[split])
    bad += not ok
    print(f"{where}: Z_{n}, first split by the definition {fs} (the text: {split}); bad signings {total} (the text: {said}); "
          f"outside sum 0: {out}; the row's number: {row_number.get(split)}; {'agrees' if ok else 'DIFFERS'}")
print(f"multisets counted again: {len(cases)}; differences from the texts' counts or first splits, or counts above the row's number: {bad}")
