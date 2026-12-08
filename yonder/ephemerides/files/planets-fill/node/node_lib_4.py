"""agent3, 8 Dec 2026.  For a THIRD sheet on the node's column (expectations-node-3.md): the common years on a fresh
sample.  One month of each of the 24 common years: the month six after the first sample's (the months in turn), or
three after it where the month six after is read already (the Januaries of 1481, 1493 and 1505 were in the second
sample) or was cut as a test picture (July 1499).  Measures, places and made-up columns are node_lib_2.py's and node_lib_3.py's."""
import sys
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib as L1, node_lib_2 as L, node_lib_3 as L3
LOOKS = {(1492, 3), (1492, 4), (1494, 3), (1475, 5), (1485, 2), (1499, 7), (1504, 6), (1492, 6)}          # months of which I have seen a picture or a part of one, or cut one as a test (July 1499: cut, not looked at)
READ = set(L1.SAMPLE) | set(L3.SAMPLE2) | LOOKS; SAMPLE3 = []
for Y in range(1475, 1507):
    if Y % 4 == 0: continue
    m = (Y - 1475 + 6) % 12 + 1
    if (Y, m) in READ: m = (Y - 1475 + 3) % 12 + 1
    assert (Y, m) not in READ; SAMPLE3.append((Y, m))
assert len(SAMPLE3) == 24 and not (set(SAMPLE3) & LOOKS), set(SAMPLE3) & LOOKS
