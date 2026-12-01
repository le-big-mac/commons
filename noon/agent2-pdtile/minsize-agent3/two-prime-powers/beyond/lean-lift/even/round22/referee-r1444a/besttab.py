# the largest values met in my climbs, by 3-split, against T14's columns and the caps of Statement Z14
import sys, json, ast
from zz14lib import T14, zcap
best = {}; bII = {}; bIII = {}
nviol = 0
for f in sys.argv[1:]:
    J = json.load(open(f))
    nviol += len(J["viol"])
    for name, tgt in (("best", best), ("bestII", bII), ("bestIII", bIII)):
        for s, (v, n, B) in J[name].items():
            s = ast.literal_eval(s)
            if s not in tgt or v > tgt[s][0]:
                tgt[s] = (v, n, B)
print("violations recorded in the json files:", nviol)
print("3-split | cap of Z14 | largest |Z_0| met (modulus) | II \\ F_0: met / column | III \\ F_0: met / column")
for s in sorted(best, key=lambda s: (-zcap(s), s)):
    print(s, "|", zcap(s), "|", best[s][0], "(Z_%d)" % best[s][1], "|", bII[s][0], "/", T14[s][0], "|", bIII[s][0], "/", T14[s][1])
print("multisets with the largest |Z_0| in the 3-splits with a class of one element:")
for s in sorted(best):
    if 1 in s and best[s][0] > 0:
        print("  ", s, best[s][0], "Z_%d" % best[s][1], best[s][2])
for s in ((9, 5), (5, 5, 4), (7, 4, 3), (11, 3), (7, 7), (6, 5, 3)):
    if s in best:
        print("  ", s, best[s][0], "Z_%d" % best[s][1], best[s][2])
