s = open('t_s.py').read()
old = s[s.index("    seen = set(); todo = []\n    for kX in comps(6):"):s.index("    print(\"   distributions up to the order")]
new = """    seen = set(); todo = []
    for kX in comps(6):
        for kY in comps(3):
            for kZ in comps(3):
                c1 = tuple(sorted(zip(kX, kY, kZ))); c2 = tuple(sorted(zip(kX, kZ, kY))); best = min(c1, c2)
                if best not in seen:
                    seen.add(best); todo.append(tuple(tuple(col[t] for col in best) for t in range(3)))
    if cnt < 0:          # only the distributions in which B meets all five classes (the heavy lists), every (-COUNT)-th
        todo = [t for t in todo if all(a + b + c > 0 for a, b, c in zip(*t))]; cnt = -cnt
"""
s = s.replace(old, new)
open('t_s.py', 'w').write(s)
