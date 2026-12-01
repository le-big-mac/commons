s = open('search16b.py').read()
old = """        if ev2[1] > 0: assert ev2[1] <= 70 and ev2[0] <= ev2[1] + 8, ("N16 (a)/(e)", ev2)
    return ev2"""
new = """        if ev2[1] > 0: assert ev2[1] <= 70 and ev2[0] <= ev2[1] + 8, ("N16 (a)/(e)", ev2)
    if ev2[1] > 0 and ev2[0] > ev2[1] + 8:
        evx = evaluate(state, verify=True)
        assert evx[0] <= evx[1] + 8, ("N_5 NOT EMPTY AND MORE THAN 8 OUTSIDE IT", evx)
    if ev2[1] > 0:
        global diffmax
        diffmax = max(diffmax, ev2[0] - ev2[1])
    return ev2"""
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "t0 = time.time(); evals = 0; starts = 0"
assert s.count(old2) == 1
s = s.replace(old2, "t0 = time.time(); evals = 0; starts = 0; diffmax = -1")
old3 = "for k, v in bestby.items(): print(\"largest |N'| met,\", k, \":\", v[0], v[1])"
assert s.count(old3) == 1
s = s.replace(old3, old3 + "\nprint(\"ASSERTED for every multiset with N_5 not empty (large or not): |N'| <= |N_5| + 8; the largest |N'| - |N_5| met:\", diffmax)")
open('search16c.py', 'w').write(s)
print("search16c.py written")
