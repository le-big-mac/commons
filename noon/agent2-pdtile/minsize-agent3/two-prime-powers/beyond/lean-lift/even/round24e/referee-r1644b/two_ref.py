# Referee: the term 2 of Lemma S (a). For every list and every placement with y and z even and proper: is there a placement in which one union
# is (4,4,4,4,4) and the other is not a list of H20 (the only case in which my argument needs the term)?  And the column "both unions heavy" without the term.
exec(open('tab_ref.py').read().split("print('== as the text")[0])
need = 0; nboth = 0
for s, n24 in LISTS:
    best = -1; best2 = -1
    for y in comps:
        for z in comps:
            if any(y[t] + z[t] > s[t] for t in range(5)): continue
            if not (evp(y, s) and evp(z, s)): continue
            nboth += 1
            a = srt(tuple(s[t]-z[t] for t in range(5))); a2 = srt(tuple(s[t]-y[t] for t in range(5)))
            four = (4,4,4,4,4)
            if (a == four and a2 not in H20) or (a2 == four and a not in H20): need += 1
            e = 512 if (a in H20 or a2 in H20) else 768
            b0 = Fval(s, y, z) + e + 6*tt(a) + 6*tt(a2)
            two = 0 if (a == four and a2 == four) else 2
            best = max(best, b0 + two); best2 = max(best2, b0)
    print(s, 'largest bound with both unions heavy: with the term', best, ' without', best2)
print('placements with y and z even and proper, all lists:', nboth, '; of them with one union (4,4,4,4,4) and the other not of H20:', need)
