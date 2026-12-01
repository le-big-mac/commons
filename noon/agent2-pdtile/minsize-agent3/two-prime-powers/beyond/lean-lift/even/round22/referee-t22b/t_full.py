# The best multiset of every case met by t_rows.py, counted FROM THE DEFINITION: all 4194304 signings of the whole
# multiset, every divisor of the modulus, integer vectors.  Asserted: |III(B) \ F_0| equals the count by pairs; Lemma T
# for B ((R0), II in N(B) for two classes); |N'(B)| <= 8206; bad outside F_0 <= the lemma's row; <= 131498.
# usage: t_full.py ROW JSON [SECONDS]
import sys, json, time
from refcount import *
from rowlib import *
ROW = int(sys.argv[1]); data = json.load(open(sys.argv[2])); SECONDS = float(sys.argv[3]) if len(sys.argv) > 3 else 400
LEMMA = {193: 114692, 175: 100960, 157: 97296}[ROW]
T0 = time.time(); nf = 0; done = 0
top = (-1,)
for name in sorted(data, key=lambda k: -data[k][0]):
    cnt, txt, mine, n, C, K = data[name][:6]
    if time.time() - T0 > SECONDS: break
    B = C + K
    f = full_count(B, n)
    ok = (f["III_out"] == cnt and f["lemT"] and f["R0"] and f["II_in_N"] and f["Np"] <= 8206 and f["III_out"] <= txt
          and f["III_out"] <= LEMMA and f["bad_out"] <= LEMMA + 8206 and f["bad_out"] <= 131498 and f["F0"] == 705432
          and f["bad_out"] <= f["III_out"] + f["Np"])
    nf += (not ok); done += 1
    if f["bad"] > top[0]: top = (f["bad"], n, B)
    print("%-34s Z_%d first split %s: III\\F_0 = %d from the definition (by pairs %d) %s; case number %d; N' = %d; of III\\F_0 in N': %d, outside N': %d; bad outside F_0 = %d; all bad = %d" % (
        name, n, f["sizes"], f["III_out"], cnt, "EQUAL" if f["III_out"] == cnt else "DIFFERENT", txt, f["Np"], f["III_and_Np"], f["III_only"], f["bad_out"], f["bad"]), flush=True)
    if name == sorted(data, key=lambda k: -data[k][0])[0]:
        print("    the multiset: C =", C, " K =", K)
print("ROW", ROW, ":", done, "multisets counted from the definition in", round(time.time() - T0), "seconds; failures:", nf, "; the largest number of bad signings among them:", top[0], "(836930 is the count to beat)")
