"""agent3, 8 Dec 2026.  For a second sheet on the node's column against Bianchini's table (expectations-node-table-2.md),
on months that nobody has read.  The first sheet's count showed, afterwards, that the print of 1495 has three faulty
numbers in the node's table of years, which the almanac does not follow (they touch 1485, 1490, 1494 and 1505), and
that four years (1482, 1486, 1499, 1501) stand apart from the rest.  The sample: for each of the other 24 years
("ordinary") one month not read or looked at before; for each of the four odd years two such months, the earliest
from March on and the latest up to November.  The months already read are those of the five samples of the node's
study; the months looked at before are that study's list (node_lib_4.LOOKS) and those found since by the referee
and by me in earlier work: February 1486 (five rows, 6 December), August and November 1498 and February 1503 (one
cell each, remarked by readers of other columns in Ratdolt's printings)."""
import sys
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T
L, L1, L3, L4, L5, L6 = T.L, T.L1, T.L3, T.L4, T.L5, T.L6
FAULTY = (1485, 1490, 1494, 1505); ODD = (1482, 1486, 1499, 1501); ORDINARY = [Y for Y in range(1475, 1507) if Y not in FAULTY + ODD]
READ = set(L1.SAMPLE) | set(L3.SAMPLE2) | set(L4.SAMPLE3) | set(L5.SAMPLE4) | set(L6.SAMPLE5); SEEN = set(L4.LOOKS) | {(1486, 2), (1498, 8), (1498, 11), (1503, 2)}
free = lambda Y: [m for m in range(1, 13) if (Y, m) not in READ and (Y, m) not in SEEN]
SAMPLE_ORD = []
for Y in ORDINARY:
    f = free(Y); assert len(f) >= 4, (Y, f); SAMPLE_ORD.append((Y, f[((Y - 1475) * 5) % len(f)]))          # the unread months of the year in order; the one at five times the year's number, counted round
SAMPLE_ODD = []
for Y in ODD:
    f = free(Y); early = min(m for m in f if m >= 3); late = max(m for m in f if m <= 11); assert early < late; SAMPLE_ODD += [(Y, early), (Y, late)]
SAMPLE6 = SAMPLE_ORD + SAMPLE_ODD
assert len(ORDINARY) == 24 and len(SAMPLE_ORD) == 24 and len(SAMPLE_ODD) == 8 and len(set(SAMPLE6)) == 32 and not (set(SAMPLE6) & READ) and not (set(SAMPLE6) & SEEN)
assert all(not (set(T.compose(Y - 1 - 1440, T.YEAR_ROWS)) & {4, 9, 13}) for Y in ORDINARY + list(ODD)) and all(set(T.compose(Y - 1 - 1440, T.YEAR_ROWS)) & {4, 9, 13} for Y in FAULTY)          # none of the sample's years takes a faulty row; each of the four left out does
if __name__ == '__main__':
    print('ordinary:', SAMPLE_ORD); print('odd:', SAMPLE_ODD)
