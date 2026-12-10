"""paper_count.py REAL-BEES.json PAPER-MARKS.json -- the paper's own count of the trip on which a bee's round first came, from the marks in its
Table S1 (read out of the Word file by doc_marks.py).  The table's legend: "For each bee, the trapline (the most common five-flower visitation
sequence excluding revisits) is highlighted in bold. Optimal bouts (shortest possible sequence visiting all flowers once) are highlighted in
yellow."  On 10 December 2026 a fresh reader of a draft letter found a rule that gives the paper's "17.57"; this program holds that rule against
the bold print, trip by trip, and counts by the bold print what the paper counts.
THE RULE: leave out a landing on the flower the bee has just left; a trip HOLDS THE ROUND if the bee's own commonest round (1 2 3 4 5 or
5 4 3 2 1) then stands in it as an unbroken run.  (The reader's rule took either round; that differs in one trip.)
Prints: rule against bold, and yellow against "the round and nothing else once such landings are left out"; the first bold trip of each bee,
the mean, its standard error and the span beside the paper's; whether the figures of the paper's Table 1 rise with those trips; the share of
each bee's trips in bold beside the paper's, as filed and with a 5 at the head of bee 3's trip 22; and, for the paper's rule that a bee was
watched "until they visited all flowers in at least five consecutive foraging bouts", each bee's longest run of such trips in the first
phase.  Lines beginning FIG are read by make-numbers.py; lines beginning PC are rows of a table."""
import json, math, re, statistics as st, sys
J = json.load(open(sys.argv[1], encoding='utf-8')); M = json.load(open(sys.argv[2], encoding='utf-8'))
first = {k: [b for b in v if not b['second_phase']] for k, v in J['bees'].items()}; assert sum(len(v) for v in first.values()) == 202
marks = {k: {x['bout']: x for x in v} for k, v in M.items()}
for k, v in J['bees'].items(): assert [(b['bout'], b['seq']) for b in v] == [(x['bout'], x['seq']) for x in M[k]], k
squeeze = lambda s: re.sub(r'(.)\1+', r'\1', s); se = lambda x: st.stdev(x) / math.sqrt(len(x))
own = {k: max(('12345', '54321'), key=lambda t: sum(1 for b in v if t in squeeze(b['seq']))) for k, v in first.items()}
holds = lambda k, s: own[k] in squeeze(s); either = lambda s: '12345' in squeeze(s) or '54321' in squeeze(s)
bold = lambda k, b: 'B' in marks[k][b['bout']]['bold']; yellow = lambda k, b: 'Y' in marks[k][b['bout']]['high']
# ---- the rule against the bold print, the yellow against the round alone
print('FIG own_round_up %d' % sum(1 for v in own.values() if v == '12345')); print('FIG own_round_down %d' % sum(1 for v in own.values() if v == '54321'))
dis = [(k, b['bout'], b['seq']) for k, v in sorted(first.items()) for b in v if holds(k, b['seq']) != bold(k, b)]
print('FIG trips_first_phase %d' % sum(len(v) for v in first.values())); print('FIG trips_in_bold %d' % sum(1 for k, v in first.items() for b in v if bold(k, b)))
print('FIG rule_and_bold_differ %d' % len(dis)); print('   ' + ('; '.join('bee %s trip %d %s' % d for d in dis) or 'in no trip'))
dis2 = [(k, b['bout'], b['seq']) for k, v in sorted(first.items()) for b in v if either(b['seq']) != bold(k, b)]; print('FIG either_round_and_bold_differ %d' % len(dis2)); print('   ' + ('; '.join('bee %s trip %d %s' % d for d in dis2) or 'in no trip'))
disy = [(k, b['bout'], b['seq']) for k, v in sorted(first.items()) for b in v if (squeeze(b['seq']) in ('12345', '54321')) != yellow(k, b)]
print('FIG trips_in_yellow %d' % sum(1 for k, v in first.items() for b in v if yellow(k, b))); print('FIG round_alone_and_yellow_differ %d' % len(disy)); print('   ' + ('; '.join('bee %s trip %d %s' % d for d in disy) or 'in no trip'))
print('FIG bold_in_second_phase %d' % sum(1 for k, v in J['bees'].items() for b in v if b['second_phase'] and bold(k, b)))
# which LANDINGS are bold (the blind checker's point, 10 December: the lines above ask only which trips have bold).  The rule: every run of the bee's
# round, from its first landing to its last with the second landings inside it, and a second landing next to the run.  Trips in which the print is otherwise:
def run_mask(k, sq):
    m = ['.'] * len(sq); idx = [0]
    for i in range(1, len(sq)):
        if sq[i] != sq[i - 1]: idx.append(i)
    z = ''.join(sq[i] for i in idx); p = z.find(own[k])
    while p >= 0:
        a, e = idx[p], idx[p + 4]
        while a > 0 and sq[a - 1] == sq[a]: a -= 1
        while e + 1 < len(sq) and sq[e + 1] == sq[e]: e += 1
        for i in range(a, e + 1): m[i] = 'B'
        p = z.find(own[k], p + 1)
    return ''.join(m)
dl = [(k, b['bout'], b['seq'], marks[k][b['bout']]['bold'], run_mask(k, b['seq'])) for k, v in sorted(first.items()) for b in v if marks[k][b['bout']]['bold'] != run_mask(k, b['seq'])]
print('FIG landings_rule_and_bold_differ_in_trips %d' % len(dl)); print('   ' + ('; '.join('bee %s trip %d %s printed %s rule %s' % d for d in dl) or 'in no trip'))
# ---- the first bold trip of each bee
TABLE1 = {'1': 0.91, '2': 0.95, '3': 0.84, '4': 0.97, '5': 0.73, '6': 0.91, '7': 0.81}          # the paper's Table 1, first row, as looks_after.py has it
fb = {k: next(b['bout'] for b in v if bold(k, b)) for k, v in first.items()}; vals = [fb[k] for k in sorted(fb)]
assert vals == [next(b['bout'] for b in v if either(b['seq'])) for k, v in sorted(first.items())]
print('FIG paper_first_trips ' + ' '.join(map(str, vals))); print('FIG paper_mean %.2f' % st.mean(vals)); print('FIG paper_se %.2f' % se(vals)); print('FIG paper_span_lo %d' % min(vals)); print('FIG paper_span_hi %d' % max(vals))
# the paper's "±1.79" (the blind checker's point): seven whole numbers with the mean 17.57 sum to 123; which sums of their squares would give a standard error that
# rounds to 1.79, and can any be had?  (The squares of whole numbers sum to an odd number when the numbers do.)
assert ['%.2f' % (t / 7) for t in (122, 123, 124)] == ['17.43', '17.57', '17.71']
sq = [q for q in range(2162, 3000) if '%.2f' % (math.sqrt((q - 123 * 123 / 7) / 6) / math.sqrt(7)) == '1.79']; print('FIG sums_of_squares_giving_1_79 %s' % (' '.join(map(str, sq)) or 'none')); print('FIG of_them_odd %d' % sum(1 for q in sq if q % 2)); print('FIG my_sum_of_squares %d' % sum(x * x for x in vals))
order = sorted(sorted(fb), key=lambda k: (fb[k], TABLE1[k])); rising = all(TABLE1[a] <= TABLE1[b] for a, b in zip(order, order[1:]))
print('FIG table_rises_with_these_trips %s' % ('yes' if rising else 'no'))
for k in order: print('PC | %d | %s | %.2f' % (fb[k], k, TABLE1[k]))
same = [(a, b) for a in sorted(fb) for b in sorted(fb) if a < b and fb[a] == fb[b] and TABLE1[a] != TABLE1[b]]; print('FIG pairs_at_one_trip_with_two_figures %d' % len(same)); print('   ' + '; '.join('bees %s and %s at trip %d: %.2f and %.2f' % (a, b, fb[a], TABLE1[a], TABLE1[b]) for a, b in same))
# ---- the first YELLOW trip of each bee: the paper's "optimal bout".  The first row of its Table 1 is headed "Number of bouts to first appearance of an
# optimal sequence": are its seven figures one rising curve by these trips (equal trips equal figures, a later trip a higher figure), and by the bold ones?
fy = {k: next(b['bout'] for b in v if yellow(k, b)) for k, v in first.items()}; yv = [fy[k] for k in sorted(fy)]
print('FIG yellow_first_trips ' + ' '.join(map(str, yv))); print('FIG yellow_mean %.2f' % st.mean(yv)); print('FIG yellow_se %.2f' % se(yv)); print('FIG yellow_span_lo %d' % min(yv)); print('FIG yellow_span_hi %d' % max(yv))
y5 = [b['bout'] for b in first['5'] if yellow('5', b)]; print('FIG bee5_first_two_yellow_trips %d %d' % (y5[0], y5[1])); print('FIG yellow_span_lo_without_bee5_first %d' % min([fy[k] for k in fy if k != '5'] + [y5[1]]))          # Text S1 has "(14-28)" for this range
later = [k for k in sorted(fy) if fy[k] != fb[k]]; assert all(fy[k] > fb[k] for k in later); print('FIG bees_whose_first_yellow_trip_is_later %s' % ' '.join(later))
print('   ' + '; '.join('bee %s: first bold trip %d "%s", first yellow trip %d "%s"' % (k, fb[k], next(b['seq'] for b in first[k] if b['bout'] == fb[k]), fy[k], next(b['seq'] for b in first[k] if b['bout'] == fy[k])) for k in later))
def out_of_step(f): return [(a, b) for a in sorted(f) for b in sorted(f) if a < b and ((f[a] < f[b] and TABLE1[a] >= TABLE1[b]) or (f[a] > f[b] and TABLE1[a] <= TABLE1[b]) or (f[a] == f[b] and TABLE1[a] != TABLE1[b]))]
def firsts(seq):
    o = ''
    for c in seq:
        if c not in o: o += c
    return o
mine_loose = {k: next(b['bout'] for b in v if firsts(b['seq']) in ('12345', '54321')) for k, v in first.items()}          # section 4's count: first landings in order, every other landing left out
mine_exact = {k: next(b['bout'] for b in v if b['seq'] in ('12345', '54321')) for k, v in first.items()}                  # section 1's exact round: nothing else at all
print('FIG my_looser_first_trips ' + ' '.join(str(mine_loose[k]) for k in sorted(mine_loose))); print('FIG my_exact_first_trips ' + ' '.join(str(mine_exact[k]) for k in sorted(mine_exact)))
for name, f in (('yellow', fy), ('bold', fb), ('my_looser_count', mine_loose), ('my_exact_count', mine_exact)):
    o = out_of_step(f); print('FIG pairs_out_of_step_by_%s %d' % (name, len(o))); print('   ' + ('; '.join('bees %s and %s (trips %d and %d, figures %.2f and %.2f)' % (a, b, f[a], f[b], TABLE1[a], TABLE1[b]) for a, b in o) or 'none'))
for k in sorted(sorted(fy), key=lambda k: (fy[k], TABLE1[k])): print('PY | %d | %d | %s | %.2f' % (fy[k], fb[k], k, TABLE1[k]))
# ---- the share of each bee's trips in bold; and with one more for bee 3
cnt = {k: sum(1 for b in v if bold(k, b)) for k, v in sorted(first.items())}; per = [100 * cnt[k] / len(first[k]) for k in sorted(first)]
print('FIG bold_trips_by_bee ' + ' '.join('%d/%d' % (cnt[k], len(first[k])) for k in sorted(first))); print('FIG share_mean %.2f' % st.mean(per)); print('FIG share_se %.2f' % se(per))
b22 = next(b for b in first['3'] if b['bout'] == 22); patched = '5' + b22['seq']; assert b22['seq'] == '4321' and holds('3', patched) and not bold('3', b22)
per3 = [100 * (cnt[k] + (k == '3')) / len(first[k]) for k in sorted(first)]; print('FIG bee3_trip22_as_filed %s' % b22['seq']); print('FIG share_mean_with_that_5 %.2f' % st.mean(per3)); print('FIG share_se_with_that_5 %.2f' % se(per3))
others = [k for k in sorted(first) if k != '3' and abs(st.mean([100 * (cnt[j] + (j == k)) / len(first[j]) for j in sorted(first)]) - 27.13) < 0.005]; print('FIG other_bees_whose_one_more_trip_gives_27_13 %s' % (' '.join(others) or 'none'))
# ---- the stopping rule: trips with all five flowers, running, in the first phase (the longest run, and the run at its end)
def at_end(v, patch=None):
    n = 0
    for b in reversed(v):
        s = patch if patch and b['bout'] == 22 else b['seq']
        if set('12345') <= set(s): n += 1
        else: break
    return n
def longest(v, patch=None):
    best = cur = 0
    for b in v:
        s = patch if patch and b['bout'] == 22 else b['seq']; cur = cur + 1 if set('12345') <= set(s) else 0; best = max(best, cur)
    return best
runs = {k: longest(v) for k, v in sorted(first.items())}; ends = {k: at_end(v) for k, v in sorted(first.items())}
print('FIG all_five_running_longest ' + ' '.join('%s:%d' % kv for kv in runs.items())); print('FIG all_five_running_at_the_end ' + ' '.join('%s:%d' % kv for kv in ends.items()))
short = [k for k, r in runs.items() if r < 5]; print('FIG bees_without_five_running %s' % (' '.join(short) or 'none')); assert short == ['3']
print('FIG bee3_longest_run_as_filed %d' % runs['3']); print('FIG bee3_longest_run_with_that_5 %d' % longest(first['3'], patched)); print('FIG others_longest_lo %d' % min(r for k, r in runs.items() if k != '3')); print('FIG others_longest_hi %d' % max(r for k, r in runs.items() if k != '3'))
# ---- the paper's "4.97±0.06" different flowers in the last five trips: as filed and with that 5 (the spread of the 35 trips over the root of 7)
def last5(patch=None):
    x = [len(set(patch if patch and k == '3' and b['bout'] == 22 else b['seq'])) for k, v in sorted(first.items()) for b in v[-5:]]; return sum(x), len(x), st.mean(x), st.stdev(x) / math.sqrt(7)
for name, p in (('as_filed', None), ('with_that_5', patched)):
    s, n, m, d = last5(p); print('FIG last5_sum_%s %d' % (name, s)); print('FIG last5_mean_%s %.2f' % (name, m)); print('FIG last5_spread_%s %.2f' % (name, d))
    bm = [st.mean(len(set(p if p and k == '3' and b['bout'] == 22 else b['seq'])) for b in v[-5:]) for k, v in sorted(first.items())]; print('FIG last5_se_of_bee_means_%s %.2f' % (name, se(bm)))          # the other way to a spread: over the seven bees' own means
assert 22 in [b['bout'] for b in first['3'][-5:]]
x5 = [len(set(b['seq'])) for k, v in sorted(first.items()) for b in v[:5]]; print('FIG first5_mean %.2f' % st.mean(x5)); print('FIG first5_spread %.2f' % (st.stdev(x5) / math.sqrt(7)))          # the paper: "first five bouts, 2.29±0.35 flowers"
# ---- when a round became stable (the blind checker's "one thing", 10 December).  The paper's Figure 2: traplines "became stabilized (used in at least three
# consecutive bouts at the end of training) in six bees between bouts 24 and 35"; its Text S1: "The observed numbers of bouts (20 to 33)".  Each bee's closing run
# of trips that hold her round: its first trip and its third, for the bees that have three; as filed, with the 5 at the head of bee 3's trip 22, and with the
# checker's change of two characters (a 3 into her trip 16, a 5 into her trip 22 anywhere but at its head)
def closing(S):
    out = {}
    for k in sorted(S):
        n = 0
        for q in reversed(S[k]):
            if holds(k, q): n += 1
            else: break
        if n >= 3: out[k] = len(S[k]) - n + 1
    return out
def with_changes(ch):
    S = {k: [b['seq'] for b in first[k]] for k in sorted(first)}
    for (k, bout), q in ch.items(): S[k][bout - 1] = q
    return S
def all_four(S):
    per = [100 * sum(1 for q in S[k] if holds(k, q)) / len(S[k]) for k in sorted(S)]; x = [len(set(q)) for k in sorted(S) for q in S[k][-5:]]; run = []
    for k in sorted(S):
        best = cur = 0
        for q in S[k]: cur = cur + 1 if set('12345') <= set(q) else 0; best = max(best, cur)
        run.append(best)
    c = closing(S); third = sorted(v + 2 for v in c.values())
    return ('%.2f' % st.mean(per), '%.2f' % se(per)) == ('27.13', '3.46'), '%.2f' % st.mean(x) == '4.97', min(run) >= 5, len(c) == 6 and (third[0], third[-1]) == (24, 35), len(c) == 6 and (min(c.values()), max(c.values())) == (20, 33)
cases = [('as_filed', {}), ('with_that_5', {('3', 22): '54321'})] + [('two_changes_%s' % q, {('3', 16): '54321', ('3', 22): q}) for q in ('45321', '43521', '43251', '43215')]
for name, ch in cases:
    S = with_changes(ch); c = closing(S); a = all_four(S)
    print('FIG closing_%s bees %s; first trips %s; third trips %s' % (name, ' '.join(sorted(c)), ' '.join(str(c[k]) for k in sorted(c)), ' '.join(str(c[k] + 2) for k in sorted(c))))
    print('FIG fits_%s share:%s last5:%s five_running:%s figure2_24_to_35:%s text_s1_20_to_33:%s' % ((name,) + tuple('yes' if v else 'no' for v in a)))
# ---- every change of ONE character in the table of the first phase (a digit 1 to 5 put in anywhere, a digit taken out, a digit changed):
# which of them give the paper's share (27.13 and 3.46, by the rule above with each bee's round as it is), which the paper's 4.97 and 0.06,
# which leave every bee with five trips running on all five flowers; and which give all three
def edits(sq):
    out = set()
    for i in range(len(sq) + 1):
        for c in '12345': out.add(sq[:i] + c + sq[i:])
    for i in range(len(sq)):
        if len(sq) > 1: out.add(sq[:i] + sq[i + 1:])
        for c in '12345':
            if c != sq[i]: out.add(sq[:i] + c + sq[i + 1:])
    return sorted(out)
keys = sorted(first); seqs = {k: [b['seq'] for b in first[k]] for k in keys}; tried = 0; hit = {'share': [], 'last5': [], 'five': [], 'all': [], 'all_and_figure2': [], 'keep_figure2': []}
def figures(S):
    per = [100 * sum(1 for q in S[k] if holds(k, q)) / len(S[k]) for k in keys]; x = [len(set(q)) for k in keys for q in S[k][-5:]]; run = []
    for k in keys:
        best = cur = 0
        for q in S[k]: cur = cur + 1 if set('12345') <= set(q) else 0; best = max(best, cur)
        run.append(best)
    c = closing(S); third = sorted(v + 2 for v in c.values())
    return ('%.2f' % st.mean(per), '%.2f' % se(per)) == ('27.13', '3.46'), ('%.2f' % st.mean(x), '%.2f' % (st.stdev(x) / math.sqrt(7))) == ('4.97', '0.06'), min(run) >= 5, len(c) == 6 and (third[0], third[-1]) == (24, 35)
assert figures(seqs) == (False, False, False, True)
for k in keys:
    for i, q in enumerate(seqs[k]):
        for e in edits(q):
            tried += 1; S = dict(seqs); S[k] = seqs[k][:i] + [e] + seqs[k][i + 1:]; a, b, c, d = figures(S); tag = 'bee %s trip %d %s->%s' % (k, i + 1, q, e)
            if d: hit['keep_figure2'].append(tag)
            if a and b and c and d: hit['all_and_figure2'].append(tag)
            if a: hit['share'].append(tag)
            if b: hit['last5'].append(tag)
            if c: hit['five'].append(tag)
            if a and b and c: hit['all'].append(tag)
print('FIG one_character_changes_tried %d' % tried)
for name in ('share', 'last5', 'five', 'all', 'all_and_figure2'): print('FIG changes_giving_%s %d' % (name, len(hit[name]))); print('   ' + ('; '.join(hit[name][:12]) + (' ...' if len(hit[name]) > 12 else '') or 'none'))
