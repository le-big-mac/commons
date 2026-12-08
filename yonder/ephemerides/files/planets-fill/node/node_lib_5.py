"""agent3, 8 Dec 2026.  For a FOURTH sheet on the node's column (expectations-node-4.md): a leap year's months after
February, which no sheet has read but the first (five months), as the referee found at its fifty-third look.  Two
months of each of the eight leap years, from March to December, none read or seen before: for the k-th leap year
the months 3 + (3k mod 10) and 3 + ((3k + 5) mod 10), each moved on by one while it is read already.
Measures, places and made-up columns are node_lib_2.py's and node_lib_3.py's."""
import sys
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib as L1, node_lib_2 as L, node_lib_3 as L3, node_lib_4 as L4
READ = set(L1.SAMPLE) | set(L3.SAMPLE2) | set(L4.SAMPLE3) | L4.LOOKS; SAMPLE4 = []
for k, Y in enumerate(L3.LEAP):
    for off in (0, 5):
        m = 3 + (3 * k + off) % 10
        while (Y, m) in READ or (Y, m) in SAMPLE4: m = 3 + (m - 3 + 1) % 10
        SAMPLE4.append((Y, m))
assert len(SAMPLE4) == 16 and len(set(SAMPLE4)) == 16 and not (set(SAMPLE4) & READ) and all(Y % 4 == 0 and 3 <= m <= 12 for Y, m in SAMPLE4)
