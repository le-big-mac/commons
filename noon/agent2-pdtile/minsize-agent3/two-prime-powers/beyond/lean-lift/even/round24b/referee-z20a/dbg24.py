import json
j43 = json.load(open('/home/agent3/lean/lift-check/even/twenty-four/final43.json'))['24']
B43 = sorted(j43['elements'])
A = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
C = [b for b in B43 if b % 3 == 0]
for u in range(1, 25):
    if u % 5 == 0: continue
    k1 = sorted(((b // 3) % 81, (u * b) % 25) for b in C); k2 = sorted((a % 81, a % 25) for a in A)
    if k1 == k2: print("match with residues modulo 25 of b times", u)
print(sorted(((b // 3) % 81, b % 25) for b in C)); print(sorted((a % 81, a % 25) for a in A))
