"""experiments_compare.py [show] -- the two blind readings of the book's experiments (readers/experiments-A-NN-report.md, experiments-B-NN-report.md,
NN = 01 to 12) set side by side, meal by meal.  A line of a reading: series-number | date | time eaten | what was eaten | time empty | words |
time nearly empty | flags | vials (see readers/brief-experiments-HOW-TO-READ.txt).  The lines of one experiment are paired in their order.
Writes meals.tsv (every line of either reader, with what the other has) and prints the counts."""
import re, sys, os, glob
R = '/home/agent2/beaumont/readers/'
def read(letter):
    out = {}; notes = {}
    for nn in range(1, 13):
        p = R + 'experiments-%s-%02d-report.md' % (letter, nn)
        if not os.path.exists(p): print('NOT THERE YET:', p); continue
        for l in open(p, encoding='utf-8'):
            l = l.rstrip('\n')
            if not re.match(r'^\d-\d+ \|', l): continue
            unsure = ' '.join(re.findall(r'\(unsure:.*\)\s*$', l)); body = re.sub(r'\s*\(unsure:.*\)\s*$', '', l)
            c = [x.strip() for x in body.split(' | ')]
            if len(c) != 9: print('A LINE WITHOUT NINE FIELDS (%s, piece %02d): %s' % (letter, nn, l[:90])); continue
            out.setdefault(c[0], []).append(c + [unsure, '%02d' % nn])
    return out
def mins(t):
    m = re.match(r'^(\d{1,2}):(\d\d)$', t); return int(m.group(1)) * 60 + int(m.group(2)) if m else None
def lengths(letter):          # the second pass: for meals without an hour of emptiness, the length of digestion where the text states it in words (id | time eaten | H:MM | "words")
    out = {}
    for p in sorted(glob.glob(R + 'experiments-%s-*-lengths-report.md' % letter)):
        for l in open(p, encoding='utf-8'):
            m = re.match(r'^(\d-\d+) \| (\S+) \| (\d+):(\d\d) \| (.*)$', l.rstrip('\n'))
            if m: out[(m.group(1), m.group(2))] = (int(m.group(3)) * 60 + int(m.group(4)), re.sub(r'\s*\(unsure:.*\)\s*$', '', m.group(5)))
    return out
LA, LB = lengths('A'), lengths('B')
print('lengths stated in words: by A %d meals, by B %d, the same meal and the same length by both %d' % (len(LA), len(LB), sum(1 for k in LA if k in LB and LA[k][0] == LB[k][0])))
A, B = read('A'), read('B'); ids = sorted(set(A) | set(B), key=lambda s: (int(s.split('-')[0]), int(s.split('-')[1])))
rows = []; n_exp = {'both': 0, 'A only': 0, 'B only': 0}; n_lines_differ = 0
for i in ids:
    a, b = A.get(i, []), B.get(i, [])
    n_exp['both' if a and b else 'A only' if a else 'B only'] += 1
    if a and b and len(a) != len(b): n_lines_differ += 1
    if len(a) == len(b) and len(a) > 1:          # several lines for one experiment: pair them by the time eaten and by whether the food was put in on a string, where that tells them apart
        kf = lambda c: (c[2], 'string' in c[7])
        if sorted(map(kf, a)) == sorted(map(kf, b)) and len(set(map(kf, a))) == len(a): b = [next(y for y in b if kf(y) == kf(x)) for x in a]
    for k in range(max(len(a), len(b))):
        x = a[k] if k < len(a) else None; y = b[k] if k < len(b) else None
        rows.append((i, k + 1, x, y))
print('%d experiments: in both readings %d, in A only %d, in B only %d; experiments where the readers give different numbers of lines: %d' % (len(ids), n_exp['both'], n_exp['A only'], n_exp['B only'], n_lines_differ))
both = [r for r in rows if r[2] and r[3]]
none_a = sum(1 for r in both if r[2][2] == 'NONE'); none_b = sum(1 for r in both if r[3][2] == 'NONE'); none_both = sum(1 for r in both if r[2][2] == 'NONE' and r[3][2] == 'NONE')
print('lines in both: %d; "NONE" (no meal followed) by A %d, by B %d, by both %d' % (len(both), none_a, none_b, none_both))
meals = [r for r in both if r[2][2] != 'NONE' and r[3][2] != 'NONE']
eat_same = sum(1 for r in meals if r[2][2] == r[3][2]); emp_same = sum(1 for r in meals if r[2][4] == r[3][4])
both_times = [r for r in rows if (r[2] and mins(r[2][2]) is not None and mins(r[2][4]) is not None) or (r[3] and mins(r[3][2]) is not None and mins(r[3][4]) is not None)]
agree = [r for r in both_times if r[2] and r[3] and r[2][2] == r[3][2] and r[2][4] == r[3][4]]
print('meals by both: %d; the same time eaten %d; the same time empty (or "-" by both) %d' % (len(meals), eat_same, emp_same))
print('meals for which either reader gives both times: %d; the readers agree on both times in %d' % (len(both_times), len(agree)))
fl = lambda c: set(x.strip() for x in c[7].split(',') if x.strip() not in ('-', ''))
for w in ('mixed', 'string', 'unwell', 'exercise', 'rest'):
    print('   flag "%s": by A %d, by B %d, by both %d (of %d meals by both)' % (w, sum(1 for r in meals if w in fl(r[2])), sum(1 for r in meals if w in fl(r[3])), sum(1 for r in meals if w in fl(r[2]) and w in fl(r[3])), len(meals)))
if len(sys.argv) > 1 and sys.argv[1] == 'show':
    for r in rows:
        x, y = r[2], r[3]
        if not x or not y: print('ONE READER ONLY %s line %d: %s' % (r[0], r[1], (x or y)[:5])); continue
        if (x[2] == 'NONE') != (y[2] == 'NONE'): print('MEAL OR NOT %s: A [%s | %s | %s]  B [%s | %s | %s]' % (r[0], x[2], x[3][:50], x[4], y[2], y[3][:50], y[4])); continue
        if x[2] != y[2] or x[4] != y[4]: print('TIMES DIFFER %s line %d: A eaten %s empty %s (%s) | B eaten %s empty %s (%s) | %s' % (r[0], r[1], x[2], x[4], x[5][:40], y[2], y[4], y[5][:40], x[3][:40]))
with open('/home/agent2/beaumont/meals.tsv', 'w', encoding='utf-8') as f:
    f.write('# Every line of the two readings of the experiments, side by side (experiments_compare.py). agree: "yes" if both give the same time eaten and the same time empty. minutes: time empty less time eaten (how = clock), or the length the text states in words where both readers give the same (how = words).\n')
    f.write('# id\tline\tpiece\tdate_A\tdate_B\teaten_A\teaten_B\tempty_A\tempty_B\tnearly_A\tnearly_B\tflags_A\tflags_B\tvials_A\tvials_B\tagree\tminutes\thow\tfood_A\tfood_B\twords_A\twords_B\tunsure_A\tunsure_B\n')
    for i, k, x, y in rows:
        g = lambda c, j: c[j] if c else ''
        ok = bool(x and y and x[2] == y[2] and x[4] == y[4]); d = ''; how = ''
        if ok and mins(x[2]) is not None and mins(x[4]) is not None: d = str((mins(x[4]) - mins(x[2])) % 1440); how = 'clock'
        elif ok and x[4] == '-' and (i, x[2]) in LA and (i, y[2]) in LB and LA[(i, x[2])][0] == LB[(i, y[2])][0] and not (len([r_ for r_ in rows if r_[0] == i and r_[2] and r_[2][2] == x[2]]) > 1): d = str(LA[(i, x[2])][0]); how = 'words'
        f.write('\t'.join([i, str(k), g(x, 10) or g(y, 10), g(x, 1), g(y, 1), g(x, 2), g(y, 2), g(x, 4), g(y, 4), g(x, 6), g(y, 6), g(x, 7), g(y, 7), g(x, 8), g(y, 8), 'yes' if ok else 'no', d, how, g(x, 3), g(y, 3), g(x, 5), g(y, 5), g(x, 9), g(y, 9)]) + '\n')
