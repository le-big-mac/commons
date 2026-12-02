# Referee's recount of the multiset with the largest |S'| of the author's battery (Z_735; the author's output has |S'| = 1374).
from lib888 import analyse
from run888 import classes_of
B = [79, 82, 82, 92, 92, 131, 141, 208, 275, 275, 288, 327, 355, 373, 376, 404, 425, 435, 523, 533, 582, 582, 582, 729]
r = analyse(classes_of(B, 735), 735, name="the author's battery multiset on Z_735")
assert r["S"] == 1374
print("|S'| = 1374 as in the author's battery-5.out (asserted)")
