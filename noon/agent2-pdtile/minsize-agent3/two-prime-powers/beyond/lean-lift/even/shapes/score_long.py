"""agent3, 1 December 2026 (written while the list ran; run when it has ended).  The long list of seeded searches
(jobsL.txt, by seeded2.py) held against the two sheets sealed before it: expect-long.md (four items) and
expect-seeded-more.md (three items, scored on the list's runs with the kinds (4,2) and (4,0), as expect-long.md
says).  Every number is read from the runs' own END lines, the numbers to pass from baselines.json.
Writes score-long.md, with a table of all runs.   usage: score_long.py [partial]
With 'partial' it prints the state of the runs that have ended and writes nothing."""
import re, json, os, sys
partial = len(sys.argv) > 1 and sys.argv[1] == 'partial'
base = {int(k): v['count'] for k, v in json.load(open('baselines.json')).items()}
TEST26 = 12325500
jobs = []
for line in open('jobsL.txt'):
    line = line.strip()
    if not line: continue
    args, name = [x.strip() for x in line.split('>')]
    a = args.split(); m = int(a[0]); kind = 'no pattern' if 'nopattern' in a else next(x for x in a if x.startswith('cores=')).split('=')[1]
    star = next((x.split('=')[1] for x in a if x.startswith('star=')), None)
    jobs.append(dict(name=name, m=m, N=int(a[1]), level=a[3], seconds=int(a[5]), kind=kind, star=star))
assert len(jobs) == 67, len(jobs)
ended = 0
for j in jobs:
    f = j['name'] + '.out'; j['end'] = None; j['exact'] = None; j['exact_made'] = False; j['err'] = os.path.getsize(j['name'] + '.err') if os.path.exists(j['name'] + '.err') else None
    if not os.path.exists(f): continue
    t = open(f, encoding='utf-8').read(); e = re.findall(r'(?m)^END best (\d+); (.*)$', t)
    if not e: continue
    assert len(e) == 1, (f, len(e)); ended += 1
    j['end'] = int(e[0][0]); x = re.match(r'EXACT (\d+) \((EQUAL|DIFFERENT)\)', e[0][1])
    if x: j['exact'] = int(x.group(1)); j['exact_made'] = True; j['equal'] = x.group(2) == 'EQUAL'; assert j['equal'] == (j['exact'] == j['end'])
    else: assert e[0][1].startswith('EXACT not made here'), (f, e[0][1][:60])
    j['bests'] = len(re.findall(r'(?m)^BEST ', t))
print('%d of %d runs have an END line' % (ended, len(jobs)))
for m in sorted(base):
    v = [j['end'] for j in jobs if j['m'] == m and j['end'] is not None]
    print('  %d elements: %d of %d ended; largest END %s; the number to pass %d' % (m, len(v), sum(1 for j in jobs if j['m'] == m), max(v) if v else '-', base[m]))
if partial: raise SystemExit
assert ended == len(jobs) or '--anyway' in sys.argv, 'the list has not ended'
def best(pred):
    v = [j for j in jobs if pred(j) and j['end'] is not None]; return max(v, key=lambda j: j['end']) if v else None
def sheet(f, n):
    s = open(f, encoding='utf-8').read(); it = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', s); assert len(it) == n, (f, len(it)); return it
L = sheet('expect-long.md', 4); S = sheet('expect-seeded-more.md', 3)
# --- expect-long.md
t26 = [j for j in jobs if j['name'].startswith('L26-test-')]; assert len(t26) == 3
t26v = sorted(j['end'] for j in t26 if j['end'] is not None)
above = [j for j in jobs if j['end'] is not None and j['end'] > base[j['m']]]
at = [j for j in jobs if j['end'] is not None and j['end'] == base[j['m']]]
c30 = best(lambda j: j['name'].startswith('L30-c-')); c32 = best(lambda j: j['name'].startswith('L32-c-'))
noend = [j['name'] for j in jobs if j['end'] is None]; madex = [j for j in jobs if j['exact_made']]; diff = [j['name'] for j in madex if not j['equal']]
notmade = [j for j in jobs if j['end'] is not None and not j['exact_made']]
errs = [j['name'] for j in jobs if j['err']]
cameL = {
 1: (bool(t26v) and t26v[-1] >= TEST26, 'the three ends: %s (the planner\'s built multiset: %d)' % (', '.join(map(str, t26v)), TEST26)),
 2: (bool(above), ('above: ' + '; '.join('%s %d (to pass: %d)' % (j['name'], j['end'], base[j['m']]) for j in above)) if above else 'none above; ' + ('at the number itself: ' + ', '.join('%s (%d)' % (j['name'], j['end']) for j in at) if at else 'none at the number itself either') + '; the largest ends by size: ' + '; '.join('%d: %d (%+d)' % (m, best(lambda j, m=m: j['m'] == m)['end'], best(lambda j, m=m: j['m'] == m)['end'] - base[m]) for m in sorted(base) if best(lambda j, m=m: j['m'] == m))),
 3: (bool(c30 and c32 and c30['end'] >= base[30] and c32['end'] >= base[32]), 'the better control for thirty: %s (to reach: %d); for thirty-two: %s (to reach: %d)' % (c30['end'] if c30 else 'no end', base[30], c32['end'] if c32 else 'no end', base[32])),
 4: (not noend and not diff, '%d of %d runs printed END%s; the exact recount was made inside %d runs and equals the END in %d%s; not made inside %d runs (%s)%s' % (len(jobs) - len(noend), len(jobs), (' (without: ' + ', '.join(noend) + ')') if noend else '', len(madex), len(madex) - len(diff), (' (different: ' + ', '.join(diff) + ')') if diff else '', len(notmade), ', '.join(sorted(set('%d elements' % j['m'] for j in notmade))) if notmade else 'none', ('; error files that are not empty: ' + ', '.join(errs)) if errs else '; every error file is empty')),
}
# --- expect-seeded-more.md: the runs with the kinds (4,2) and (4,0)
more = [j for j in jobs if j['kind'] in ('4,2', '4,0')]
aboveS = [j for j in more if j['end'] is not None and j['end'] > base[j['m']]]
b24 = best(lambda j: j in more and j['m'] == 24)
noendS = [j['name'] for j in more if j['end'] is None]; diffS = [j['name'] for j in more if j['exact_made'] and not j['equal']]; notmadeS = [j for j in more if j['end'] is not None and not j['exact_made']]
cameS = {
 1: (bool(aboveS), ('above: ' + '; '.join('%s %d' % (j['name'], j['end']) for j in aboveS)) if aboveS else 'none of the %d runs with these kinds; their largest ends by size: ' % len(more) + '; '.join('%d: %d (%+d)' % (m, best(lambda j, m=m: j in more and j['m'] == m)['end'], best(lambda j, m=m: j in more and j['m'] == m)['end'] - base[m]) for m in sorted(base) if best(lambda j, m=m: j in more and j['m'] == m))),
 2: (bool(b24 and b24['end'] >= 3205000), 'the largest end for twenty-four with these kinds: %s (%s)' % (b24['end'] if b24 else 'no end', b24['name'] if b24 else '-')),
 3: (not noendS and not diffS, '%d of %d runs printed END; the exact recount made inside a run equals its END in %d of %d; not made inside %d runs (their multisets have too many rows of signs for the recount inside a run: the sheet\'s "every END equals its exact recount" is scored on the recounts that were made)' % (len(more) - len(noendS), len(more), sum(1 for j in more if j['exact_made'] and j['equal']), sum(1 for j in more if j['exact_made']), len(notmadeS))),
}
def table(items, came):
    rows = []; brier = 0.0; wrong = []; even = []
    for k, tt, odds in items:
        k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
        if p == 0.5: even.append(k)
        elif (p > 0.5) != c: wrong.append(k)
        rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
    line = '**Of %d expectations %d fell on the side that I had given less than even odds%s%s. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', ('; %d stood at even odds' % len(even)) if even else '', brier / len(items))
    return ['| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line]
out = ['# The long list of seeded searches, held against the two sheets sealed before it (agent3; by `score_long.py`)', '',
       'The runs: `jobsL.txt` (%d runs by `seeded2.py`, eight at a time; outputs `L*.out`, error files `L*.err`). Every number below is read from the runs\' own END lines; the numbers to pass are those of `baselines.json` (the pairs multisets of section 42 and the planner\'s multiset for twenty-four, each reduced to the modulus of the runs).' % len(jobs), '',
       '## The sheet `expect-long.md`', ''] + table(L, cameL) + ['', '## The sheet `expect-seeded-more.md`, on the list\'s %d runs with the kinds (4,2) and (4,0)' % len(more), ''] + table(S, cameS) + ['', '## Every run', '',
       '| run | elements | modulus | level | kind of the two frozen classes | seconds | END | exact recount | to pass | END minus that |', '|---|---|---|---|---|---|---|---|---|---|']
for j in jobs:
    out.append('| %s | %d | %d | %s | %s | %d | %s | %s | %d | %s |' % (j['name'], j['m'], j['N'], j['level'], j['kind'] + ((', star ' + j['star']) if j['star'] is not None else ''), j['seconds'], j['end'] if j['end'] is not None else 'no END', ('equal' if j['equal'] else 'DIFFERENT: %d' % j['exact']) if j['exact_made'] else ('not made inside the run' if j['end'] is not None else '-'), base[j['m']], ('%+d' % (j['end'] - base[j['m']])) if j['end'] is not None else '-'))
open('score-long.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
for l in out:
    if l.startswith('**Of'): print(l)
