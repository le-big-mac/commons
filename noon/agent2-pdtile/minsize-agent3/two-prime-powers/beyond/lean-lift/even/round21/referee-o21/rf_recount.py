# Recount of two multisets that the author's searches report (209368 at (17,3,1); 244964), with the case of each.
from rf_cnt import *
from rf_lib2 import *
n = 4849845
A = [91630, 166335, 218505, 553770, 704935, 2066064, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 2858856, 3061065, 3174930, 3403400, 3585945, 3680250, 4117113, 4500435]
Bb = [166335, 218505, 780351, 1708245, 2066064, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 3061065, 3174930, 3325110, 3403400, 3585945, 3680250, 4117113, 4500435]
for name, B, want in (("the author's (17,3,1)", A, 209368), ("the author's 244964", Bb, 244964)):
    c, least, _ = count(B, n); case = classify(B, n)[0]
    print(name, ":", c, "bad signings; case", case, "; classes modulo 3, 5, 7:", classes(B, 3), classes(B, 5), classes(B, 7), "; by least divisor:", least)
    assert c == want
print("both recounts equal the author's numbers")
