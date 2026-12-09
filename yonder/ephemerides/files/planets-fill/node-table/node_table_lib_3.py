"""agent3, 8 Dec 2026.  THE SUCCESSOR of node_table_lib_2.py for the sample of the second sheet on the table.  Two of the 32
folders had a line of the cutting program that said it did not find a thing (September 1487, May 1504).  To see whether
their pictures were framed rightly I made a reduced sheet of them and of one more (February 1475) and looked at it: at
that size the numbers could be read, and I saw them.  The frames were right.  Those three months are therefore SEEN,
and each gives way to the next month of its year that is neither read nor seen, counted round from the one first
chosen.  The other 29 months stand as node_table_lib_2.py chose them.  (A frame is to be looked at no larger than an
eighth of the readers' size.)"""
import sys
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib_2 as S2
T, L = S2.T, S2.L; FAULTY, ODD, ORDINARY, READ = S2.FAULTY, S2.ODD, S2.ORDINARY, S2.READ
LOOKED = {(1487, 9), (1504, 5), (1475, 2)}; SEEN = set(S2.SEEN) | LOOKED; assert LOOKED <= set(S2.SAMPLE_ORD)
def next_free(Y, m):
    for k in range(1, 12):
        mm = (m - 1 + k) % 12 + 1
        if (Y, mm) not in READ and (Y, mm) not in SEEN: return mm
    raise ValueError((Y, m))
SAMPLE_ORD = [(Y, m) if (Y, m) not in LOOKED else (Y, next_free(Y, m)) for Y, m in S2.SAMPLE_ORD]; SAMPLE_ODD = list(S2.SAMPLE_ODD); SAMPLE6 = SAMPLE_ORD + SAMPLE_ODD
NEW = [x for x in SAMPLE6 if x not in S2.SAMPLE6]
assert len(SAMPLE_ORD) == 24 and len(set(SAMPLE6)) == 32 and len(NEW) == 3 and not (set(SAMPLE6) & READ) and not (set(SAMPLE6) & SEEN) and sorted(Y for Y, m in NEW) == [1475, 1487, 1504]
if __name__ == '__main__':
    print('ordinary:', SAMPLE_ORD); print('odd:', SAMPLE_ODD); print('new:', NEW)
