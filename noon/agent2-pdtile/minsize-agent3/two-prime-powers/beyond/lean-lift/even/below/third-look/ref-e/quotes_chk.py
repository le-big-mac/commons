# checks the quotations and counts of the changed sentences at their sources (line breaks taken out)
import re, hashlib
EV='/home/agent3/lean/lift-check/even/'
P=dict(E=EV+'below/e/result.final.md', E2=EV+'below/e/result.as-at-second-look.md', Er=EV+'below/e/result.as-returned.md',
 R=EV+'below/r/result.final.md', T200=EV+'below/t200/result.final.md', N=EV+'below/n1/result.final.md', L1=EV+'below/l1/result.final.md',
 T24=EV+'round24e/t24/result.final.md', T26=EV+'below/t26/result.final.md', R3=EV+'root/three/result.md',
 L2a=EV+'below/l2a/result.final.md', L2b=EV+'below/l2b/result.final.md', SA=EV+'below/sa/result.final.md', BR=EV+'root/brief-root.md',
 MSG2=EV+'below/message-e-last.txt', EA2=EV+'below/report-referee-ea-2.md', EB2=EV+'below/report-referee-eb-2.md',
 EA1=EV+'below/report-referee-ea.md', EB1=EV+'below/report-referee-eb.md',
 L2AA2=EV+'below/report-referee-l2aa-2.md', L2BA2=EV+'below/report-referee-l2ba-2.md',
 L2a2=EV+'below/l2a/result.as-at-second-look.md', L2b2=EV+'below/l2b/result.as-at-second-look.md')
def flat(s): return re.sub(r'\s+',' ',s)
T={k:flat(open(v,encoding='utf-8').read()) for k,v in P.items()}
def n(src,s): return T[src].count(flat(s))
Q=[
('MSG2','The joining still stands in my part, and every quotation of Theorem L is now word for word from the two final files.'),
('EA2','The joining still stands in my part, and every quotation of Theorem L is now word for word from the two final files.'),
('MSG2','The revised text stands in my part. Corollary E3 holds by my own program at every size and E1 follows from either final text alone; six changes are required, all wording, credits and what is told as given, and none touches a statement.'),
('EB2','The revised text stands in my part. Corollary E3 holds by my own program at every size and E1 follows from either final text alone; six changes are required, all wording, credits and what is told as given, and none touches a statement.'),
('MSG2','Each second look was short: by my files the reports came back 11 and 10 minutes after the referees were asked'),
('L2AA2',"The N′ clause is right: N's words stand once in its final text, and a signing of sum other than 0 is not bad at 1."),
('L2BA2',"**(G3), N′:** right. The quotation stands in N's part 1, and a signing whose signs do not add up to 0 is not bad at 1, so the two sets are the same."),
('BR','So with β(m) := the supremum, over all ODD n′ and all multisets of m elements of Z_(n′), of the share of bad signings, every multiset of m elements on every Z_n has a share of good signings of at least 1 − 2·β(m).'),
('L2b','three parts by programs of my own in exact integers and fractions'),
('T200','all else of (3\\*) stays as sa lists it'),
('T200',"Of (J3) sa takes only the evenness, and for NP°(m) the step (ii′) takes the evenness from R's (H)"),
('EB2',"the sizes 18 to 24 need T200's (1), of (2) R's Statement 2 with Remark O7, and (4), but neither R's Statement 3 nor sa"),
('EB1','Size 25 needs Statement 3 (U(25)) and not sa. sa enters at 26.'),
('R','*A single element* has no bad signing (its sum is ± a root of unity)'),
('R','**Remark F4 (four elements). ADDED AFTER THE REPORTS: referee ra\'s argument (its part "What is missing among what the statements rest on"), by its report its own and unread; written out and checked line by line by me; read at the second looks by referee ra, who finds it as it drew it, and by referee rb, line by line and counted.**'),
('BR','**Theorem Q** (last night; three computer-assisted proofs, each passed by a referee of its own; not in Lean). β(m) ≤ 3/8 for every m ≥ 3. Exactly: β(3), …, β(8) = 1/4, 3/8, 1/4, 11/32, 7/32, 39/128; β(m) ≤ 1/4 for odd m ≥ 9 and β(m) ≤ 47/128 for even m ≥ 10.'),
('R3','Theorem Q was taken as the brief states it.'),
('L2a','β(m) ≤ (5/4)·c_m < (5/4)·√(2/π)/√m'),
('L2b','β(m) ≤ (5/4)·c_m < (5/4)·√(2/π)/√m'),
('L2a','For every size r ≥ 1, table and hypothesis numbers alike: (U1) O(r) ≤ Z(r)/4 (r even), so b(r) ≤ (5/4)·Z(r); (U2) b(r) ≤ (4/5)·M(r) (r odd)'),
('L2b',"θ\\* := the largest b_s/Z(s) over the even s ≤ 200 and 5/4: the table's largest is 1.249170, at 40, so **θ\\* = 5/4**; **w\\* = 0.8** (the largest b_s/M(s) over the odd s, at 5 and 7; above 200: 3/4)"),
('EB1','β(m)·√m < (5/4)·√(2/π) < 0.997356 for every m ≥ 1'),
('EB1','c_m ≤ β(m) ≤ (5/4)·c_m'),
('EB2','From below, my counts meet 8 at five elements (Z_15); at seven they reach 26 (Z_15) and 22 (Z_21), not 28.'),
('R3','Ψ(5) = β(5) = 1/4: Theorem 1 is attained there, at m = 5 by {0, 6, 12, 13, 14} on Z_15'),
('BR','has a share of good signings of at least 1 − 2·β(m)'),
('BR','(Then on every Z_n at least 1 − 2C/√m of the signings are good: the share of good signings tends to 1 as the multiset grows, uniformly.)'),
('BR','**Corollary U** (refereed; in Lean in my copy). Write n = 2^k·n′ with n′ odd. For every multiset B on Z_n the number of signings bad on Z_n is at most twice the number of signings of B mod n′ that are bad on Z_(n′).'),
('EB2','the bound (5/4)·c_m·√m stays below 0.997355 up to m = 355688 and is at or above it at m = 355690'),
('L1','h·g(h)² rises strictly with h'),
('E2','What I changed and added now has been read by nobody'),
('E2','At the even m from 6 to 16 there is nothing between E2 and the given numbers'),
('EB2',"the comparison behind the second is text a's (U1)"),
('EA2','three more comparisons (two on the table, one for the constant'),
('EA2','Both lines are unchanged since those looks.'),
('L2a',"(N's N′(B) is R's: part 3.2.)"),
('L2a2',"(N's N′(B) is R's: part 3.2.)"),
('L2b','a signing whose signs do not add up to 0 is not bad at 1'),
('L2b2','a signing whose signs do not add up to 0 is not bad at 1'),
('R','a bad signing of two elements has opposite signs (proved in part 3)'),
('T200','Bad(B) is the disjoint union of F_0(B), which has exactly Z(m) signings (each is bad at 1), and Bad(B) \\ F_0.'),
('BR','The rate cannot be better: m copies of one element (m even) have exactly c_m ≈ 0.80/√m bad signings (the signs add up to 0)'),
]
for src,s in Q:
    c=n(src,s); print('QUOTE', src, c, 'in E final:', n('E',s), '|', s[:90])
# all of these quotations stand in the final text?
print()
nine=['R','T200','N','L1','T24','T26','R3','L2a','L2b']
for ph in ['β(m) ≤ (5/4)·c_m','c_m ≤ β(m)','c_m ≤ β','inputs200.out','575c09eb77d7e19142992c2a4033edea5f5e59f250943fa45d2c421d808e2428']:
    print('PLACES',repr(ph),', '.join(f'{k}: {n(k,ph)}' for k in nine))
for k in ['L2a','L2b']:
    t=T[k]
    for m in re.finditer(re.escape('β(m) ≤ (5/4)·c_m'),t):
        print('CTX',k,'…'+t[max(0,m.start()-120):m.start()+140]+'…')
h=hashlib.sha256(open(EV+'below/t200/inputs200.out','rb').read()).hexdigest(); print('HASH inputs200.out',h)
# text b's quoted Given in E: from '> **Theorem L (wide form).**' to the end of its paragraph
e=open(P['E'],encoding='utf-8').read().split('\n')
tb=[l for l in e if l.startswith('> **Theorem L (wide form).**')]; print('text b quoted Given paragraphs',len(tb),'places of inputs200 in it:',tb[0].count('inputs200'))
ta=[l for l in e if l.startswith('> **Theorem L (the wide form).**')]; print('text a quoted block: places of inputs200:',ta[0].count('inputs200'))
# where text b names inputs200.out with the hash
t=T['L2b']
for m in re.finditer('575c09eb',t): print('CTX L2b hash …'+t[max(0,m.start()-300):m.start()+80]+'…')
i1=t.find('## 1'); print('first "## 1" in L2b at',i1,'; hash at',t.find('575c09eb'),'; "**Theorem L (wide form)" at',t.find('**Theorem L (wide form).**'))
for m in re.finditer(r'## \d+\.[^#]{0,60}',t): print('  head',m.start(),m.group(0)[:60])
# (3°) and (3*) as quoted in E: sa's U(m) without the ring
p3o=[l for l in e if l.startswith('> *(3°)')][0]; p3s=[l for l in e if l.startswith("> sa's first sentence")][0]
print('(3°) quote: "U(m)":',p3o.count('U(m)'),' "U°(m)":',p3o.count('U°(m)'),'| (3*) quote: "U(m)":',p3s.count('U(m)'),'"U°(m)":',p3s.count('U°(m)'))
print('(3°) whole in T200 final:',n('T200',p3o[2:]),' (3*) part in T200 final:',n('T200',p3s[2:]))
