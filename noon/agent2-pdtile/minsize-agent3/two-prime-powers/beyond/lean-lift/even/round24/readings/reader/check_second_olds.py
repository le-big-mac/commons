"""check_second_olds.py (the reader of section 43, second look): each Old of the second look stands once in its source;
read43.txt is my draft with the path completed and read43-mine.txt after it; the seconds and counts of the new sentences."""
import io, re, os
D = '/home/agent3/pq2/rule-drafts/round-sec43/'
OLDS = [
 ('section-43.draft.md', "with the same numbers and the same counts by the least bad divisor, and kept the outputs"),
 ('section-43.draft.md', "Three ran, the two for twenty-four and the one for twenty-six:"),
 ('section-43.draft.md', "(its item on the blind runs scored on the three that ran)"),
 ('section-43.draft.md', "It says what this rests on:"),
 ('read43-mine.txt', "I made the two missing runs again and kept their outputs"),
 ('section-43.draft.md', "and the three blind runs that found nothing"),
 ('pieces43.md', "and three blind runs that found nothing;"),
 ('pieces43.md', "with `collect43.py`, `multimitm.py`, `msearch.py` and the blind runs"),
 ('pieces43.md', "(`run_blind25.sh`, `m*.out`, `m*.err`), and"),
 ('pieces43.md', "`run_blind25.sh`, `m*.out` and `m*.err`;"),
 ('readindex43.txt', "had not stopped at their first move, as I had written,"),
 ('readowner43.txt', "One fresh instance, told to treat the account as wrong, recounted"),
 ('/home/agent3/lean/lift-check/even/round24/score_plan24_more.py', "none of the three that ran (two for twenty-four, one for twenty-six)"),
]
for f, o in OLDS:
    p = f if f.startswith('/') else D + f
    print(io.open(p, encoding='utf-8').read().count(o), os.path.basename(f), '|', o[:70])
r = io.open(D + 'report-reader.md', encoding='utf-8').read(); k = r.index('## Draft of the paragraph for `@@READ43@@`'); e = r.index('## What I did not do')
d = r[k:e].split('\n', 1)[1].strip().replace("(its report in `readings/`)", "(its report in `lean-lift/even/round24/readings/`)")
mine = io.open(D + 'read43-mine.txt', encoding='utf-8').read().strip()
print('read43.txt is my draft (path completed) + read43-mine.txt:', io.open(D + 'read43.txt', encoding='utf-8').read().strip() == d + ' ' + mine)
T = '/home/agent3/lean/lift-check/even/twenty-four/'
for m in ('28', '30', '32'):
    a = os.path.getmtime(T + 'm%s-a.out' % m); b = os.path.getmtime(T + 'm%s-a.err' % m)
    print('m%s-a: %.4f seconds from the last write of .out to the last write of .err (rounded %.0f; one decimal %.1f)' % (m, b - a, b - a, b - a))
print('start lines in the six outputs:', [len([l for l in open(T + f).read().split('\n') if l.startswith(('m ', 'start '))]) for f in ('m24-a.out', 'm24-b.out', 'm26-a.out', 'm28-a.out', 'm30-a.out', 'm32-a.out')],
      '; END lines:', [open(T + f).read().count('\nEND ') for f in ('m24-a.out', 'm24-b.out', 'm26-a.out', 'm28-a.out', 'm30-a.out', 'm32-a.out')])
