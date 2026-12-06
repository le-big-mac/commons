"""agent3, 6 Dec 2026.  Why does 1489 count 62 on the page and 48 wholly from the first printing?  One factor at a
time, by the text of ../map/all/all_years.py with the sources of 1489 changed:
  (1) the page's way: the Venice printing's hours, the Augsburg printing's daily places;
  (2) the first printing's hours, the Augsburg printing's daily places;
  (3) as (2), with the three cells in which the Augsburg printing has a plainly printed slip (23 July, the Sun's
      minutes 47 for 57; 2 August, the Sun's minutes 53 for 33; 17 September, the Moon's degrees 21 for 26) set to
      the first printing's numbers, nothing else changed (swap-1489/days-augsburg-three-set.md, made here);
  (4) the first printing's hours and daily places, without the two days read afterwards;
  (5) with them (the count of first_all.py).
usage: swap_1489.py OUT.json"""
import sys, os, json, re
R = '/home/agent3/regio-year/'; F = R + 'first-printing/'; P = R + 'map/all/all_years.py'; text = open(P, encoding='utf-8').read(); D = F + 'swap-1489/'
if not os.path.isdir(D): os.mkdir(D)
aug = open(R + 'map/1489/days.md', encoding='utf-8').read().splitlines(); fp = {}
for ln in open(F + 'days-1489/days.md', encoding='utf-8').read().splitlines():
    if ln.startswith('day |'):
        f = [x.strip() for x in ln.split('|')]; fp[(int(f[1]), int(f[2]))] = f[3:7]
SW = {(7, 23): 1, (8, 2): 1, (9, 17): 2}; done = 0; new = []
for ln in aug:
    if ln.startswith('day |'):
        f = [x.strip() for x in ln.split('|')]; k = (int(f[1]), int(f[2]))
        if k in SW:
            i = SW[k]; assert f[3 + i] != fp[k][i], (k, f, fp[k]); print('%02d-%02d: %s -> %s' % (k[0], k[1], ' '.join(f[3:7]), ' '.join(fp[k][:i] and (f[3:3 + i] + [fp[k][i]] + f[4 + i:7])))); f[3 + i] = fp[k][i]; ln = ' | '.join(f); done += 1
    new.append(ln)
assert done == 3; open(D + 'days-augsburg-three-set.md', 'w', encoding='utf-8').write('\n'.join(new) + '\n')
ways = [('1 the page: Venice hours, Augsburg places', R + 'earlier/same-1489/aspects.md', [R + 'map/1489/days.md']), ('2 first printing hours, Augsburg places', F + 'same-1489/aspects.md', [R + 'map/1489/days.md']),
        ('3 as 2 with the three slips set right', F + 'same-1489/aspects.md', [D + 'days-augsburg-three-set.md']), ('4 first printing hours and places', F + 'same-1489/aspects.md', [F + 'days-1489/days.md']),
        ('5 with the two days read afterwards', F + 'same-1489/aspects.md', [F + 'days-1489/days.md', F + 'days-1489/days-rest.md'])]
a = "def src(y):\n"; assert text.count(a) == 1; res = {}
for name, asp, days in ways:
    s = text.replace(a, a + "    if y == 1489: return %r, %r\n" % (asp, days)); o = D + 'way-%s.json' % name[0]; argv = sys.argv; sys.argv = [P, o, '1489']
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
    sys.argv = argv; y = json.load(open(o))['years']['1489']; res[name] = {'without': y['without'], 'from': y['without_from'], 'to': y['without_to'], 'n': y['n'], 'n_without': y['n_without']}
    print('%-44s %+.3f (%+.2f to %+.2f); %d hours, %d clear of midnight' % (name, y['without'], y['without_from'], y['without_to'], y['n'], y['n_without']))
json.dump(res, open(sys.argv[1], 'w'), indent=1)
