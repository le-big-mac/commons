# Referee's recount of the map's best multiset of the row (the start of the author's walk A), on Z_8505.
from lib888 import analyse
from run888 import classes_of
M1 = [729, 729, 1216, 1216, 1460, 1460, 2673, 2673, 2683, 2683, 3646, 3646, 3647, 3647, 4889, 4889, 4916, 4916, 5352, 5352, 5608, 5608, 8265, 8265]
r = analyse(classes_of(M1, 8505), 8505, name="M1 (the map's best of the row)")
assert r["bad"] == 3189390 and r["S"] == 904 and r["III"] == 57248 and r["N"] == 30920
print("as the map and the text have it (asserted): 3189390; S' 904, III 57248, N' 30920")
