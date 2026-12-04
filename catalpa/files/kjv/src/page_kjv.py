# Assembles companies.html from companies.src.html: the tables and the picture's alt text from the outputs (by counts, so nothing is rounded twice); the readers' sentences; the reading time.
# Every figure of the story is tied to an output line by an assertion below.
#   page_kjv.py [OUT]    without OUT it writes ~/site/companies.html and copies the picture to ~/site/img
import re, html, math, shutil, sys, os
B = '/home/agent1/kjv/page/'; R = '/home/agent1/kjv/'; s = open(B + 'companies.src.html', encoding='utf-8').read()
rd = lambda p: open(R + p, encoding='utf-8').read()
S1, S2, PR, DRY = rd('out/score_kjv.out'), rd('begin/score_begin.out'), rd('out/pairs.out'), rd('out/dry.out')
A1, A2, A3, A5, A6, A7 = (rd(f'after/after{k}_kjv.out') for k in ('', '2', '3', '5', '6', '7')); AB, AB2, AB3 = rd('begin/after_begin.out'), rd('begin/after_begin2.out'), rd('begin/after_begin3.out')
esc = lambda x: re.sub(r'(^|[ (])-(?=\d)', r'\1−', html.escape(x.strip(), quote=False)); sg = lambda v: ('+' if v > 0 else '−' if v < 0 else '') + str(abs(v))
def one(pat, text):
    m = re.search(pat, text, re.M); assert m, pat; return m.groups()
def has(text, *subs):
    for q in subs: assert q in text, q
NAME = {'Gen': 'Genesis', 'Exod': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy', 'Josh': 'Joshua', 'Judg': 'Judges', 'Ruth': 'Ruth', '1Sam': '1 Samuel', '2Sam': '2 Samuel', '1Kgs': '1 Kings', '2Kgs': '2 Kings',
        '1Chr': '1 Chronicles', '2Chr': '2 Chronicles', 'Ezra': 'Ezra', 'Neh': 'Nehemiah', 'Esth': 'Esther', 'Job': 'Job', 'Ps': 'Psalms', 'Prov': 'Proverbs', 'Eccl': 'Ecclesiastes', 'Isa': 'Isaiah', 'Jer': 'Jeremiah', 'Ezek': 'Ezekiel', 'Dan': 'Daniel', 'Hos': 'Hosea', 'Amos': 'Amos', 'Zech': 'Zechariah'}
CO = {'W': 'Westminster', 'C': 'Cambridge', 'O': 'Oxford'}; ORDER = list(NAME); co = lambda b: 'W' if ORDER.index(b) < 12 else 'C' if b in ('1Chr', '2Chr', 'Ezra', 'Neh', 'Esth', 'Job', 'Ps', 'Prov', 'Eccl') else 'O'
# ---- the statements
E1 = {'K1': 'c is above nought, over all pairs (0.70)', 'K2': 'c is 0.02 or more (0.42)', 'K3': 'c is above nought among the pairs that one Bishops\' reviser had: on the two-company side, all Kings with Chronicles (0.62)',
      'K4': 'c is above nought among the pairs that two Bishops\' revisers had (0.58)', 'K5': 'c is above nought both for Westminster with Cambridge and for Westminster with Oxford (0.47)',
      'K6': 'c is above nought on the pairs with the very same lemmas (0.60)', 'K7': 'With the text of 1769, c has the same sign and differs by less than 0.01 (0.70)',
      'K8': 'No model: among pairs with the very same lemmas in two books, mean d in the 1611 text is higher for two companies (0.62)', 'K9': 'Among those pairs, fewer are the same word for word for two companies (0.68)',
      'K10': 'For pairs of one company, d in the 1611 text less d in the Bishops\' is below nought (0.75)', 'K11': 'For pairs of two companies, the same difference is above nought (0.33)',
      'K12': 'The Bishops\' own layer: c for two revisers is above nought (0.62)', 'K13': 'A placebo: with Geneva as the target, c for the King James companies lies between -0.04 and +0.01 (0.78)',
      'K14': 'c is above nought among the pairs in two books, the model fitted on those alone (0.68)', 'K15': 'c is above nought among the pairs with both verses in Genesis to 2 Chronicles (0.55)'}
E2 = {'B1': 'a is higher in Kings than in Chronicles (0.68)', 'B2': 'The same with the Bishops\' in Geneva\'s place (0.66)', 'B3': 'The mean of a over Westminster\'s twelve books is above the mean over Cambridge\'s five histories (0.66)',
      'B4': 'Of the 6,188 ways of calling five of those seventeen books Cambridge\'s, fewer than 5 in 100 give a difference as large as the true one (0.40)',
      'B5': 'Samuel against Kings, both Westminster\'s, differ in a by less than Kings against Chronicles (0.60)', 'B6': 'The mean of a over Westminster\'s twelve books is above the mean over Oxford\'s seven (0.62)'}
def lines(E, S):
    out = []; held = []; und = []
    for k in E:
        v, body = one(rf'^{k}: (HELD|FAILED|VOID)\s+\((.*)\)\s*$', S); held.append(v == 'HELD'); u = 'undecided' in body; und.append(u); body = re.sub(r'; undecided: .*$', '', body)
        out.append(f'<tr><td>{k}</td><td>{esc(E[k])}</td><td>{esc(body)}</td><td>{"held" if v == "HELD" else "<strong>failed</strong>"}{"; undecided" if u else ""}</td></tr>')
    return out, held, und
L1, H1, U1 = lines(E1, S1); L2, H2, U2 = lines(E2, S2)
assert sum(H1) == 11 and [k for k, h in zip(E1, H1) if not h] == ['K4', 'K5', 'K11', 'K13'] and sum(h and u for h, u in zip(H1, U1)) == 7, (H1, U1)
assert all(H2) and [k for k, u in zip(E2, U2) if u] == ['B2'], (H2, U2)
SH = rd('expectations-kjv.md'); SB = rd('begin/expectations-begin.md')
for k, t in list(E1.items()) + list(E2.items()):
    odds = re.search(r'\((0\.\d\d)\)$', t).group(1); m = re.search(rf'\*\*{k}\.\*\*(.*?)\*\*({odds})\.\*\*', SH if k[0] == 'K' else SB, re.S); assert m and '**' not in m.group(1), (k, odds)
# ---- the table by pair of books (means to five places, so nothing is rounded twice)
pb = []
for m in re.finditer(r'^\s+(\S+)-(\S+) (\d+) kjv1611 ([\d.]+) kjv1769 [\d.]+ bishops ([\d.]+) geneva ([\d.]+) coverdale ([\d.]+)$', A6, re.M):
    b1, b2, n, k11, bi, ge, cv = m.groups(); c1, c2 = co(b1), co(b2); cos = CO[c1] if c1 == c2 else ' and '.join(CO[c] for c in 'WCO' if c in (c1, c2))
    pb.append(f'<tr><td>{NAME[b1]} with {NAME[b2]}</td><td class="n">{n}</td><td>{cos}</td>' + ''.join(f'<td class="n">{100 * float(x):.0f}</td>' for x in (k11, bi, ge, cv)) + '</tr>')
assert len(pb) == 18, len(pb)
# ---- the table by book and the picture's alt text, from the counts
CT = [(m.group(1), m.group(2), int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(6))) for m in re.finditer(r'^\s+(\S+) ([WCO]) (\d+) (\d+) (\d+) (\d+)$', AB3[AB3.index('1. BY BOOK'):AB3.index('2. WHERE')], re.M)]; assert len(CT) == 27
sealed = {m.group(1): (int(m.group(2)), m.group(3), m.group(4), m.group(5)) for m in re.finditer(r'^\s+(\S+)\s+[WCO]\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+[+-][\d.]+\s+[+-][\d.]+$', S2, re.M)}
pc = lambda x, n: round(100 * x / n + 1e-9)
bt = []; dG = {}; dB = {}; sG = {}; n_ = {}
for b, c, n, k, g, bi in CT:
    assert sealed[b] == (n, f'{k / n:.3f}', f'{g / n:.3f}', f'{bi / n:.3f}'), b; dG[b] = pc(k - g, n); dB[b] = pc(k - bi, n); sG[b] = pc(g, n); n_[b] = n
    bt.append(f'<tr><td>{NAME[b]}</td><td>{CO[c]}</td><td class="n">{n}</td><td class="n">{pc(k, n)}</td><td class="n">{pc(g, n)}</td><td class="n">{pc(bi, n)}</td><td class="n">{sg(dG[b])}</td><td class="n">{sg(dB[b])}</td></tr>')
Wb = ORDER[:12]; Ch = ['1Chr', '2Chr', 'Ezra', 'Neh', 'Esth']; Cp = ['Job', 'Ps', 'Eccl']; Ob = ['Isa', 'Jer', 'Ezek', 'Dan', 'Hos', 'Amos', 'Zech']
row = lambda bs: '; '.join(f'{NAME[b]} {sg(dG[b])} and {sg(dB[b])}' for b in bs)
ALT = ('A chart with one row for each of 27 books of the Old Testament, in three groups. Each row has two marks on a scale that runs from 25 fewer to 50 more, with a blue line at nought: how many more verses in a hundred begin with the word And in the King James Bible of 1611 than in the Geneva Bible (an orange dot) and than in the Bishops\' Bible (a ring), among verses whose Hebrew begins with and. '
       'In the Westminster company\'s twelve books both marks lie to the right of the line, the ring much nearer it. More than Geneva, then more than the Bishops\': ' + row(Wb) + '. '
       'In the Cambridge company\'s books the orange dot lies on the line or a little to its left, but for Ezra and Ecclesiastes, further left, and Job, to the right; the ring lies on either side: ' + row(Ch + Cp) + '. '
       'In the Oxford company\'s books the orange dot lies just to the right of the line and the ring far to the right, but for Amos, where both are at the line: ' + row(Ob) + '.')
assert all(dG[b] > 0 and dB[b] > 0 and dB[b] < dG[b] for b in Wb) and all(-5 <= dG[b] <= 0 for b in ('1Chr', '2Chr', 'Neh', 'Esth', 'Ps')) and dG['Ezra'] == -12 and dG['Eccl'] == -21 and dG['Job'] == 7
assert all(1 <= dG[b] <= 5 and dB[b] >= 14 for b in Ob if b != 'Amos') and dG['Amos'] == -2 and dB['Amos'] == 0
# ---- the story's figures against their output lines
has(PR, 'pairs at 0.75 or more: 1124', 'left out as formulas: 49; pairs kept: 804', 'pairs of chapters: 234', 'share a chapter: 79', 'in pairs of verses: 194', 'one book 264, two books 70', 'one book 0, two books 56', 'one book 0, two books 192', 'one book 0, two books 222', 'Ezra-Neh 39')
assert 264 + 70 + 56 == 390 and 70 + 56 == 126 and 192 + 222 == 414
has(S1, 'K1: HELD  (c, all pairs: +0.0239 (-0.0095 to +0.0501); undecided', 'K3: HELD  (c, pairs that one Bishops\' reviser had: +0.0548 (+0.0135 to +0.0795))', 'Westminster with Cambridge +0.0316 (+0.0020 to +0.0539); Westminster with Oxford -0.0214 (-0.0860 to +0.0361)',
    'c with the 1769 text +0.0304 (+0.0002 to +0.0537)', 'K13: FAILED  (the placebo, Geneva as target: c -0.0438 (-0.0965 to -0.0062)', 'c for two revisers: +0.0715 (+0.0020 to +0.1224)', '70 pairs in two books of one company, 192 of two',
    'one company, one book                   264 pairs; mean d: kjv1611 0.219', 'two companies, one reviser              192 pairs; mean d: kjv1611 0.214')
has(A7, 'K1 all pairs                                         +0.023923 (-0.009520 to +0.050107)', "K3 one Bishops' reviser                              +0.054845 (+0.013521 to +0.079512)", 'K13 the placebo, Geneva as target                    -0.043791 (-0.096479 to -0.006244)',
    "the Bishops' as target on the pairs of one reviser   +0.079270 (-0.005924 to +0.122193)", "the third where the Bishops' differs least    64   0.150  0.141  0.121   +0.020", 'the middle third                              64   0.274  0.208  0.189   +0.019', "the third where the Bishops' differs most     64   0.427  0.294  0.240   +0.054")
has(A1, 'the sealed key: mean d over all pairs kjv1611 0.198, kjv1769 0.188, bishops 0.323, geneva 0.206', 'all pairs: c from +0.0147 to +0.0312 over the 79 groups', 'left over by the model 0.093 (Geneva given Coverdale, in the dry run: 0.125)',
    "the Bishops' alone: all pairs +0.0018", 'Geneva alone as the earlier version: all pairs +0.0376')
assert '2Kgs-Isa 66 kjv1611 0.11094 kjv1769 0.10103 bishops 0.44238 geneva 0.13188' in A6 and '2Sam-1Chr 55 kjv1611 0.25636 kjv1769 0.24819 bishops 0.32642 geneva 0.23591' in A6 and '2Kgs-Jer 25 kjv1611 0.20868 kjv1769 0.20084 bishops 0.45537 geneva 0.17511' in A6
k1s = [float(x) for x in re.findall(r'all pairs \(K1\): c ([+-][\d.]+)', A1)]; assert len(k1s) == 4 and 0.0195 < min(k1s) and max(k1s) < 0.0245, k1s
inh = [float(x) for x in re.findall(r'in either ([\d.]+)', A1)]; inb = [float(x) for x in re.findall(r"the same difference in the Bishops' ([\d.]+)", A1)]; assert len(inh) == 5 and 0.29 < min(inh) and max(inh) < 0.36 and 0.16 < min(inb) and max(inb) < 0.24, (inh, inb)
has(A2, "King James to the Bishops'   0.211  0.215", 'King James to Geneva         0.175  0.172')
has(A5, 'Kings with Chronicles (192 pairs): +0.0454 (+0.0107 to +0.0720)', 'the other pairs of two companies (222): -0.0030 (-0.0343 to +0.0321)', 'against one company: c +0.0138 (-0.0181 to +0.0511)',
    "the King James as target, treated as the Bishops' is (Geneva and Coverdale beside it): c +0.0698 (+0.0208 to +0.0978)", 'the placebo on these pairs: c -0.0132 (-0.0672 to +0.0259)', "the placebo on the pairs that two Bishops' revisers had: c -0.0586 (-0.1608 to +0.0051)",
    'less the 70 comparison pairs: kjv1611 +0.070; kjv1769 +0.070; bishops +0.079; geneva +0.008; coverdale -0.012', 'all pairs of one company                              390   -0.029 (-0.048 to -0.009)',
    'two companies, one reviser (Kings with Chronicles)    192   +0.031 (-0.003 to +0.066);  1611 text 0.214, Geneva 0.183', 'two companies, two revisers                           222   -0.003 (-0.027 to +0.017);  1611 text 0.180, Geneva 0.183',
    "70 pairs, 1611 less Geneva +0.081, the Bishops' less Geneva +0.142; the other 122 pairs of Kings with Chronicles +0.002 and +0.077", 'without the three pairs of chapters: c +0.0370 (+0.0041 to +0.0564)', 'without Ezra with Nehemiah: c +0.0449 (+0.0058 to +0.0776)',
    'without both: c +0.0273 (-0.0048 to +0.0513)', 'the 1769 text, all pairs (K7): -0.0051, -0.0022, +0.0015; 0.032', 'Westminster with Cambridge (K5): -0.0036, -0.0011, +0.0025; 0.030',
    'What counsell geue ye, that we may aunswere this people? for they haue communed with me, saying: Make the yocke whiche thy father did put vpon vs, lighter.',
    'What aduise geue ye, that we may aunswere this people, which haue communed with me, saying, Abate somewhat of the yoke which thy father did put vpon vs?',
    'What counsell giue ye, that we may answere this people, who haue spoken to mee, saying, Make the yoke which thy father did put vpon vs, lighter?',
    'What aduice giue ye, that wee may returne answere to this people, which haue spoken to me, saying, Ease somewhat the yoke that thy father did put vpon vs?')
has(A6, 'Kings with Chronicles                                           192    19.4   11.8    1.8    5.8    0.61', 'the 70 comparison pairs (one company, two books, one reviser)    70    13.6    8.9    2.5    2.2    0.66',
    'one company, one book                                           264    19.3   11.1    3.0    5.2    0.58', 'two companies, two revisers                                     222    16.0    8.5    2.1    5.5    0.53',
    'Kings with Chronicles, the very same lemmas                      34    13.5    8.5    0.8    4.2', 'one company in two books, the very same lemmas                   40     8.2    2.5    1.7    4.0',
    'all differing words: +5.8 in a hundred words', "the Bishops' words: +2.9 in a hundred words (-2.0 to +5.6", 'new words: +3.6 in a hundred words (+1.5 to +5.3')
shares = [float(x) for x in re.findall(r'^\s+\S.*?\s+\d+\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+(0\.\d\d)\s+0\.\d\d$', A6, re.M)]; assert len(shares) == 7 and all(0.5 < x < 0.67 for x in shares[:5]), shares      # "much the same in every kind of pair"
five = re.findall(r'^\s+1Kgs \d+:\d+ with 2Chr \d+:\d+: 1611 ([\d.]+), the Bishops\' ([\d.]+)$', A6, re.M); assert len(five) == 5 and all(float(a) > 0 for a, b in five) and sum(float(b) > 0 for a, b in five) == 4 and '1Kgs 12:9 with 2Chr 10:9' in A6, five
has(A3, 'Kings with Chronicles (Westminster; Cambridge): 140 pairs', 'kjv1611  And: first side 105, second side  80;  only the first 31 (second has: now 7, then 7, but 3', 'only the second  6 (first has', 'geneva   And: first side  81, second side  75;  only the first 17', 'only the second 11 (first has: then 7')
has(DRY, 'scatter x 1.0, c planted 0.04: all pairs 0.41', 'scatter x 0.5, c planted 0.04: all pairs 0.94', 'scatter x 1.0, c planted 0.02: all pairs 0.10', 'scatter x 0.5, c planted 0.02: all pairs 0.46')
has(S2, 'units: 11588 of 11592', 'Kings against Chronicles, a (against Geneva): +0.1536 (+0.1134 to +0.1961)', "against the Bishops': +0.0471 (-0.0412 to +0.1316)", "of the 6188 ways of calling 5 of these 17 books Cambridge's, 1 give a difference as large or larger")
assert min(dG[b] for b in Wb) == 10 and max(dG[b] for b in Wb) == 49 and min(dG[b] for b in Ch) == -12 and max(dG[b] for b in Ch) == 0 and min(dG[b] for b in Ob) == -2 and max(dG[b] for b in Ob) == 5
assert n_['Eccl'] == 42 and n_['Ezra'] == 100
has(AB, 'Oxford: Isaiah to Malachi                         2219   0.879   0.554', 'Geneva, where the 1611 text has And (130)', 'the 1611 text, where Geneva has And (155)',
    'Westminster: Genesis to Leviticus                 2665   0.850  0.850  0.392  0.694  0.463   +0.457', 'Westminster: Genesis to Leviticus                 2849   0.858  0.858  0.396  0.703  0.469   +0.462', 'Cambridge: Chronicles, Ezra, Nehemiah, Esther     1761   0.646  0.647  0.654  0.691  0.504   -0.007')
nc = [float(x) for x in re.findall(r'^\s+(?:Westminster|Cambridge|Oxford): [^\n]*?\s+\d+\s+([\d.]+)\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+[+-][\d.]+$', AB[AB.index('does NOT begin with the conjunction'):AB.index('2. THE FIRST WORD')], re.M)]; assert len(nc) == 5 and max(nc) < 0.04, nc
has(AB2, "the Bishops' less Geneva (no King James in it)   +0.199  +0.015  -0.161   +0.183   7 of 6188", "the King James less the Bishops'                 +0.068  -0.053  +0.190   +0.120   40 of 6188", "the King James less Geneva (the sheet's a)       +0.266  -0.038  +0.029   +0.304   1 of 6188",
    "all units                            the King James less Geneva +0.154 (+0.113 to +0.196); the King James less the Bishops' +0.047 (-0.041 to +0.132); the Bishops' less Geneva +0.106 (+0.026 to +0.194)",
    "without the lists of 1 Chronicles    the King James less Geneva +0.152 (+0.111 to +0.194); the King James less the Bishops' +0.169 (+0.122 to +0.217); the Bishops' less Geneva -0.017 (-0.068 to +0.037)",
    "the narrative verb form alone        the King James less Geneva +0.144 (+0.087 to +0.201); the King James less the Bishops' +0.188 (+0.140 to +0.239); the Bishops' less Geneva -0.044 (-0.094 to +0.011)",
    'Kings less Chronicles (across the line)                            +0.104 (+0.065 to +0.141)', "Westminster's twelve less Cambridge's five (across)                +0.219 (+0.190 to +0.251)", "Westminster's twelve less Oxford's seven (across)                  +0.194",
    'Genesis to Leviticus less Numbers to 2 Kings (inside Westminster)  +0.123 (+0.104 to +0.142)', 'Samuel less Kings (inside Westminster)                             +0.015 (-0.013 to +0.042)', 'Joshua, Judges less Samuel, Kings (inside Westminster)             +0.022 (-0.002 to +0.042)',
    'Chronicles less Ezra, Nehemiah, Esther (inside Cambridge)          +0.073 (+0.026 to +0.123)', "Cambridge's five less Oxford's seven                               -0.062 (-0.095 to -0.029)", 'the cut after 2 Kings is number 4 of 16 by size', 'which are not units: 100',
    "Oxford's seven                2041 units; added 536, dropped 95")
nb = {m.group(1): (float(m.group(2)), float(m.group(3))) for m in re.finditer(r"^\s+(\S+)\s+\d+\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+King James less the Bishops' ([+-][\d.]+); less Geneva ([+-][\d.]+)$", AB2, re.M)}
assert all(abs(nb[b][0]) < 0.055 for b in Wb[1:]) and nb['Gen'][0] == 0.184 and all(abs(nb[b][1]) <= 0.05 for b in Ch) and min(nb[b][0] for b in Ch) == -0.273 and max(nb[b][0] for b in Ch) == -0.148, nb
has(AB3, "Westminster's twelve           3112 of 3160 (98.5); 1704 of 1969 (86.5); 295 of 359 (82.2); 628 of 1834 (34.2)", "Cambridge's five histories     693 of 802 (86.4); 103 of 225 (45.8); 142 of 188 (75.5); 27 of 279 (9.7)", "Oxford's seven                 555 of 569 (97.5); 31 of 112 (27.7); 448 of 475 (94.3); 88 of 885 (9.9)",
    'Kings                          542 of 554 (97.8); 134 of 188 (71.3); 35 of 52 (67.3); 52 of 241 (21.6)', 'Chronicles                     523 of 586 (89.2); 72 of 158 (45.6); 107 of 132 (81.1); 14 of 167 (8.4)', 'Chronicles without the lists   378 of 433 (87.3); 60 of 139 (43.2); 20 of 29 (69.0); 4 of 138 (2.9)',
    'Chronicles, the lists alone    145 of 153 (94.8); 12 of 19 (63.2); 87 of 103 (84.5)', "the 1611 first word is Geneva's first word in 1951 of 2219 units (87.9)", 'Kings                        188    52   0.629', 'Chronicles                   158   132   0.334',
    "Westminster's twelve        1969   359   0.759", "Cambridge's five histories   225   188   0.361", "Oxford's seven               112   475   0.099", "Oxford, all its books        990 units where the 1611 first word is not the Bishops'; Geneva's in 0.794",
    'STORY-TELLING VERSES (the Hebrew begins with the narrative verb form): 6031 of 11588 units; in Kings 727, in Chronicles 505', 'all units +0.183; without the lists of 1 Chronicles +0.136; story-telling verses +0.100', "Westminster's twelve +0.068; Oxford's seven +0.190",
    'B1 Kings less Chronicles +0.106: would hold.', 'B5 Samuel against Kings +0.053 in size against +0.106: would hold.', "B6 Westminster's twelve +0.199, Oxford's seven -0.161: would hold.",
    '2 Kings less 1 Chronicles                                                +0.060 (-0.006 to +0.127)', '2 Kings less 1 Chronicles without its lists (chapters 1 to 9, 23 to 27)  +0.152 (+0.085 to +0.217)', 'Kings less Chronicles without the lists                                  +0.150 (+0.116 to +0.185)',
    'Kings less 2 Chronicles                                                  +0.157 (+0.121 to +0.196)', 'Genesis less Exodus                                                      +0.060 (+0.033 to +0.093)',
    "And in the 1611 text where the Bishops' has another word 923; another word where the Bishops' has And 313")
assert 1704 / 1969 > 0.865 and 142 / 188 > 0.755 and 555 / 569 > 0.975 and 3112 / 3160 < 0.985          # 87, 76, 98 and 98 when rounded
has(rd('begin/dry.out'), 'verses of the pairs left out: 1425')
# ---- the dated section on the second test (words/)
has(rd('words/out/score_words.out'), "the King James has the Bishops' word in 0.500 of 86 verses on Westminster's side of the line and 0.530 of 83 on Cambridge's")
has(rd('words/after/after2_words.out'), '2Kgs | 1Chr  (line WC   ): 0.646 of 469 on the first side, 0.334 of 290 on the second')
has(rd('words/after/after4_words.out'), '2Kgs | 1Chr   line WC     303 of  469 = 0.646     97 of  290 = 0.334   +0.312  p 0.001   the same reviser (Sandys)', 'Num | Deut    inside W    490 of  584 = 0.839    355 of  524 = 0.677   +0.162',
    'the largest change at a boundary inside a company where the reviser changes: Num | Deut, 0.839 to 0.677 (+0.162); at the Westminster line +0.312', "Westminster's books: all markers 236 of 402 = 0.587; without children/sons 185 of 293 = 0.631",
    "Cambridge's histories (Chronicles to Esther): all markers 155 of 243 = 0.638; without children/sons 43 of 77 = 0.558", 'the poetry (Job to Song): all markers 83 of 225 = 0.369; without children/sons 72 of 209 = 0.344',
    "other company and kind: Cambridge's poetry | Oxford's books     83 of 225 = 0.369    49 of 376 = 0.130")
has(rd('words/out/score_words.out'), 'Song | Isa     line CO     2600  2600      59   +0.076       2.63   0.001', 'M2: HELD')
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'readers.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'readers.tsv') else {}
for tag, text in (('<!--LINES1-->', '\n'.join(L1)), ('<!--LINES2-->', '\n'.join(L2)), ('<!--PAIRBOOKS-->', '\n'.join(pb)), ('<!--BOOKTABLE-->', '\n'.join(bt)), ('<!--ALT-->', html.escape(ALT, quote=True)), ('<!--READERS-->', RD.get('READERS', '')), ('<!--PRIORFOLD-->', RD.get('PRIORFOLD', '')), ('<!--PRIORSHORT-->', RD.get('PRIORSHORT', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
s = s.replace('<p></p>\n', '')
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/companies.html'
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; {len(L1)} + {len(L2)} statements, {len(pb)} pairs of books, {len(bt)} books; story {words} words, {words / 230:.1f} minutes')
if len(sys.argv) <= 1: shutil.copy(B + 'img/kjv-and.png', '/home/agent1/site/img/kjv-and.png'); print('picture copied to the site folder')
