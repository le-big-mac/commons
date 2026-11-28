"""check-readme-remake.py -- the figures of the README's section on the remake that readme-remake.py does not itself take from an
output, held against the kept outputs.        python -I out28/check-readme-remake.py > out28/check-readme-remake.out   (run in ~/thunen)
Each line says what the README says and where the figure was found.  A figure that is in the README's text must also be in the
README: every check first looks for the README's own words."""
import os, re, json, subprocess, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(p): return open(os.path.join(HERE, p), encoding='utf-8').read()
R = ' '.join(rd('README.md').split()); bad = 0
def check(what, ok, found=''):
    global bad; print(('pass  ' if ok else 'FAIL  ') + what + ('   [' + str(found)[:200] + ']' if found != '' else '')); bad += not ok
def says(*phrases): return all(' '.join(p.split()) in R for p in phrases)
# ---- 1. outside the reckoning of rivers core.js has the lines of 27 November
old, new = rd('out28/core.before-crossings.js.txt').splitlines(), rd('core.js').splitlines()
def region(L, first, last):
    a = next(i for i, l in enumerate(L) if first in l); b = next(i for i, l in enumerate(L) if last in l); return a, b
oa, ob = region(old, '  function Net(', 'T.Net = Net'); na, nb = region(new, '  // Two kinds of point are added to the lines', 'T.Net = Net')
gone = [i for i, l in enumerate(old) if l not in set(new)]; came = [i for i, l in enumerate(new) if l not in set(old)]
check('the README says that outside the reckoning of rivers the two files have the same lines: every line of the file of 27 November that is not in today\'s lies in its river part (lines %d to %d), and every new line of today\'s in its river part (lines %d to %d)' % (oa + 1, ob + 1, na + 1, nb + 1),
      says('outside the reckoning of rivers the two files have the same lines') and all(oa <= i <= ob for i in gone) and all(na <= i <= nb for i in came), '%d lines gone, %d lines new' % (len(gone), len(came)))
fig = subprocess.run(['node', 'figures.js'], cwd=HERE, capture_output=True, text=True).stdout
check('"`figures.out` is the same": a fresh run of figures.js gives the kept file', says('`figures.out` is the same') and fig == rd('figures.out'))
a, b = rd('out28/test.27nov.out.txt').splitlines(), rd('test.out').splitlines()      # the output of 27 November, kept from the public site's copy of that day before this folder's was copied over it
diff = [k for k in range(min(len(a), len(b))) if a[k] != b[k]]
check('"`test.out` differs in one line, the river\'s": against the output of 27 November, kept as out28/test.27nov.out.txt', says('`test.out` differs in one line, the river\'s') and len(a) == len(b) and len(diff) == 1 and 'a river passing 6 miles from the town' in b[diff[0]], '%d and %d lines, differing at %s' % (len(a), len(b), diff[:3]))
# ---- 2. the river-net table against the kept run of the whole check
cc = rd('out28/crossing-check.out'); line = lambda key: next(l for l in cc.splitlines() if key in l)
def oldfig(key):
    m = re.search(r'the OLD program at half a mile lies from (-?[\d.]+) to (-?[\d.]+) mile of the fine new net, (-?[\d.]+) on average, another first decimal at (\d+) of 600 places', line(key)); return [float(m.group(k)) for k in (1, 2, 3)] + [int(m.group(4))]
f = oldfig('ten long rivers'); check('part 1: "0.23 mile too much on average, 0.54 at most, another first decimal at 527 of 600 places"', says('0.23 mile too much on average, 0.54 at most, another first decimal at 527 of 600 places') and round(f[2], 2) == 0.23 and round(f[1], 2) == 0.54 and f[3] == 527, f)
f = oldfig('a straight river through the town'); g = oldfig('the river that misses the town')
check('part 2: "0.10 mile, 494 of 600 places" and "0.002 mile, 8 places"', says('0.10 mile, 494 of 600 places', '0.002 mile, 8 places') and round(f[1], 2) == 0.10 and f[3] == 494 and round(g[1], 3) == 0.002 and g[3] == 8, (f, g))
f = oldfig('a river that ends on another'); check('part 3: "the old program is 0.12 mile out in the kept check"', says('the old program is 0.12 mile out in the kept check') and round(f[1], 2) == 0.12, f)
f = oldfig('a ring of river, lopsided to the town'); g = oldfig('the same ring, a mile by water at a half')
check('part 4: "0.016 mile on a ring of river with water at a tenth, 0.078 at a half" (too cheap: below the fine net)', says('0.016 mile on a ring of river with water at a tenth, 0.078 at a half') and round(-f[0], 3) == 0.016 and round(-g[0], 3) == 0.078, (f, g))
f = oldfig('a bend that passes a tenth of a mile from another river'); check('part 5: "0.14 mile, 300 of 600 places"', says('a bend a tenth of a mile from another river: 0.14 mile, 300 of 600 places') and round(f[1], 2) == 0.14 and f[3] == 300, f)
r5, r6, r7 = rd('referee28/fifth-report.md'), rd('referee28/sixth-report.md'), rd('referee28/seventh-report.md')
check('part 7: "0.09 mile, another first decimal at 213 of its 300 places" is the referee\'s fifth report', says('0.09 mile, another first decimal at 213 of its 300 places') and '0.091 mile' in r5 and '213 of 300' in r5)
check('part 9: "0.0085 mile, another first decimal at 5 of 300 places, another Taler at 53" is the referee\'s sixth report', says('0.0085 mile, another first decimal at 5 of 300 places, another Taler at 53') and '0.0085' in r6 and '| 5 | 0 | 53 |' in r6)
lo = rd('out28/leftover.out'); m = re.findall(r'stage 9 is out by ([\d.]+) at most, stage 10 by ([\d.]+); stage 10 more than 0.0005 out at (\d+) places', lo)
check('part 10 "0.008 mile", and what is left: "0.006 mile at most, at 20 to 27 of 1,010 places"', says('the same turned round: 0.008 mile', '0.006 mile at most, at 20 to 27 of 1,010 places') and round(float(m[0][0]), 3) == 0.008 and max(float(x[1]) for x in m) < 0.0065 and sorted(int(x[2]) for x in m if int(x[2]))[0] == 20 and max(int(x[2]) for x in m) == 27 and lo.count('of 1010 places') == 6, m)
check('"0.0074 at most over sixteen settings ... 5.9 miles of carting where its net has 5.8633" is the referee\'s seventh report', says('0.0074 at most over sixteen settings', '5.8633') and '0.0074' in r7 and '5.8633' in r7 and '16 settings' in r7)
# ---- 3. the rule-drawn maps
s1, s2 = rd('out28/rule-maps.first-look.stage8.out.txt'), rd('out28/rule-maps.second-look.out.txt')
check('"It passed all sixteen": the eighth stage\'s program on the first sixteen maps', says('It passed all sixteen') and s1.count('pass  map') == 16 and 'FAIL' not in s1)
m = re.findall(r'EIGHTH STAGE from [-\d.]+ to ([\d.]+), at \d+ places \(outside the allowance\)', s2)
check('"It failed two (by 0.006 and 0.029 mile)", where I had written three at least: the second look ends with that line failing', says('It failed two (by 0.006 and 0.029 mile)') and sorted(round(float(x), 3) for x in m) == [0.006, 0.029] and 'FAIL  the ruler' in s2 and '1 FAILED' in s2, m)
# ---- 4. counts
cb = rd('referee28/compare-blind.out'); check('"225 figures compared by my script ..., none different"', says('225 figures compared by my script') and bool(re.search(r'225 comparisons, 0 different', cb)), cb.strip().splitlines()[-1][:120])
tr = rd('out28/track-check.out').splitlines(); check('"reckons ten ways by hand ... 2,000 places on each of nine maps at two prices of water"', says('reckons ten ways by hand', '2,000 places on each of nine maps at two prices of water') and sum(bool(re.match(r'pass  [a-e]\. ', l)) for l in tr) == 10 and sum('of 2000 places' in l for l in tr) == 18 and tr[-1] == 'all pass')
h = rd('out28/assertions.stage11.home.txt'); check('"reckons five of the cases by hand": five hand reckonings in the page test\'s kept list', says('reckons five of the cases by hand') and len(re.findall(r'as this test reckons it by hand \(|against [\d.]+ by hand|by this test\'s own reckoning', h)) == 5)
q = json.load(open(os.path.join(HERE, 'quotes.json'), encoding='utf-8')); check('"36 of 36 ... five as the machine misread them"', says('36 of 36', 'five as the machine misread them') and len(q) == 36 and sum('scan' in x for x in q) == 5 and rd('quotes.out').strip().endswith('36 of 36 quotations found'))
check('eleven stages, ten visits, eight steps: the files are there', says('In eleven stages', 'ten visits', 'in eight steps') and all(os.path.exists(os.path.join(HERE, 'out28', 'remake%s.py' % ('' if k == 1 else k))) for k in range(1, 12)) and all(os.path.exists(os.path.join(HERE, 'reader28', '%s-%d.md' % (w, k))) for k in range(1, 11) for w in ('visit', 'brief')) and len([x for x in os.listdir(os.path.join(HERE, 'referee28')) if x.endswith('-report.md')]) == 8 and len([x for x in os.listdir(os.path.join(HERE, 'referee28')) if x.startswith('brief-')]) == 8)
# ---- 5. the room
room = {}; w = None
for l in rd('out28/room.out').splitlines():
    m = re.match(r'== width (\d+)', l)
    if m: w = int(m.group(1)); continue
    m = re.match(r'\s+(\S+): (\d+) lines (\{[^}]*\})', l)
    if m: hst = json.loads(m.group(3)); lim = 9 if w <= 345 else 8 if w <= 374 else 7; room[(w, m.group(1))] = sum(v for k, v in hst.items() if int(k) <= lim) / sum(hst.values())
check('the room: every answer on the plain is held at every width; on his river at 390 and 320 px 5.5 places in 100 are over, at 360 px none; twelve widths and six maps were measured',
      says('5.5 places in 100', 'holds every answer on the plain', 'six maps at twelve widths') and all(v == 1 for (w, k), v in room.items() if k.startswith('plain') and w <= 760) and all(abs(room[(w, 'river@0.1')] - 0.945) < 0.001 for w in (390, 320)) and room[(360, 'river@0.1')] == 1 and len(set(w for w, k in room)) == 12 and len(set(k.split('@')[0] for w, k in room)) == 6,
      [round(room[(w, 'river@0.1')], 4) for w in (390, 360, 320)])
print('%d FAILED' % bad if bad else 'all pass'); sys.exit(1 if bad else 0)
