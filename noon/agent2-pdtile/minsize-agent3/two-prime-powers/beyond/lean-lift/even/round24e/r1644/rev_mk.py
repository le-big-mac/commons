"""one-off, after the referees' reports: mk_result.py gets the corrected account of the chain (from the file times),
the placeholders and the checks of the added parts, the quotations checked against their sources; the block of the
shortened final message is dropped."""
m = open('mk_result.py', encoding='utf-8').read()
a = m.index("order = ['kmax.out', 'named.out'"); b = m.index("rep = {'@@CHAIN@@': chain,")
new_chain = r'''order = ['kmax.out', 'named.out', 'run_a.out', 'run_g-1.out', 'run_f-1.out', 'run_c-1.out', 'run_e-1.out', 'run_d-d1.out', 'run_d-d6.out', 'run_d-d4.out', 'run_d-d5.out', 'run_d-d2.out', 'run_b-1.out', 'run_b-2.out']
mt = [os.path.getmtime(f) for f in order]
assert all(y >= x for x, y in zip(mt, mt[1:])), 'the files are not in the order of the chain'
t_sh = os.path.getmtime('chain1.sh'); t_first = os.path.getmtime('kmax.err'); t_end = mt[-1]; t_fin = os.path.getmtime('finish.log')
assert t_sh <= t_first <= mt[0] and t_end <= t_fin
import math
hms = lambda t: datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime('%H:%M:%S')
whole = (t_end - t_sh) / 60.0; longest = max(y - x for x, y in zip([t_first] + mt, mt)) / 60.0
assert whole > 15 and longest < 15
new_runs = ['after1644.out', 'run_h.out', 'after2.out']
chain = ('after the lemmas E7 and K_2 went into the counter, all test programs were run again as ONE background command (`chain1.sh`) that started them one after another. By the file times it began between %s (the time of `chain1.sh`) and %s (the time of `kmax.err`, the error file of its second program; the first program\'s files were written again later) and ended at %s UTC (`run_b-2.out`): about %d minutes, which is MORE than the fifteen minutes that the brief allows for a run. No single process in it ran longer than %d minutes, and no second Python process of mine ran beside it. Shell one-offs did run while it ran, as the file times show: I wrote the source parts of this text and the edit scripts by shell here-documents, read files with grep and sed, and ran three small sed scripts (`fix_edit.sh`, `fix_edit2.sh`, `add_float.sh`). `finish.sh` (the last table, run (g2), the floating-point check, the edits of the sources) I started by hand as one foreground command within seconds of the chain\'s end, which I had seen in its log by a reading command and by the notice of the end of the background command; it ran its programs one after another and ended at %s. I name all this because the brief\'s limit may be meant for the whole command. (Account corrected after referee r1644b\'s report, its change 5, from my own file times; as returned: "from 04:54 to 05:11 UTC, at least 17 minutes", "no second process of mine".) *After the reports* every program (`after1644.py`, `run_h.py`, `after2.py`, the edit scripts and this assembling program) was a single foreground run through the wrapper, one at a time; no chain.' % (hms(t_sh), hms(t_first), hms(t_end), int(round(whole)), int(math.ceil(longest)), hms(t_fin)))
'''
m = m[:a] + new_chain + m[b:]
old = "rep = {'@@CHAIN@@': chain,"
assert m.count(old) == 1
checks = r'''# ---- after the referees' reports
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
rep = {'@@N_H@@': str(N_H), '@@N_FILE@@': str(N_FILE), '@@N_G12@@': str(N_G12), '@@N_BOTH2@@': str(N_BOTH2), '@@N_EQ@@': str(N_EQ), '@@RETURNED@@': RETURNED, '@@CHAIN@@': chain,'''
m = m.replace(old, checks)
c = m.index('# the final message: the same text with parts 2 and 3 shortened')
m = m[:c] + "print('after the reports: %d counts in run (h); %d on file')\n" .replace("%d counts in run (h); %d on file')", "%d counts in run (h); %d on file' % (N_H, N_FILE))")
open('mk_result.py', 'w', encoding='utf-8').write(m)
print('mk_result.py changed')
