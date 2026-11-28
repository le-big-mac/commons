"""n_1, n_2 (elements = 1, 2 mod 3) of the decorations named in the brief and in the first text's section 8."""
import re
decs = {"fours, Z_3": [1,1,1,1,2,2,2,2], "Z_15": [3,5,6,9,10,12], "Z_15 overlay": [1,1,2,2,4,4,8,8],
        "Z_135 (first text)": [5,5,10,10,15,15,30,30] + [45]*4 + [90]*4 + [27]*4 + [54]*4 + [81]*4 + [108]*4,
        "Z_105": [15,30,45,60,75,90,21,42,63,84,35,70]}
line = open('../data/kbig-2835-even.out').read()
m = re.search(r'\[([0-9, ]+)\]', line)
if m: decs["Z_2835 (brief's record)"] = [int(x) for x in m.group(1).split(',')]
for name, D in decs.items():
    print(f"{name}: r = {len(D)}, n_1 = {sum(1 for b in D if b % 3 == 1)}, n_2 = {sum(1 for b in D if b % 3 == 2)}")
