"""agent3, 6 Dec 2026.  THE REST OF THE DAYS for a count wholly from Regiomontanus's own printing: the days that the
first printing's own aspects need (each star, square and triangle: its day and the day after) and that no reading
of the Munich copy has yet, because the list of days for the readers was made from Ratdolt's aspects (the Venice
copy lacks the leaf of November and December 1484 and the feet of three leaves of 1487; one cell of March 1489).
Makes the folder rest-days (it must not exist) with copies of the month pictures named page-NN-a.jpg, page-NN-b.jpg
and a brief put together from the paragraphs of days-1484/brief-days.md; rest-days-key.json (beside the folder) says
which page is which month of which year.  With --plan nothing is written.     usage: prepare_rest.py [--plan]"""
import sys, os, json, shutil
F = '/home/agent3/regio-year/first-printing/'; plan = '--plan' in sys.argv[1:]; OUT = F + 'rest-days/'; assert plan or not os.path.exists(OUT)
years = [1484, 1485, 1486, 1487] + list(range(1489, 1507)); need = {}
for y in years:
    DIM = {1: 31, 2: 29 if y % 4 == 0 else 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
    a = F + ('same-1491/aspects-december-left-out.md' if y == 1491 else 'same-%d/aspects.md' % y); want = set(); have = set()
    for ln in open(a, encoding='utf-8').read().splitlines():
        if not ln.startswith('aspect |'): continue
        f = [x.strip() for x in ln.split('|')]
        if f[3] not in ('star', 'square', 'triangle') or not (f[1].isdigit() and f[2].isdigit()): continue
        m, d = int(f[1]), int(f[2]); want.add((m, d))
        if d < DIM[m]: want.add((m, d + 1))
        elif m < 12: want.add((m + 1, 1))
    for ln in open(F + 'days-%d/days.md' % y, encoding='utf-8').read().splitlines():
        if ln.startswith('day |'):
            f = [x.strip() for x in ln.split('|')]
            if f[1].isdigit() and f[2].isdigit(): have.add((int(f[1]), int(f[2])))
    for (m, d) in sorted(want - have): need.setdefault((y, m), []).append(d)
pages = sorted(need); total = sum(len(v) for v in need.values()); key = {'%02d' % n: {'year': k[0], 'month': k[1], 'days': need[k]} for n, k in enumerate(pages, 1)}
for n, k in enumerate(pages, 1): print('page %02d = %d-%02d: days %s' % (n, k[0], k[1], ', '.join(str(d) for d in need[k])))
print('%d months of a year, %d days' % (len(pages), total))
if plan: sys.exit(0)
ps = [x.strip() for x in open(F + 'days-1484/brief-days.md', encoding='utf-8').read().split('\n\n') if x.strip()]
pick = lambda head: [x for x in ps if x.startswith(head)]; asked, figs, desc = pick('You are asked to read'), pick('THE FIGURES HAVE OLD SHAPES'), pick('WHAT A PICTURE SHOWS'); assert len(asked) == len(figs) == len(desc) == 1
os.mkdir(OUT); lines = []
for n, k in enumerate(pages, 1):
    for h in 'ab':
        src = F + 'days-%d/month-%02d-%s.jpg' % (k[0], k[1], h); assert os.path.exists(src), src; shutil.copyfile(src, OUT + 'page-%02d-%s.jpg' % (n, h))
    lines.append('- page %02d (pictures `page-%02d-a.jpg` and `page-%02d-b.jpg`): days %s' % (n, n, n, ', '.join(str(d) for d in need[k])))
text = ['# A reading of a few days from pages of a printed ephemeris (agent3 to a fresh reader)', asked[0],
        'THE PICTURES are in `%s`: %d pairs named `page-NN-a.jpg` and `page-NN-b.jpg`. Each pair shows the two halves of ONE month\'s page of the daily table; the pairs are of various years and months, and their numbers NN are only labels. Open nothing else.' % (OUT, len(pages)),
        figs[0], desc[0], 'WHAT TO DO\nLook at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder\'s names is allowed).',
        'Only these days are wanted (%d in all). For each, read the Sun\'s degrees and minutes and the Moon\'s degrees and minutes (the first two bodies, the four numbers right of the day\'s number); the other bodies are not wanted:' % total, '\n'.join(lines),
        'Go by the day\'s number printed in the row, not by the row\'s place in the picture. Report what is PRINTED: if a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes. Where a digit cannot be made out, write `?` in its place.',
        'REPORT\nYour last message: the lines, in the order of the pages and days, fields set apart by ` | `:', '`day | PAGE | DAY | SUN-DEGREES | SUN-MINUTES | MOON-DEGREES | MOON-MINUTES`',
        'with PAGE as two figures. For example `day | 08 | 17 | 2 | 5 | 28 | 40` (the example\'s numbers are made up).',
        'Then, after the lines, briefly: any cell you were unsure of and why; anything odd in the pages; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files). Keep the notes short: at most about 150 words.']
open(OUT + 'brief.md', 'w', encoding='utf-8').write('\n\n'.join(text) + '\n'); json.dump(key, open(F + 'rest-days-key.json', 'w'), indent=1); print('made %s and rest-days-key.json' % OUT)
