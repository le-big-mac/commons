# Referee: Lemma L996 with an odd class of ONE element (the statement allows it): (17,6,1) and (6,5,1), structured at 5 and 7.
from t996 import check, crt
out, fails = [], []
for (x, y) in ((6, 17), (6, 5), (12, 11), (4, 19)):
    for mode in range(4):
        ms = [3, 5, 7]
        if mode == 0:      # X (x-4,1,1,1,1) modulo 5, Y and the single element in the class of the many
            r5 = [0] * (x - 4) + [1, 2, 3, 4] + [0] * y + [0]
            r7 = [0] * (x + y + 1)
        elif mode == 1:    # X in one class, Y with all classes odd modulo 5, the single element in the large class of Y
            r5 = [0] * x + [0] * (y - 4) + [1, 2, 3, 4] + [0]
            r7 = [0] * (x + y + 1)
        elif mode == 2:    # both at once at 5 and 7
            r5 = [0] * (x - 4) + [1, 2, 3, 4] + [0] * y + [0]
            r7 = [0] * x + [0] * (y - 4) + [1, 2, 3, 4] + [0]
        else:
            r5 = [0] * x + [0] * (y - 4) + [1, 2, 3, 4] + [1]
            r7 = [i % 7 for i in range(x)] + [6] * y + [6]
        r3 = [0] * x + [1] * y + [2]
        B = [crt([r3[i], r5[i], r7[i]], ms) for i in range(x + y + 1)]
        r = check(B, 105, 'one single element', out, fails)
        print(r)
print('failures:', len(fails), '; multisets:', len(out))
