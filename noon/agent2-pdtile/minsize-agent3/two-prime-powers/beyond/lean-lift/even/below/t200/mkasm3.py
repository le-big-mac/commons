# mkasm3.py -- writes asm200c.py: asm200b.py (unchanged) with the additions of the last replacements.
a = open('asm200b.py').read()
old = "# numbers that the sentences of the source carry: each must stand in the output named\n"
new = r'''
# ---- additions of the last replacements after the second looks
for k, v in json.load(open('last200.json', encoding='utf-8')).items():
    R['K:' + k] = v
assert R['K:XMAX200'] == '0.254881' and R['K:XMAX150'] == '0.255404' and R['K:XMAXfalls'] == 'yes'
ta2 = open(BASE + '/below/report-referee-t200-ta-2.md', encoding='utf-8').read()
tb2 = open(BASE + '/below/report-referee-t200-tb-2.md', encoding='utf-8').read()
R['Q2TA'] = once(ta2, 'The step (ii′) is whole as written, every number that the revision added comes out by my program, and no number or clause of (a), (b), (c) changed.')
R['Q2TB'] = once(tb2, 'All five of my changes are made as asked, the new step (ii′) is whole at its sources, and no number has moved.')
R['Q2TBSAME'] = once(tb2, 'These are the same set for every multiset on an odd modulus')
R['Q2TBWIDE'] = once(tb2, 'My first report\'s "rests on least" was too wide.')
R['Q2TBN24'] = cut(tb2, 'for N24 the smaller lemma numbers stand not in', "T16's Lemma N16 (e)", 'N24').replace('\\|', '|')
R['Q2TAROUND'] = once(ta2, 'This is my own rounding to the nearest, carried over from my first report.')
R['Q2TAL'] = once(ta2, 'The new clauses of Remark L and the list in part 7 read rightly.')
R['Q2TAEXP'] = once(ta2, 'Every size from 202 to 300 closes in both.')
once(ta2, 'should be expected to change beyond 200 if NP\\*(m)/Z(m) stays near 0.0117')
once(ta2, 'In (I\\*) the row (m − 4, 2, 2) then takes the top at 244. In (I°) O/Z is 0.199915 at 300.')
once(ta2, '0.001285, 0.001058, 0.000885, 0.000704, 0.000553, 0.000436')
once(tb2, 'by 0.000001 (at 200) up to 0.000063 (at 174)')
R['Q1TAFACT'] = once(ta, 'Each closing value was confirmed by a full run to 200.')
R['QSATAIL1'] = once(sa, 'rests on a constant x < 0.5783 of a text that I did not open', least_only=True)
R['QSASAC2'] = once(sa, 'Its own program compared every column of my table at every even size from 10 to 200 and found no difference')
R['QSANONUM'] = once(sa, 'No number of `np-star.tsv` was changed after the second looks.')
R['QSACOMB'] = once(sa, 'read whole, used for nothing but item 6')
R['QJVX'] = once(jt, 'Of role P1, Theorem V needs Lemma X and Theorem 1 only')
R['QJVA'] = once(jt, "So (a) is a line of P2's statement that is read as an inequality by P2's referee at its second look, and its number is a sum made by P2's program")
R['QRNDEF'] = once(r, 'bad at some e | n prime to 3 (e = 1 included)', least_only=True)
look2 = open('result.as-at-second-look.md', encoding='utf-8').read()
m1 = re.findall(r'and put together again at ([0-9:]+ UTC on [0-9-]+)\.', look2)
assert len(m1) == 1
R['DATE1'] = m1[0]
R['STAMPLAST'] = datetime.datetime.fromtimestamp(os.path.getmtime('look4.py'), datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')
lastout = open('last200.out', encoding='utf-8').read()
for t in ('least 0.000001 at 200, largest 0.000063 at 174', 'first size from 202 on with the top row (m − 4, 2, 2): 244', 'O(300)/Z(300) = 0.199915',
          '0.001285, 0.001058, 0.000885, 0.000704, 0.000553, 0.000436', 'does not fall: 164, 196'):
    assert t in lastout, ('token not in last200.out', t)
assert R['K:star:EXPFAILS'] == 'none' and R['K:circ:EXPFAILS'] == 'none' and R['K:star:EXPFIRST'] == '244' and R['K:FIXN'] == '16'
assert abs((0.254881 - 0.200149) - 0.0547) < 0.00005 and 0.254881 - 0.200149 >= 0.0547
# numbers that the sentences of the source carry: each must stand in the output named
'''
assert a.count(old) == 1
a = a.replace(old, new)
open('asm200c.py', 'w').write(a)
print('asm200c.py written')
