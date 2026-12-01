"""Role K23, after the referee's report.  Makes result.md from result.as-returned.md (which stays untouched): the new
part 0, the replacements of revise_repl.txt and revise_repl2.txt (every old text must stand exactly once), Remark F
before part 2, part 8 at the end, the lines of the runs added after the report; asserts that every quotation in the
list below stands in the file it is quoted from; writes the sha256 of the result."""
import re, hashlib
E = '/home/agent3/lean/lift-check/even/'
src = open('result.as-returned.md').read()
lines = src.split('\n')
assert lines[4].startswith('**It is the full statement of my role, which is the setting M only: proved on paper with one computed table, and tested by exact counts; no referee has read it;')
lines[4] = open('new-part0.md').read().rstrip('\n')
txt = '\n'.join(lines); n_repl = 0
for fn in ('revise_repl.txt', 'revise_repl2.txt'):
    for b in open(fn).read().split('\n#####\n'):
        if not b.strip(): continue
        old, new = b.split('\n=====>\n'); old = old.strip('\n'); new = new.strip('\n')
        assert txt.count(old) == 1, (fn, txt.count(old), old[:80])
        txt = txt.replace(old, new); n_repl += 1
assert txt.count('\n## 2. The proofs\n') == 1
txt = txt.replace('\n## 2. The proofs\n', '\n' + open('remark-f.md').read().rstrip('\n') + '\n\n## 2. The proofs\n')
txt = txt.rstrip('\n') + '\n\n' + open('part8.md').read().rstrip('\n') + '\n'
# the runs added after the report: the first line and the two new lines of each output
blocks = []; tot = {'multisets': 0, 'with such a signing': 0, 'in a configuration': 0, 'middle': 0, 'v_not_vi': 0}; mx = 0; mx_v = 0
for f in [l.strip() for l in open('newruns.txt') if l.strip()]:
    out = open(f).read().rstrip('\n').split('\n'); assert open(f.replace('.out', '.err')).read() == '', f
    m = re.match(r'seed (\d+)( \((\w+)\))?, (\d+) s: multisets of twenty-three elements in the setting M: (\d+) ', out[0]); assert m, f
    keep = [out[0]] + [l for l in out if "(X1')" in l or 'the middle case of Theorem 1' in l]; assert len(keep) == 3, f
    blocks.append('`test_m23.py %s 300%s` (`%s`):\n\n```\n%s\n```' % (m.group(1), (' ' + m.group(3)) if m.group(3) else '', f, '\n'.join(keep)))
    tot['multisets'] += int(m.group(5))
    g = re.search(r"\('multisets with such a signing', (\d+)\), \('of the multisets, in a configuration', (\d+)\)", keep[1]); assert g, f
    tot['with such a signing'] += int(g.group(1)); tot['in a configuration'] += int(g.group(2))
    g = re.search(r"\('\(v\) fails', \[(\d+), (\d+)\]\), \('\(v\) holds, \(vi\) fails', \[(\d+), (\d+)\]\), \('\(v\) or \(vi\) fails', \[(\d+), (\d+)\]\)", keep[2]); assert g, f
    tot['middle'] += int(g.group(5)); tot['v_not_vi'] += int(g.group(3)); mx = max(mx, int(g.group(6))); mx_v = max(mx_v, int(g.group(4)))
assert tot['with such a signing'] == tot['in a configuration']
newruns = '\n\n'.join(blocks) + ('\n\nTogether (the sums are taken from these lines by `revise.py`): %d multisets; %d of them with a signing bad at a divisor, all levels live, with two primes from 11 on, all %d in a configuration of Proposition X; %d in the middle case of Theorem 1, of them %d with (v) and without (vi); the largest count met in the middle case: %d, with (v) and without (vi): %d.' % (tot['multisets'], tot['with such a signing'], tot['in a configuration'], tot['middle'], tot['v_not_vi'], mx, mx_v))
assert mx <= 947054
assert txt.count('{{NEWRUNS}}') == 1
txt = txt.replace('{{NEWRUNS}}', newruns)
txt = re.sub(r'\{\{FILE:([^}]+)\}\}', lambda m: open(m.group(1)).read().rstrip('\n'), txt)
assert '{{' not in txt
# quotations: each must stand in its file
Q = [("I assumed the text wrong and could not break it. I found no gap in a proof, no number that differs from my recomputation, and no multiset against any statement.", 'round23/report-referee-k23.md'),
     ('What must change is credit, three "Given" lines, wording in a few places, and one bound that is true but not the best. No number of a numbered statement changes unless the author takes the sharper middle bound (change 6).', 'round23/report-referee-k23.md'),
     ('7326 multisets of twenty-three elements went through my own exact counter, every divisor, with no failure and none above 947100', 'round23/report-referee-k23.md'),
     ('for P = ∅ this is T18\'s Tool 1 (T21\'s Tool A) with its s_G and its sentence on the sum, for any prime; new here: the cofactor D(P), that is (H0), (H1) and the shifts in (H2), (H3), as an if and only if', 'round23/report-referee-k23.md'),
     ('in the setting M, a signing bad at a divisor with all levels live and at least two primes from 11 on lies in X(B)', 'round23/report-referee-k23.md'),
     ('(X1) reads "every signing bad at some 13^a·11^b·D(P) lies in X(B)", and the cofactor f in the proof of M2 (b) is 1 for every signing that exists', 'round23/report-referee-k23.md'),
     ('my own argument, read by nobody', 'round23/report-referee-k23.md'), ('my own argument, unread', 'round23/report-referee-k23.md'),
     ('The largest I met in this case is 947034.', 'round23/report-referee-k23.md'),
     ('512 with a full group without one, 76 with two full groups', 'round23/report-referee-k23.md'),
     ('in my last two runs: 758 multisets, 54 of them in a configuration, no failure', 'round23/report-referee-k23.md'),
     ('by its own account without opening K23\'s folder', 'round23/report-referee-k23.md'),
     ('the S11 signings, the two configurations, the two forced coincidences for the whole setting M, (ix), (x) with the formula, "23 need not divide n" and the formula by modulus. None of these is one text\'s alone.', 'round23/report-referee-k23.md'),
     ('Lemma H as a statement, (X3), (X4), Proposition T3, 18 and 12 at 19, the non-disjoint half of Proposition 4, and the remark in (A3)', 'round23/report-referee-k23.md'),
     ('the pairing by Lemma G (i) is Q3\'s', 'round23/report-referee-k23.md'),
     ("definition of the single structure is K23's word for word", 'round23/report-referee-k23.md'),
     ('ε|T is a bad signing of the multiset T', 'quarter/three/result.md'),
     ('whatever the cofactor', 'round21/t21/result.final.md'), ("Step 0's conclusion for 11 holds up to thirty elements", 'round21/t21/result.final.md'), ('all levels live for B', 'round21/t21/result.final.md'),
     ("and its (a) is also its second referee's O4", 'round21/t21/result.final.md'),
     ('without assuming that a is live', 'round21/k21/result.final.md'), ('live or not', 'round21/k21/result.final.md'), ('not checked by me', 'round21/k21/result.final.md'),
     ('a full group G has sizes of one parity and a common sum s_G of that parity with |s_G| at most its least size; the sum of all signs is 5·Σ_G s_G', 'round19/t18/result.final.md'),
     ('T23 and K23 describe the same sets, signing for signing.', 'round23/report-referee-t23a.md'),
     ('All 8 counts equal K23\'s Proposition T3 (1)', 'round23/report-referee-t23b.md'),
     ('K23\'s "+ 2·[23 ∈ Π] − 2·[11, 23 ∈ Π]" is T23\'s "+ 2·[11 ∉ Π and 23 divides the modulus]"', 'round23/report-referee-t23b.md'),
     ("The setting M is the same set in O23, T23 and K23; every multiset lies in exactly one of O23's range and K23's.", 'round23/report-referee-o23.md'),
     ('uses no number for twenty-two elements', 'round23/report-referee-n22.md'),
     ('Otherwise |Z°_19| ≤ 18', 'round23/t23/result.as-returned.md'), ('T_19 does not contain S_3', 'round23/t23/result.as-returned.md'), ('947056', 'round23/t23/result.as-returned.md'),
     ('947100 − 4b − 2·C(a+b, 3) − 2·C(a+b, 2) − 2·C(h, 2) − 2·[S_3 ⊂ T_19]', 'round23/t23/result.as-returned.md'),
     ('that is not in the setting M', 'round23/o23/result.as-returned.md'), ('at most **936492** bad signings of 8388608', 'round23/o23/result.as-returned.md'), ('ν′(22) ≤ 23504', 'round23/o23/result.as-returned.md'),
     ('ν′(22) = 8206', 'round23/n22/result.as-returned.md'),
     ('I found no gap, no counterexample and no number that differs.', 'round23/message-k23-after-referee.txt'), ('I found no gap, no wrong number and no counterexample: every statement of O23 holds', 'round23/message-k23-after-referee.txt'),
     ('Every numbered statement holds, and ν′(22) = 8206 with its "exactly if" stands, given the earlier texts.', 'round23/message-k23-after-referee.txt')]
for q, f in Q:
    assert q in txt, ('not in my text', q[:60])
    assert q in open(E + f).read(), ('not in its file', f, q[:60])
open('result.md', 'w').write(txt)
h = hashlib.sha256(txt.encode()).hexdigest()
open('result.after-referee.sha256', 'w').write(h + '  result.md\n')
print('result.md: %d bytes, %d lines; replacements made: %d; quotations checked: %d; runs added: %s; sha256 %s' % (len(txt.encode()), txt.count('\n'), n_repl, len(Q), tot, h))
