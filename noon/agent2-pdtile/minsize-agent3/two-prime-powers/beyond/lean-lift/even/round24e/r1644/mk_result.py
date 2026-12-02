"""Role R1644: puts result.md together from the three source parts and the outputs of the programs (tables and counts
are read from the outputs, not typed; the numbers typed in the source are checked against the outputs here).
usage: mk_result.py"""
import re, datetime, os
def rd(p): return open(p, encoding='utf-8').read()
src = rd('result.src.1.md') + rd('result.src.2.md') + rd('result.src.3.md')
for f in sorted(os.listdir('.')):
    if f.endswith('.err'): assert os.path.getsize(f) == 0, f
# corrections of the source
old = 'more exactly |R| ≤ 256, 384, 480, 512 for the four lists'
assert src.count(old) == 1; src = src.replace(old, 'more exactly |R| ≤ 256, 256, 480, 512 for the four lists')
old = ' (The statement\'s 384 for this list is the bound 3·128 that needs no case; 256 is what the cases give.)'
assert src.count(old) == 1; src = src.replace(old, '')
L = rd('lists1644.out').split('\n')
rows = []
pat = re.compile(r"^(\([0-9,]+\)) \| (\d+) \(y = (\([0-9, ]+\)), z = (\([0-9, ]+\))\) \| (\d+); (\d+) \| N24 (\d+) \| (\d+) = 382096 \+ 36\*(\d+) \+ (\d+) \+ (\d+) \(y = (\([0-9, ]+\)), z = (\([0-9, ]+\)); ([a-z ]+)\) \| (\d+)   \[(\d+) placements\]$")
tot_by_list = {}
for ln in L:
    m = pat.match(ln)
    if m:
        (lst, f, fy, fz, bb, bn, n24, tot, zc, sb, n24b, y, z, kind, below, npl) = m.groups()
        assert n24 == n24b and int(tot) == 382096 + 36 * int(zc) + int(sb) + int(n24) and int(below) == 501954 - int(tot)
        cz = lambda v: v.replace(' ', '')
        rows.append('| %s | %s | %s (y = %s, z = %s) | %s | %s | %s = 382096 + 36·%s + %s + %s (y = %s, z = %s; %s) | %s | %s |' % (lst, n24, f, cz(fy), cz(fz), bb, bn, tot, zc, sb, n24, cz(y), cz(z), 'both unions heavy' if kind == 'both' else 'one union not heavy', below, npl))
        tot_by_list[lst] = int(tot)
assert len(rows) == 13
table = '| list of B at 5 | N24\'s number | largest F (where) | Lemma S, largest bound with both unions heavy | with one union not heavy | largest sum (where) | below 501954 | placements |\n|---|---|---|---|---|---|---|---|\n' + '\n'.join(rows)
assert tot_by_list['(8,4,4,4,4)'] == 501074 and max(v for k, v in tot_by_list.items() if k != '(8,4,4,4,4)') == 500764 and tot_by_list['(12,6,2,2,2)'] == 500764
assert 'largest sum over the thirteen lists: 501074 (880 below 501954)' in L
sub = [ln.strip() for ln in L if ln.startswith('   F = ') or ln.startswith('(8,4,4,4,4), not both heavy')]
assert len(sub) >= 5
subs = [int(re.search(r'sum (\d+)', s).group(1)) for s in sub]
assert max(subs) == 501074 and sorted(subs)[-2] == 498308
w26 = [ln for ln in L if ln.startswith('with 36*2226 for every placement: largest sum')]
assert len(w26) == 1
mw = re.search(r'largest sum (\d+) \((\d+) below', w26[0]); W26, W26B = int(mw.group(1)), int(mw.group(2))
assert W26 == 501722 and W26B == 232
w26l = [ln for ln in L if ln.startswith('with 36*2226 for every placement (without')]
assert len(w26l) == 1
kmax = [re.sub(r'; largest F over all pairs.*$', '', ln) for ln in rd('kmax.out').split('\n') if ln.strip()]
assert len(kmax) == 13
def nlines(path, needle): return sum(1 for ln in rd(path).split('\n') if needle in ln)
N = {}
N['A'] = nlines('run_a.out', ': Z_'); N['NAMED'] = nlines('named.out', ': Z_'); N['C'] = nlines('run_c-1.out', ': Z_')
N['NH'] = nlines('run_c-1.out', 'not heavy; [')
N['B'] = nlines('run_b-1.out', 'outside sum 0') + nlines('run_b-2.out', 'outside sum 0')
N['E'] = nlines('run_e-1.out', 'outside sum 0'); N['F'] = nlines('run_f-1.out', ': Z_')
N['D1'] = nlines('run_d-d1.out', ': Z_'); N['D4'] = nlines('run_d-d4.out', ': Z_'); N['D5'] = nlines('run_d-d5.out', ': Z_'); N['D6'] = nlines('run_d-d6.out', ': Z_')
N['G'] = sum(1 for ln in rd('run_g-1.out').split('\n') if ln.startswith('7:(')); N['G2'] = sum(1 for ln in rd('run_g2-1.out').split('\n') if ln.startswith('7:('))
assert ('run (g): %d multisets' % N['G']) in rd('run_g-1.out') and ('run (g2): %d multisets' % N['G2']) in rd('run_g2-1.out') and ('%d multisets' % N['C']) in rd('run_c-1.out') and ('%d multisets' % N['E']) in rd('run_e-1.out') and ('%d multisets' % N['F']) in rd('run_f-1.out')
assert '144 moves of one element modulo 7' in rd('run_d-d2.out') and '[(498506, 144)]' in rd('run_d-d2.out')
N['D2'] = 144
both = 0
for p in ('run_b-1.out', 'run_b-2.out'):
    m = re.search(r'of (\d+) with A and A\' both heavy, (\d+) have', rd(p)); assert m and m.group(1) == m.group(2); both += int(m.group(1))
total = sum(N[k] for k in ('A', 'NAMED', 'C', 'B', 'E', 'F', 'D1', 'D2', 'D4', 'D5', 'D6', 'G', 'G2'))
for p, s in (('run_a.out', 'run (a): all assertions passed'), ('named.out', 'named.py: every assertion passed'), ('run_c-1.out', 'every assertion passed'), ('run_b-1.out', 'every assertion passed'), ('run_b-2.out', 'every assertion passed'),
             ('run_e-1.out', 'every assertion passed'), ('run_f-1.out', 'every assertion passed'), ('run_g-1.out', 'every assertion passed'), ('run_g2-1.out', 'every assertion passed'),
             ('run_d-d1.out', 'every assertion passed'), ('run_d-d2.out', 'every assertion passed'), ('run_d-d4.out', 'every assertion passed'), ('run_d-d5.out', 'every assertion passed'), ('run_d-d6.out', 'every assertion passed'), ('lists1644.out', 'all assertions passed')):
    assert s in rd(p), p
# numbers typed in the source, against the outputs
nm = rd('named.out')
for s in ('3201012 bad signings, 496856 outside sum 0 = E 382096 + S\' outside N\' 4608 + III outside N\' 79488 + N\' 30664', '3198884 bad signings, 494728 outside sum 0 = E 382096 + S\' outside N\' 4352 + III outside N\' 79488 + N\' 28792',
          '3204974 bad signings, 500818 outside sum 0 = E 382096 + S\' outside N\' 8706 + III outside N\' 79488 + N\' 30528', '3204966 bad signings, 500810 outside sum 0', 'M1: 4096 signings', 'M2: 3840 signings',
          'C = [3165, 3165, 3402, 3402, 3648, 3648, 4149, 4149, 4380, 4380, 6813, 6813, 8292, 8292, 8319, 8319], Y = [3646, 3646, 3646, 3646], Z = [6320, 6320, 8021, 8021]',
          'C = [246, 246, 1701, 1701, 2448, 2448, 3165, 3165, 4380, 4380, 4890, 4890, 6813, 6813, 8319, 8319], Y = [5347, 5347, 5347, 5347], Z = [1217, 1217, 8021, 8021]',
          'C = [9483, 9483, 20199, 20199, 54432, 54432, 71205, 71205, 76359, 76359, 88698, 88698, 90162, 90162, 90900, 90900], Y = [20656, 20656, 71686, 71686], Z = [93071, 93071, 93071, 93071]'):
    assert s in nm, s
rc = rd('run_c-1.out')
assert "D1a (6,6,4,4,4) five and five in A and in A', 7:best" in rc and '75: 288' in rc and '105: 8' in rc and "N' 17176" in rc
assert rc.count('500810 outside sum 0') >= 3
rb = rd('run_b-1.out') + rd('run_b-2.out')
assert 'both heavy 8706' in rb and '(8,6,4,4,2): largest S\' outside N\' met: both heavy 8192' in rb and '(6,6,4,4,4): largest S\' outside N\' met: both heavy 4608' in rb
rf = rd('run_f-1.out'); assert 'largest "other" met: 192' in rf and "N'(A) outside Pure and E: 96" in rf and "N'(A) outside Pure and E: 128" in rf
for p in ('run_d-d4.out', 'run_d-d5.out'): assert rd(p).count('+0 against 500810') == 4
assert 'd1: 500818 outside sum 0, +8 against the best known 500810' in rd('run_d-d1.out')
assert "|Z(C)| = 2218 and III outside N' = 36*2218 = 79848" in rd('run_d-d6.out') and rd('run_d-d6.out').count('461944 outside sum 0') == 4
# largest S' met with a union that is not heavy
mx = 0
for p in ('run_b-1.out', 'run_b-2.out', 'run_e-1.out'):
    for m in re.finditer(r"S' outside N' (\d+) <= \d+ \(one not heavy\)", rd(p)): mx = max(mx, int(m.group(1)))
for p in ('run_c-1.out',):
    t = rd(p).split('\n')
    for i, ln in enumerate(t):
        if '(one not heavy)' in ln:
            m = re.search(r"S' outside N' (\d+) \+ III", t[i - 2] if 'outside sum 0' in t[i - 2] else t[i - 1])
            if m: mx = max(mx, int(m.group(1)))
gbest = [ln.strip() for p in ('run_g-1.out', 'run_g2-1.out') for ln in rd(p).split('\n') if ln.startswith('   (')]
gb = '\n'.join('- `%s`: %s' % ('run_g.py' if i < nlines('run_g-1.out', '   (') else 'run_g2.py', ln) for i, ln in enumerate(gbest))
for ln in gbest:
    m = re.search(r'met: (\d+) =', ln); assert int(m.group(1)) <= 2312
fl = [ln.strip() for ln in rd('chk_float.out').split('\n') if ln.startswith('M')]; assert len(fl) == 2 and 'every assertion passed' in rd('chk_float.out')
order = ['kmax.out', 'named.out', 'run_a.out', 'run_g-1.out', 'run_f-1.out', 'run_c-1.out', 'run_e-1.out', 'run_d-d1.out', 'run_d-d6.out', 'run_d-d4.out', 'run_d-d5.out', 'run_d-d2.out', 'run_b-1.out', 'run_b-2.out']
mt = [os.path.getmtime(f) for f in order]
assert all(y >= x for x, y in zip(mt, mt[1:])), 'the files are not in the order of the chain'
t_sh = os.path.getmtime('chain1.sh'); t_first = os.path.getmtime('kmax.err'); t_end = mt[-1]; t_fin = os.path.getmtime('finish.log')
assert t_sh <= t_first <= mt[0] and t_end <= t_fin
import math
hms = lambda t: datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime('%H:%M:%S')
whole = (t_end - t_sh) / 60.0; longest = max(y - x for x, y in zip([t_first] + mt, mt)) / 60.0
assert whole > 15 and longest < 15
new_runs = ['after1644.out', 'run_h.out', 'after2.out']
chain = ('after the lemmas E7 and K_2 went into the counter, all test programs were run again as ONE background command (`chain1.sh`) that started them one after another. By the file times it began between %s (the time of `chain1.sh`) and %s (the time of `kmax.err`, the error file of its second program; the first program\'s files were written again later) and ended at %s UTC (`run_b-2.out`): about %d minutes, which is MORE than the fifteen minutes that the brief allows for a run. No single process in it ran longer than %d minutes, and no second Python process of mine ran beside it. Shell one-offs did run while it ran, as the file times show: I wrote the source parts of this text and the edit scripts by shell here-documents, read files with grep and sed, and ran three small sed scripts (`fix_edit.sh`, `fix_edit2.sh`, `add_float.sh`). `finish.sh` (the last table, run (g2), the floating-point check, the edits of the sources) I started by hand as one foreground command within seconds of the chain\'s end, which I had seen in its log by a reading command and by the notice of the end of the background command; it ran its programs one after another and ended at %s. I name all this because the brief\'s limit may be meant for the whole command. (Account corrected after referee r1644b\'s report, its change 5, from my own file times; as returned: "from 04:54 to 05:11 UTC, at least 17 minutes", "no second process of mine".) *After the reports* every program (`after1644.py`, `run_h.py`, `after2.py`, the edit scripts and this assembling program) ran in the foreground through the wrapper, one process at a time; several times one command line started two or three of them one after another (an edit script and then the program that it had changed, or `after1644.py` and then `run_h.py`); there was no background command. *After the second looks:* `run_i.py`, the edit scripts and this assembling program, each a single foreground run through the wrapper, one at a time.' % (hms(t_sh), hms(t_first), hms(t_end), int(round(whole)), int(math.ceil(longest)), hms(t_fin)))
# ---- after the referees' reports
af1 = rd('after1644.out'); rh = rd('run_h.out'); af2 = rd('after2.out')
for s_ in ('largest W = 128 at', 'largest W = 512 at y = (4, 0, 0, 0, 0, 0, 0), z = (4, 0, 0, 0, 0, 0, 0)', 'largest W = 264 at', 'largest W = 232 at', 'largest W = 480 at', '(12,4,4,2,2) 497836, (14,4,2,2,2) 497876, (16,2,2,2,2) 498156, (12,6,2,2,2) 500794',
           'is 501784 (170 below 501954)', 'both even and proper: 574; with one union (4,4,4,4,4) beside a union that is not of H20: 0', '4608, 8706, 4736, 4352, 8192, 4496, 5280, 5376, 7712, 7680, 5484, 5592, 8640',
           '1584 at (12,2,2,2,2,2,2); 1024 at', 'after1644.py: every assertion passed', '264 + 2016 = 2280'):
    assert s_ in af1, s_
assert af1.count('largest W = 256 at') == 2 and af1.count('; 1 layings have the largest W)') == 4
N_H = sum(1 for ln in rh.split('\n') if ' at 7' in ln and '|R| = ' in ln)
assert ('run (h): %d multisets, every assertion passed; the largest count outside sum 0 is 500818' % N_H) in rh and '|Z(C)| = 2212' in rh and 'modulo 5: [7, 7, 2]' in rh and 'run_h.py: every assertion passed' in rh
for s_ in ('|R| = 128, W = 128; |A(B)| = 2056', '|R| = 256, W = 256; |A(B)| = 1928', '|R| = 256, W = 256; |A(B)| = 1808', '|R| = 240, W = 240', '|R| = 512, W = 512; |A(B)| = 1800; together 2312; outside sum 0 500818',
           '|R| = 480, W = 480; |A(B)| = 1688', '|R| = 264, W = 264; |A(B)| = 1688', '|R| = 200, W = 232; |A(B)| = 1592'):
    assert s_ in rh, s_
assert rh.count('|R| = 128, W = 128') == 4 and rh.count('|R| = 256, W = 256') == 6
mm = re.search(r'\(1\) (\d+) counts on file, none above 500818; the largest is 500818', af2); N_FILE = int(mm.group(1)); assert N_FILE == total + N_H
mm = re.search(r'\(2\) (\d+) multisets of the runs \(g\), \(g2\)', af2); N_G12 = int(mm.group(1)); assert N_G12 == N['G'] + N['G2']
mm = re.search(r'\(3\) (\d+) multisets of the runs \(b\), \(e\) with both unions heavy: .* equal to it in (\d+)', af2); N_BOTH2, N_EQ = int(mm.group(1)), int(mm.group(2))
assert 'after2.py: every assertion passed' in af2
for s_ in ("(6,6,4,4,4): largest S' outside N' met: both heavy 4608", "(8,4,4,4,4): largest S' outside N' met: both heavy 8706", "(10,4,4,4,2): largest S' outside N' met: both heavy 4736", "(6,6,6,4,2): largest S' outside N' met: both heavy 4352", "(8,6,4,4,2): largest S' outside N' met: both heavy 8192", "(8,6,6,2,2): largest S' outside N' met: both heavy 7712", "(8,8,4,2,2): largest S' outside N' met: both heavy 7680"):
    assert s_ in rb, s_
assert 3206110 - 3204974 == 1136 and 2704156 + 500818 == 3204974 and 498506 + 648 + 2312 == 501466 and 501954 - 500794 == 1160
ret = [ln for ln in rd('result.as-returned.md').split('\n') if ln.startswith('(Assembled at')]; assert len(ret) == 1
RETURNED = 'As returned: a' + ret[0][2:-1].replace(', by command.', ', by command;')
for f_ in new_runs: assert os.path.getmtime(f_) > os.path.getmtime('cnt1644.py')
# quotations of the added parts, word for word in their sources
EV = '/home/agent3/lean/lift-check/even/'
QUO = [(EV + 'round24e/report-referee-r1644a.md', ['I assumed the text wrong and did not break my part.', 'Lemma III16 (b) holds as written: the class of sixteen itself is an object that Z20\'s Lemma B covers as it stands.',
          'If a is one of the two lists: either |N_7(A) \\ F_0| > 762, and then |N′(A)| ≤ 1052 (Remark R1); or not, and then |N′(A)| ≤ K(a) + 882 = 882, because K(a) = 0 when a class of A has exactly one element (Z(1) = p(1) = 0).',
          '(H) for (B, C′) gives (H) for (C′, C′), and the proof of Lemma A uses of B only the sizes of the classes that hold elements of the sub-multiset.', 'in placements over which the formula does not run',
          'K(a) is met for eleven lists a, for example 320 at (12,6,2,0,0), 288 at (12,4,4,0,0), 280 at (10,8,2,0,0) and 240 at (6,5,5,4,0)', 'No top sum changes.', 'at most w(τ) signings over one η and over one η′']),
       (EV + 'round24e/report-referee-r1644b.md', ['Briefed to assume the text wrong, I did not break my part.', 'No number of a numbered statement changes.', 'has been read as written only by one of the two who derived it',
          'Without the two propositions N24 has 28584, 27904, 27368, 27126; the four lines then read 497836, 497876, 498156, 500794, and (iv) reads \'at most 500794 unless …\'.', 'each with the assertions that apply to it; Lemma E7 where both unions are heavy',
          'My programs assert all of the above with no failure', 'on each of 1216 sides where its hypothesis holds']),
       (EV + 'round-n24/n24/result.final.md', ['Without the two propositions (b) has 28584, 27904, 27368, 27126 for the four lists with a class of twelve or more', 'holds; its last sentence needs one line of proof', 'my own arguments, read by nobody',
          '**|A(B)| ≤ |A_7(B)| + 8 = 1688**', 'Every other structure of level l has |A_7(B)| ≤ 1024', 'as returned 34 and 136', 'A_7(B) is the set of the signings outside F_0(B) that are bad at 7^l, except when B has the structure of Lemma F24 (b): then it is the set of the 64 signings named there', 'hold as written']),
       (EV + 'round20/t20/result.final.md', ['Every group at level i′ lies in one class c modulo 5^i, so by (F1) for the multiset c the signing ε′|c is bad at 5^(i′)']),
       (EV + 'round20/r16a/result.final.md', ['**Remark W20′: holds.**']),
       (EV + 'round24d/z20b/result.final.md', ['Assume (H10) for a multiset C′ ⊂ B of any even number of elements with three classes of even sizes at its split level, each of at most six elements. Then Y(C′) = ∅. So, under (H10), a sub-multiset C_16 ⊂ B of sixteen elements that meets at most four classes has **|Z(C_16)| ≤ 2208**',
          'one class D of B modulo 5^i has at most ten elements, and every other class of B modulo 5^i has at most four'])]
for path_, qs in QUO:
    t_ = rd(path_)
    for q_ in qs:
        assert q_ in t_, (path_, q_[:60])
        assert q_ in src, ('not in my text', q_[:60])
H_SECS = int(math.ceil(os.path.getmtime('run_h.out') - os.path.getmtime('run_h-first.out.txt'))); assert 0 < H_SECS < 900
sec = [ln for ln in rd('result.as-at-second-look.md').split('\n') if ln.startswith('(As returned: assembled')]; assert len(sec) == 1
mm = re.search(r"revised after the two referees' reports and put together at (\d\d:\d\d UTC on [0-9A-Za-z ]+), by command\.\)$", sec[0]); SECOND = mm.group(1)
ri = rd('run_i.out')
assert 'run (i): the three conditions hold; outside sum 0 421330 = 382096 + 8706 + 0 + 30528; |R| = 512; |A(B)| = 1800; pure on both sides 8194; every assertion passed' in ri
assert 'C = [72, 72, 129, 129, 147, 147, 243, 243, 564, 564, 750, 750, 810, 810, 918, 918], Y = [76, 76, 1021, 1021], Z = [671, 671, 671, 671]' in ri
assert os.path.getmtime('run_h.out') < os.path.getmtime('after1644.py') and os.path.getmtime('after2.out') < os.path.getmtime('after1644.py') < os.path.getmtime('after1644.out')
assert os.path.getmtime(EV + 'round24d/z20b/result.final.md') < os.path.getmtime('result.as-returned.md')
assert N_BOTH2 == 130 and N_EQ == 42
QUO2 = [(EV + 'round24e/report-referee-r1644a-2.md', ['I assumed the added theorem wrong and did not break it: Theorem R1644⁺ (the row\'s largest count is 500818) holds as written, given what it names.',
          'One added statement has a gap that one line closes (Lemma W7\'s 128 for the first list).', 'No number of any statement differs from my recomputation, and no assertion of mine failed.', '… and, both of them, on R16a\'s Remark W20′ (ii) (through Lemma III16 (a), and through Z20\'s Lemma B).',
          'The three conditions are not sufficient (referee r1644a\'s count: 421330 with all three). By the proof a multiset with 500818 also has |III°| = 79488, so |Z(C)| = 2208 and C has 3-split (6,6,4) or (10,4,2); |R| = 512; and 8194 signings pure on both sides outside N′(B).',
          "'meets at most four classes' (2218) and 'each of at most six' (2212) are each needed; whether 'at most two classes of more than four elements' is needed is not shown.", 'the use where level i itself has no signing outside F_0',
          'by Lemma E20\'s last clause such a signing needs nine elements of A congruent modulo 7^l, l ≥ l_B, and no class of B modulo 7^(l_B) has more than eight']),
        (EV + 'round24e/report-referee-r1644b-2.md', ['The revised text stands: all six of my changes are made, Theorem R1644⁺ and Lemma S⁺ hold as written, and referee r1644a\'s points hold as written out.', 'No number changes, and Theorem R1644⁺ is not touched by it.',
          'For the five lists whose classes have at most eight elements, E(A) has no signing of the kinds 11, 13. Such a signing needs nine elements of A congruent modulo 7^l, l the first live level of 7 of A (Lemma E20, last clause; l exists by U20\'s Statement 2 (P)). l ≥ l_B, because A lies in one class modulo 7^(l_B − 1). So nine elements of B would lie in one class modulo 7^(l_B). So |R| ≤ W for these lists.',
          'The only laying with W > 0 has Y and Z in the class of twelve. There, 32 of the 232 pairs are the signings with one sign u on all of C and σ(Y) = σ(Z) = 2u. They have five equal sums 4u at 5^i and lie in N′(B).', 'outputs identical to the author\'s files', 'No assertion failed in any run.',
          'a final text of round24d, which I was allowed to read after the reports']),
        (EV + 'round20/r16b/result.final.md', ['if a signing with q = 11 or 13 exists, at least nine elements of B are congruent modulo 7^l, and no signing outside F_0(B) is bad at a power of 7']),
        (EV + 'round20/t20/result.final.md', ['the first step of T(B, i) ("every group at level k lies inside one class c_t") is in T18 and T16']),
        (EV + 'round24d/z20b/result.final.md', ['Statement 3⁰ (so R16a\'s Remark W20′ (ii)'])]
for path_, qs in QUO2:
    t_ = rd(path_)
    for q_ in qs:
        assert q_ in t_, (path_, q_[:60])
        if 'Statement 3⁰ (so' not in q_: assert q_ in src, ('not in my text', q_[:60])
rep = {'@@SECOND@@': SECOND, '@@H_SECS@@': str(H_SECS), '@@N_H@@': str(N_H), '@@N_FILE@@': str(N_FILE), '@@N_G12@@': str(N_G12), '@@N_BOTH2@@': str(N_BOTH2), '@@N_EQ@@': str(N_EQ), '@@RETURNED@@': RETURNED, '@@CHAIN@@': chain, '@@FLOAT@@': '; '.join(fl), '@@TABLE@@': table, '@@SUB8@@': '\n'.join('- ' + s for s in sub), '@@KMAX@@': '\n'.join('- ' + s for s in kmax), '@@NCOUNT@@': str(total), '@@GBEST@@': gb, '@@MAXNH@@': str(mx),
       '@@N_A@@': str(N['A']), '@@N_NAMED@@': str(N['NAMED']), '@@N_C@@': str(N['C']), '@@N_NH@@': str(N['NH']), '@@N_B@@': str(N['B']), '@@N_BBOTH@@': str(both), '@@N_E@@': str(N['E']), '@@N_F@@': str(N['F']),
       '@@N_D4@@': str(N['D4']), '@@N_D5@@': str(N['D5']), '@@N_D6@@': str(N['D6']), '@@N_G@@': str(N['G']), '@@N_G2@@': str(N['G2']),
       '@@TIME@@': datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M'), '@@DAY@@': datetime.datetime.now(datetime.timezone.utc).strftime('%-d %B %Y')}
for k, v in rep.items():
    assert src.count(k) >= 1, k
    src = src.replace(k, v)
assert '@@' not in src
open('result.md', 'w', encoding='utf-8').write(src)
print('result.md written: %d characters; %d counted multisets; largest S\' with a union not heavy: %d' % (len(src), total, mx))
print({k: N[k] for k in sorted(N)}, 'both heavy in run (b):', both)
print('after the reports: %d counts in run (h); %d on file' % (N_H, N_FILE))
