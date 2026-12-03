# mkasm.py -- writes asm200b.py: asm200.py (unchanged, read only) with the additions of the revision.
a = open('asm200.py').read()
old = "# numbers that the sentences of the source carry: each must stand in the output named\n"
new = r'''
# ---- additions of the revision after the referees' reports
import json
for k, v in json.load(open('rev200.json', encoding='utf-8')).items():
    R['J:' + k] = v
ta = open(BASE + '/below/report-referee-t200-ta.md', encoding='utf-8').read()
tb = open(BASE + '/below/report-referee-t200-tb.md', encoding='utf-8').read()
jt = open(BASE + '/below/j/result.final.md', encoding='utf-8').read()
t26 = open(inputs200.F_T26, encoding='utf-8').read()


def once(text, q, least_only=False):
    n = text.count(q)
    assert (n >= 1 if least_only else n == 1), (n, q[:70])
    return q


R['QTA'] = once(ta, 'In my part the text stands as given: my own program (the one that gave the smaller table, carried on) gives every number of both statements from eighteen to two hundred, and X(m)²·m < 4^m holds in integers at each of the 88 even sizes in (I\\*) and in (I°).')
R['QTB'] = once(tb, 'The text stands in my part, as a GIVEN statement in both forms: my own program gives every number of both number files at every size from 18 to 200 and each of the 233836 rows of each row file, and no size fails to close.')
R['QTAROWS'] = once(ta, 'Every row of both number files and every one of the 233836 rows of each row file equals mine in the row\'s number; 2480 rows per statement differ only in how one number is split between E and "II other".')
once(ta, 'E + II is the same in each')
once(ta, 'My program is one more reading of R that agrees; it does not test R.')
once(ta, 'so a reader beyond 200 should expect the top row of (I\\*) to change')
once(tb, 'which only the transfer uses')
once(tb, 'sa does not say that', least_only=True)
once(tb, 'By sa, referee sac\'s own program gave the same numbers at every even m from 10 to 200')
once(tb, 'traced by nobody', least_only=True)
once(tb, '0.97459 to 0.98456')
R['QTBCAV'] = once(tb, 'T20\'s Lemma N20 and N24\'s Lemma N24 themselves name the smaller lemma numbers in their "Given" lines, so this is lighter in what the table takes, not in what stands under it.')
R['QSATHA1'] = cut(sa, "|N′(B)| being even (J's text, (J3)):", "**|N′(B)| ≤ NP\\*(m) := 2·⌊2^(m−1)·U(m)⌋.**", 'thA1').replace('**', '')
R['QSATHA2'] = cut(sa, "Without `kpairs/p2`'s Lemma J (ii) and Lemma J′ (and then without Lemma A4): **|N′(B)| ≤ 2^m·U°(m)**", "**NP°(m) := 2·⌊2^(m−1)·U°(m)⌋.**", 'thA2').replace('**', '')
R['QSATHB'] = cut(sa, "Theorem A; the program `sanum2.py` with `salib.py`", "asserts the strict inequalities of (a))", 'thB')
once(sa, 'by program, exact fractions', least_only=True)
R['QSATBB'] = once(sa, 'For every even m with 10 ≤ m ≤ 200 the number NP°(m) is the one in `np-star.tsv` (column "NP° (without Lemma J, J′)")')
R['QSATAIL'] = cut(sa, "the tail of the limit texts: the patterns with N(d\\*) > 33 have", "it is quoted by P1's Corollary 3 (ii) in the combination text", 'tail')
for q in ('rests on a constant x < 0.5783 of a text that I did not open', 'formed again here', 'stands in neither of the two texts', '[m ≥ 38]·0.0000287'):
    once(sa, q, least_only=True)
R['QSAJ3'] = once(sa, 'From (J3): that N′(B) is closed under negating all signs.')
once(sa, 'Its (F2). From (J3): that N′(B) is closed under negating all signs.')
R['QSANOV'] = once(sa, 'I do NOT use its Theorem J or Theorem V of the combination text: no constant of K_same enters this text.')
R['QSASAC'] = once(sa, "By its report referee sac's own program, written from the words of Theorem A and Proposition A7, gave the numbers of the text as returned at every even m from 10 to 200.")
R['QSASTAY'] = once(sa, 'those numbers stay; mine are bounds')
R['QSANONE'] = once(sa, 'the row NP°(m) rests on none of this')
R['QSAJJ'] = cut(sa, '**Lemma J (ii) and Lemma J′ carry their own "Given" lines**', 'not increasing from m = 4 on"', 'JJ').replace('**', '')
flat = sa.replace('\n', ' ')
R['NNPC'] = str(flat.count('NP°'))
R['NLENPC'] = str(flat.count('≤ NP°'))
assert R['NNPC'] == '36' and R['NLENPC'] == '0'
R['QRH'] = once(r, '(H) Bad(A), N(A), N′(A) are closed under negating all signs, and negation has no fixed point.')
R['QRHP'] = once(r, '(H): the sum changes its sign; −ε ≠ ε.')
R['QRHALVES'] = once(r, 'since |N(A)| and |N′(A)| are even ((H)), an odd NU(r) or NP(r) may also be lowered by one')
R['QR2'] = once(r, 'statements of refereed texts, each read by one referee by its own last part')
R['QJ3'] = once(jt, 'N′(B) is closed under negating all signs and no signing is its own negative, so |N′(B)| is even')
R['QJ3G'] = once(jt, "For the even number in (J3): that N′(B) is closed under negating all signs (T24's (H); proved again in a line in part 3).")
R['QT26J18'] = cut(t26, '"the values β(2), …, β(17), which T18 takes', '(none is joined; […])"', 'J18')
R['QT26CRED'] = cut(t26, 'Statement (I): by the coordinator\'s message the question which lighter "Given"', 'the restatement in two statements and its proof.', 'cred')
R['QT26TR'] = once(t26, 'none of the eight takes β(18), β(20), β(22), β(24) or a table\'s number for eighteen or more elements, by name or through a statement that its "Given" names')
R['QT26V'] = once(t26, 'GIVEN Theorem V (a) and (b) of the combination text of kpairs', least_only=True)
once(t26, 'its "Given" is referee tb\'s "form C"')
once(t26, 'Theorem V (a) under J\'s numbers, which is another footing altogether', least_only=True)
ret = open('result.as-returned.md', encoding='utf-8').read()
m0 = re.findall(r'this text was put together at ([0-9:]+ UTC on [0-9-]+)\.', ret)
assert len(m0) == 1
R['DATE0'] = m0[0]
R['STAMPREV'] = datetime.datetime.fromtimestamp(os.path.getmtime('look1.py'), datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')
assert '0.97420' in open('numbers-200-circ.tsv').read()
NEWTOK = ['largest share 0.97802 at 30', 'largest share 0.98875 at 30', 'largest share 0.99049 at 40', 'largest share 0.99240 at 40',
          'largest share 0.99413 at 40', 'largest share 0.99528 at 30', 'largest share 0.99910 at 40', 'largest share 1.00323 at 40',
          'largest share 0.99455 at 36', 'largest share 1.00155 at 30', 'largest share 0.99440 at 40', 'largest share 0.99858 at 36',
          'largest share 1.00200 at 34', '0.254882', '0.6245', '0.2525', 'does NOT close at [40, 42]', 'does NOT close at [30]',
          'does NOT close at [34]', '0.200148', '0.94901', 'rec2 started at 18 gives the two files of numbers: asserted']
body = open('rev200.out', encoding='utf-8').read()
for t in NEWTOK:
    assert t in body, ('token not in rev200.out', t)
assert abs((0.254882 - 0.200149) - 0.0547) < 0.00005
# numbers that the sentences of the source carry: each must stand in the output named
'''
assert a.count(old) == 1
a = a.replace(old, new)
old = "left = re.findall(r'@@[^@\\n]{1,40}@@', src)\n"
assert a.count(old) == 1, a.count(old)
open('asm200b.py', 'w').write(a)
print('asm200b.py written')
