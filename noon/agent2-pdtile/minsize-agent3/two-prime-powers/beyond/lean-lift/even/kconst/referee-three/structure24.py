"""Referee: the residues of the two decorations of 24 elements (pairs), read against the text's description."""
def v3(x, cap):
    k = 0
    while k < cap and x % 3 == 0: x //= 3; k += 1
    return k
for L, xs in ((25515, [738, 810, 3672, 5104, 6075, 7296, 9479, 14598, 19686, 19737, 23085, 23490]),
              (127575, [5104, 6075, 9479, 17502, 24840, 26253, 45201, 48600, 102870, 110835, 111555, 125550]),
              (405, [6, 18, 27, 164, 244, 246, 297, 333])):
    print(f"Z_{L}:")
    for x in sorted(xs, key=lambda x: (v3(x, 6), x)):
        k = v3(x, 6); t = (x // 3 ** k) % 3 if k < 6 else 0
        line = f"   {x:7d}: layer of 3: {k + 1 if k < 6 else 'zero mod 729'} (x/3^{k} = {t} mod 3); mod 5: {x % 5}"
        if L % 25 == 0: line += f"; mod 25: {x % 25}"
        if L % 7 == 0: line += f"; mod 7: {x % 7}"
        print(line)
