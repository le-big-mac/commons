"""recount_compare.py -- the recount on the first edition's page pictures (check/recount-1-report.md, recount-2-report.md) held against the meals
as the two readers of the 1838 text have them (meals.tsv).  A recount line: "page: number | date | time eaten | what was eaten | time empty
or 'length H:MM' | words".  The series follows from the page (146 to 161: second; 171 and 230: third; 241 to 250: fourth; an experiment that
began before the first page a reader had is found by its foods).  Prints every meal with its hours in both, and what differs."""
import re
U = '/home/agent2/beaumont/'
rd = lambda p: [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if not l.startswith('#')]
M = {}
for m in rd(U + 'meals.tsv'): M.setdefault(m[0], []).append(m)
mins = lambda t: int(t.split(':')[0]) * 60 + int(t.split(':')[1]) if re.match(r'^\d{1,2}:\d\d$', t) else None
n = same = differ = unpaired = 0; out = []
for k in (1, 2):
    for l in open(U + 'check/recount-%d-report.md' % k, encoding='utf-8'):
        l = l.rstrip('\n'); m = re.match(r'^(\d{3}|before): ?(\d+) \| (.*)$', l)
        if not m: continue
        note = ' '.join(re.findall(r'\((?:cut|unsure)[^)]*\)', l)); c = [x.strip() for x in re.sub(r'\s*\((?:cut|unsure)[^)]*\)', '', m.group(3)).split(' | ')]
        if len(c) != 5: out.append('A LINE WITHOUT SIX FIELDS: ' + l[:100]); continue
        c[1] = re.sub(r'\s*\[[^\]]*\]', '', c[1]); c[3] = re.sub(r'\s*\[[^\]]*\]', '', c[3])          # a reader's own remark in square brackets beside an hour ("no P. M. printed")
        page = m.group(1); num = m.group(2); ser = (2 if int(page) <= 161 else 3 if int(page) <= 230 else 4) if page != 'before' else (2 if k == 1 else 4)
        if k == 1 and page == 'before': ser = None
        cands = [(s, x) for s in ((ser,) if ser else (2, 3)) for x in M.get('%d-%s' % (s, num), [])]
        if c[1] == 'NONE':
            ok = any(x[5] == 'NONE' for s, x in cands); out.append('%s-%s NONE in the recount; in the readings %s' % (ser, num, 'NONE too' if ok else 'A MEAL: ' + '; '.join(x[18][:40] for s, x in cands))); continue
        best = [x for s, x in cands if x[5] == c[1]] or [x for s, x in cands if x[5] not in ('NONE', '')]
        if len(best) != 1 and cands:          # several meals: by the first word of the food
            w = lambda s_: set(re.findall(r'[a-z]{4,}', s_.lower())); best = sorted(best or [x for s, x in cands], key=lambda x: -len(w(x[18]) & w(c[2])))[:1]
        if not best: unpaired += 1; out.append('NOT PAIRED: ' + l[:110]); continue
        x = best[0]; n += 1
        e_ok = x[5] == c[1] or c[1] == '-'
        if c[3].startswith('length'):
            t = mins(c[3].split()[1]); m_ok = (x[16] != '' and int(x[16]) == t)
        elif c[3] == '-': m_ok = None
        else: m_ok = (x[7] == c[3] and x[8] == c[3])
        if 'cut' in note and (c[1] == '-' or c[3] == '-'): m_ok = None if c[3] == '-' else m_ok
        verdict = 'the same' if e_ok and m_ok else 'not to be compared (cut or no hour)' if e_ok and m_ok is None else 'DIFFERS'
        same += verdict == 'the same'; differ += verdict == 'DIFFERS'
        out.append('%-7s %-36s recount: eaten %s, empty %s | readings: eaten %s, empty %s%s | %s %s' % (x[0], c[2][:36], c[1], c[3], x[5], x[7] if x[7] != '-' else '-', (' (length %s min)' % x[16]) if x[17] == 'words' else '', verdict, note[:60]))
print('recount lines paired with a meal of the readings: %d; the same hours %d; differing %d; not comparable %d; not paired %d' % (n, same, differ, n - same - differ, unpaired))
print('\n'.join(out))
