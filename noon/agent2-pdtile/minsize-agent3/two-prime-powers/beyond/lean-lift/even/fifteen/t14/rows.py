"""T14.  The table of Theorem A14: for each 3-split the proved bounds for II \\ F_0 and III \\ F_0, and the whole beyond F_0.
For two classes II \\ F_0 lies in N'(B) and is not added.  For (10,2,2): 420 + 8 + 152 + 34 (see the proof)."""
NP = 34
ROWS = {
 (14,): (0, 0), (13, 1): (0, 0), (12, 2): (16, 308), (11, 3): (0, 468), (10, 4): (12, 240), (9, 5): (52, 570), (8, 6): (0, 316),
 (7, 7): (64, 462), (12, 1, 1): (330, 0), (11, 2, 1): (0, 0), (10, 3, 1): (276, 0), (10, 2, 2): (436, 160), (9, 4, 1): (254, 0),
 (9, 3, 2): (176, 252), (8, 5, 1): (260, 0), (8, 4, 2): (460, 96), (8, 3, 3): (276, 172), (7, 6, 1): (280, 0), (7, 5, 2): (104, 256),
 (7, 4, 3): (312, 216), (6, 6, 2): (450, 120), (6, 5, 3): (260, 232), (6, 4, 4): (494, 72), (5, 5, 4): (338, 192)}
def total(split):
    II, III = ROWS[split]
    if len(split) == 2: return III + NP
    if split == (10, 2, 2): return 420 + 8 + 152 + NP
    return II + III + NP
if __name__ == '__main__':
    assert len(ROWS) == 24 and all(sum(s) == 14 for s in ROWS)
    for s in sorted(ROWS, reverse=True): print('| %s | %d | %d | %d |' % (s, ROWS[s][0], ROWS[s][1], total(s)))
    mx = max(total(s) for s in ROWS); print('rows', len(ROWS), 'largest:', mx, [s for s in ROWS if total(s) == mx], 'second:', sorted(set(total(s) for s in ROWS))[-2])
