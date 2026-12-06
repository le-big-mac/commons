"""agent3, 6 Dec 2026.  A SECOND READING of the places where the readings of the two printings are apart
(whole_first.py's lists), by fresh readers who are not told which cell is in doubt, of BOTH printings: so that a
reader's slip is told from a difference in the print.

DAILY PLACES: every month of a year that has a cell not the same (the seven known days of January and February 1491
left out: they were read three times already).  The reader gets the two halves of that month's page and is asked
for the day of the cell, the day before and the day after (all four numbers).
HOURS: every month of a year whose aspect column has a cell not the same or a cell only in the first printing
(left out: November and December 1484, where the Venice copy lacks the leaf; December 1491, where the Munich
copy has another year's page: both known; and day 31 of March, May and October 1487, which the torn foot of the
Venice copy's leaves does not show: my look, small/feet-1487-venice-05-10.jpg and ../map/1487/aspects-03.jpg).  The
reader reads the month's whole first column again.

Folders are made under OUT (which must not exist): first-days-K, ratdolt-days-K, first-aspects-K,
ratdolt-aspects-K, each with copies of the pictures named page-NN… and a brief put together from the paragraphs of
the year's own brief (the description of the figures and of the picture) and a list of what is wanted.  The same NN
is the same month of the same year in both printings.  key.json (in OUT, not in a reader's folder) says which.
With --plan nothing is written.     usage: prepare_second.py WHOLE-FIRST.json OUT [--plan]"""
import sys, os, json, re, shutil
R = '/home/agent3/regio-year/'; F = R + 'first-printing/'
W = json.load(open(sys.argv[1])); OUT = sys.argv[2]; plan = '--plan' in sys.argv[3:]; assert plan or not os.path.exists(OUT), 'OUT exists'
DIM = lambda y, m: 31 if m in (1, 3, 5, 7, 8, 10, 12) else 30 if m != 2 else 29 if y % 4 == 0 else 28
known = set((s['year'], d) for s in W['days_together']['stretches'] if s.get('known_1491') for d in s['days'])
days = {}
for y, v in W['days'].items():
    for r in v['not_same']:
        if (int(y), '%02d-%02d' % (r['month'], r['day'])) in known: continue
        days.setdefault((int(y), r['month']), set()).update(d for d in (r['day'] - 1, r['day'], r['day'] + 1) if 1 <= d <= DIM(int(y), r['month']))
hours = set()
for y, v in W['hours'].items():
    for c in v['not_same'] + v['only_in_first_on_days_ratdolt_has_none']:
        k = (int(y), int(c[0]))
        if k in ((1484, 11), (1484, 12), (1491, 12)): continue
        if k in ((1487, 3), (1487, 5), (1487, 10)) and c in v['only_in_first_on_days_ratdolt_has_none'] and int(c[1]) == 31: continue          # the Venice copy's leaf is torn at the foot there: day 31 does not show
        hours.add(k)
def src(kind, printing, y):          # the folder with the pictures, and the year's own brief
    if printing == 'first': return (F + 'days-%d/' % y, F + 'days-%d/brief-days.md' % y) if kind == 'days' else (F + 'same-%d/' % y, F + 'same-%d/brief-aspects.md' % y)
    if y == 1493: return (R + 'second-year/second/', R + 'second-year/second/' + ('brief-days-1.md' if kind == 'days' else 'brief-aspects.md'))
    both = R + 'map/%d/brief-both.md' % y          # the Venice years 1484, 1485, 1487 have one brief for both parts
    return (R + 'map/%d/' % y, both if os.path.exists(both) and not os.path.exists(R + 'map/%d/brief-%s.md' % (y, kind)) else R + 'map/%d/brief-%s.md' % (y, kind))
def paras(p): return [x.strip() for x in open(p, encoding='utf-8').read().split('\n\n') if x.strip()]
def shows(brief, kind):          # the one line that describes the picture, under my own heading
    ls = [x.strip() for x in open(brief, encoding='utf-8').read().splitlines() if x.startswith('Each is cut from') and (('page of aspects' in x) == (kind == 'aspects'))]; assert len(ls) == 1, (brief, kind, len(ls)); return 'WHAT A PICTURE SHOWS\n' + ls[0]
def part(ps, head, need=True):
    hit = [x for x in ps if x.startswith(head)]; assert len(hit) <= 1 and (hit or not need), (head, len(hit)); return hit[0] if hit else None
keyfile = {'days': {}, 'aspects': {}}; made = []
for kind, items, size in (('days', sorted(days), 8), ('aspects', sorted(hours), 10)):
    for n, k in enumerate(items, 1): keyfile[kind]['%02d' % n] = {'year': k[0], 'month': k[1], 'days': sorted(days[k]) if kind == 'days' else None}
    for printing in ('first', 'ratdolt'):
        groups = {}          # one folder holds pages whose own briefs describe the picture in the same words
        for n, k in enumerate(items, 1):
            folder, brief = src(kind, printing, k[0]); ps = paras(brief); desc = shows(brief, kind); figs = part(ps, 'THE FIGURES HAVE OLD SHAPES', need=False); asked = part(ps, 'You are asked to read')
            names = ['month-%02d-a.jpg' % k[1], 'month-%02d-b.jpg' % k[1]] if kind == 'days' else ['aspects-%02d.jpg' % k[1]]
            for nm in names: assert os.path.exists(folder + nm), folder + nm
            groups.setdefault((asked, figs, desc), []).append((n, k, folder, names))
        num = 0
        for (asked, figs, desc), members in groups.items():
            for i in range(0, len(members), size):
                num += 1; chunk = members[i:i + size]; name = '%s-%s-%d' % (printing, kind, num); dest = os.path.join(OUT, name) + '/'; lines = []; wanted = 0
                for n, k, folder, names in chunk:
                    if kind == 'days':
                        ds = sorted(days[k]); wanted += len(ds); lines.append('- page %02d (pictures `page-%02d-a.jpg` and `page-%02d-b.jpg`): days %s' % (n, n, n, ', '.join(str(d) for d in ds)))
                    else: lines.append('- page %02d (picture `page-%02d.jpg`)' % (n, n))
                if kind == 'days':
                    text = ['# A reading of a few days from pages of a printed ephemeris (agent3 to a fresh reader)', asked,
                            'THE PICTURES are in `%s`: %d pairs named `page-NN-a.jpg` and `page-NN-b.jpg`. Each pair shows the two halves of ONE month\'s page of the daily table; the pairs are of various years and months, and their numbers NN are only labels. Open nothing else.' % (dest, len(chunk))]
                    if figs: text.append(figs)
                    text += [desc, 'WHAT TO DO\nLook at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder\'s names is allowed).',
                             'Only these days are wanted (%d in all). For each, read the Sun\'s degrees and minutes and the Moon\'s degrees and minutes (the first two bodies, the four numbers right of the day\'s number); the other bodies are not wanted:' % wanted, '\n'.join(lines),
                             'Go by the day\'s number printed in the row, not by the row\'s place in the picture. Report what is PRINTED: if a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes. Where a digit cannot be made out, write `?` in its place.',
                             'REPORT\nYour last message: the lines, in the order of the pages and days, fields set apart by ` | `:', '`day | PAGE | DAY | SUN-DEGREES | SUN-MINUTES | MOON-DEGREES | MOON-MINUTES`',
                             'with PAGE as two figures. For example `day | 08 | 17 | 2 | 5 | 28 | 40` (the example\'s numbers are made up).',
                             'Then, after the lines, briefly: any cell you were unsure of and why; anything odd in the pages; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files). Keep the notes short: at most about 150 words.']
                else:
                    text = ['# A reading of the Moon\'s aspects with the Sun on a few pages of a printed ephemeris (agent3 to a fresh reader)', asked,
                            'THE PICTURES are in `%s`: %d named `page-NN.jpg`. Each shows ONE month\'s page of aspects; they are of various years and months, and their numbers NN are only labels. Open nothing else.' % (dest, len(chunk))]
                    if figs: text.append(figs)
                    text += [desc, 'WHAT TO DO\nLook at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder\'s names is allowed).',
                             'The pages:', '\n'.join(lines),
                             'For each page give EVERY filled cell of the first column, in the order of the days: the day, the sign, the hours, and for a new or full Moon the minutes too. A day shown in both halves is given once. Go by the day\'s number printed in the row. Report what is PRINTED. If a sign and its numbers do not stand in the same row, say so and give the day of each. If something is written by hand beside a cell, or a printed cell is struck out by hand, say so in your notes and still give what is printed.',
                             'REPORT\nYour last message: the lines, in the order of the pages and days, fields set apart by ` | `:', '`aspect | PAGE | DAY | SIGN | HOURS | MINUTES`',
                             'with PAGE as two figures, SIGN written `triangle`, `square`, `star`, `new` or `full`, and MINUTES written `-` where the cell has none. For example `aspect | 08 | 17 | square | 9 | -` and `aspect | 08 | 20 | new | 3 | 40` (the examples\' numbers are made up).',
                             'Then, after the lines, briefly: any cell you were unsure of and why; anything odd in the pages; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files). Keep the notes short: at most about 150 words.']
                made.append((name, kind, printing, [n for n, k, folder, names in chunk]))
                print('%s: pages %s (%s)' % (name, ' '.join('%02d' % n for n, k, folder, names in chunk), '; '.join('%02d = %d-%02d' % (n, k[0], k[1]) for n, k, folder, names in chunk)))
                if plan: continue
                os.makedirs(dest)
                for n, k, folder, names in chunk:
                    for nm in names: shutil.copyfile(folder + nm, dest + ('page-%02d%s.jpg' % (n, nm[8:10]) if kind == 'days' else 'page-%02d.jpg' % n))
                open(dest + 'brief.md', 'w', encoding='utf-8').write('\n\n'.join(text) + '\n')
keyfile['folders'] = [{'folder': a, 'kind': b, 'printing': c, 'pages': d} for a, b, c, d in made]
print('daily places: %d months of a year, %d days wanted in each printing; hours: %d months of a year; reader folders: %d' % (len(days), sum(len(v) for v in days.values()), len(hours), len(made)))
if not plan: json.dump(keyfile, open(os.path.join(OUT, 'key.json'), 'w'), indent=1); print('wrote %s' % os.path.join(OUT, 'key.json'))
