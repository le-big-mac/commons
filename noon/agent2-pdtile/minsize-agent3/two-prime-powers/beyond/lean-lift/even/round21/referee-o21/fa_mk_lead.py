# Copy A of the referee: makes fa_test_lead.py from fa_test.py: every multiset gets (17,1^4) modulo 5, and one
# assertion is added: B heavy at 5, the first live level of 7 one full group with a single element holding all of B
# => N_7(B) is the set of the signings bad at 7^l (the argument of Lemma C21 (a) for other structures).
s = open("fa_test.py").read()
old1 = "    r0 = rng.randrange(5)\n    others = [x for x in range(5) if x != r0]\n"
new1 = "    style = rng.choice(['heavy', 'heavyaligned', 'heavyaligned'])\n" + old1
assert s.count(old1) == 1
s = s.replace(old1, new1)
old2 = "        heavy7 = any(s == (15, 1, 1, 1, 1, 1, 1) for s, _ in fgs)\n"
new2 = ("        if 5 in fac and heavy5 and len(fgs) == 1 and 1 in fgs[0][0] and len(fgs[0][1]) == 21:\n"
        "            stats['LEAD: heavy at 5, one full group of 7 with a single element and all of B'] += 1\n"
        "            assert c2(Nq[7]) == c2(bad[7 ** l]), ('the lead fails', fgs[0][0], n, B)\n"
        "            if fgs[0][0] not in ((15, 1, 1, 1, 1, 1, 1), (13, 3, 1, 1, 1, 1, 1)):\n"
        "                note('LEAD: N7 for another shape', c2(Nq[7]), (fgs[0][0], n))\n"
        "            if fgs[0][0] == (11, 5, 1, 1, 1, 1, 1):\n"
        "                stats['LEAD: of them (11,5,1^5)'] += 1\n"
        "        if 5 in fac and heavy5 and not any(s == (15, 1, 1, 1, 1, 1, 1) or s == (13, 3, 1, 1, 1, 1, 1) for s, _ in fgs):\n"
        "            stats['LEAD: heavy at 5, not heavy at 7, not (13,3,1^5)'] += 1\n"
        "            assert c2(Nq[7]) <= 9240, ('the lead fails: above 9240', c2(Nq[7]), fgs, n, B)\n"
        "            note('LEAD: N7, heavy at 5, another structure of 7', c2(Nq[7]), (fgs[0][0], 21 - len(fgs[0][1]), n))\n") + old2
assert s.count(old2) == 1
s = s.replace(old2, new2)
open("fa_test_lead.py", "w").write(s)
print("written fa_test_lead.py")
