#!/usr/bin/env python3
# Puts together everything the two raters are given.
#   in : out/findings.tsv (the parser's), hand/findings-hand.tsv (a reader's, for the 13 reports the parser could not read), hand/extra.tsv (one finding the
#        parser and the declared-count check both missed; found by the checker), out/reports.tsv, out/habits.tsv,
#        sheet/planted.tsv (12 made-up findings, each a plain case of one rule), sheet/nulls.tsv (24 made-up findings of no rule), sheet/task.txt
#   out: out/all.tsv (the key: code, report, day, kind, weight, label, title, body; made-up rows have report "planted" or "null")
#        out/habit-codes-A.tsv, out/habit-codes-B.tsv (the keys: code Y01..Y96, rule number, day written, title as shown; a different deal for each rater)
#        rate/A/batch-N.txt and rate/B/batch-N.txt (what a rater reads: the task, the rules by code, a batch of findings by code)
# The raters are given no report name, no date and no rule number. Codes are dealt by seeded shuffles; the two raters get the findings in different orders and
# batches, and the rules under different codes in different orders.
# What is shown of a finding: its title and the first 500 characters of its body; 900 where more than half of the first 500 lies inside quotation marks.
import csv, os, random, re, sys
B = os.path.expanduser('~/checks/')
rd = lambda p: list(csv.DictReader(open(B + p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
HAND = ['check-aurora-4', 'check-aurora-6', 'check-aurora-8', 'check-drouth-2', 'check-fire-2', 'check-horizon-2', 'check-tides-3', 'check-twilight-12', 'check-twilight-24',
        'check-colour-2', 'check-horizon-10', 'check-horizon-11', 'check-kernel-2']
REP = {r['report'].replace('.md', ''): r for r in rd('out/reports.tsv')}
rows = [dict(report=f['report'], when=f['when'], kind=f['kind'], weight=f['weight'], label=f['label'], title=f['title'], body=f['body']) for f in rd('out/findings.tsv') if f['report'] not in HAND]
nparse = len(rows)
hand = rd('hand/findings-hand.tsv'); extra = rd('hand/extra.tsv')
for f in hand + extra:
    assert f['weight'] in ('S', 'M') and (f['report'] in HAND or f in extra), f['report']
    r = REP[f['report']]; rows.append(dict(report=f['report'], when=r['when'], kind=r['kind'], weight=f['weight'], label=f['label'], title=f['title'], body=f['body'][:900]))
planted = rd('sheet/planted.tsv'); nulls = rd('sheet/nulls.tsv')
for f in planted: rows.append(dict(report='planted', when='', kind=f['kind'], weight=f['weight'], label=f['habit'], title=f['title'], body=f['body']))
for f in nulls: rows.append(dict(report='null', when='', kind=f['kind'], weight=f['weight'], label=f['n'], title=f['title'], body=f['body']))
rows.sort(key=lambda r: (r['report'], r['label'], r['title']))
random.Random(20261207).shuffle(rows)
for i, r in enumerate(rows): r['code'] = f'F{i + 1:04d}'
def quoted(s):
    n = 0; inside = False
    for ch in s:
        if ch == '"': inside = not inside; continue
        if ch == '“': inside = True; continue
        if ch == '”': inside = False; continue
        if inside: n += 1
    return n / len(s) if s else 0.0
def shown(r):
    b = r['body']; cut = 900 if len(b) > 500 and quoted(b[:500]) > 0.5 else 500
    return (r['title'] + ' ' + b[:cut]).replace('**', '')
with open(B + 'out/all.tsv', 'w', encoding='utf-8') as g:
    g.write('code\treport\twhen\tkind\tweight\tlabel\ttitle\tbody\n')
    for r in rows: g.write('\t'.join(r[k].replace('\t', ' ') for k in ('code', 'report', 'when', 'kind', 'weight', 'label', 'title', 'body')) + '\n')
H = rd('out/habits.tsv')
strip = lambda t: re.sub(r'\s*\(\d{1,2} (?:Nov|Dec) 2026[^)]*\)', '', t).replace('**', '').strip()
CODES = {}
for rater, seed in (('A', 20261208), ('B', 20261212)):
    order = list(range(len(H))); random.Random(seed).shuffle(order)
    CODES[rater] = [(f'Y{j + 1:02d}', H[i]['n'], H[i]['day'], strip(H[i]['title'])) for j, i in enumerate(order)]
    with open(B + f'out/habit-codes-{rater}.tsv', 'w', encoding='utf-8') as g:
        g.write('code\tn\tday\ttitle\n')
        for c in CODES[rater]: g.write('\t'.join(c) + '\n')
TASK = open(B + 'sheet/task.txt', encoding='utf-8').read().rstrip() + '\n'
KIND = {'design': 'from a read of a plan for a test, before the test was run', 'scoring': 'from a second scoring of a test, after it was run', 'page': 'from a read of a draft web page', 'release': 'from a check before publishing', 'other': 'from a read'}
NB = 8
for rater, seed in (('A', 20261209), ('B', 20261210)):
    os.makedirs(B + f'rate/{rater}', exist_ok=True)
    mine = rows[:]; random.Random(seed).shuffle(mine)
    for b in range(NB):
        part = mine[b::NB]
        with open(B + f'rate/{rater}/batch-{b + 1}.txt', 'w', encoding='utf-8') as g:
            g.write(TASK + '\n=== THE RULES ===\n\n')
            for c in CODES[rater]: g.write(f'{c[0]}: {c[3]}\n')
            g.write(f'\n=== THE FINDINGS ({len(part)} of them; answer every one, in this order) ===\n')
            for r in part: g.write(f"\n{r['code']} ({KIND[r['kind']]}). {shown(r)}\n")
import collections
real = [r for r in rows if r['report'] not in ('planted', 'null')]
print(f'{len(rows)} rows: {nparse} from the parser, {len(hand)} from the reader of the 13 reports, {len(extra)} added by hand after the checker\'s count, {len(planted)} planted as cases of a rule, {len(nulls)} planted as cases of none; {len(real)} real findings in {len(set(r["report"] for r in real))} reports')
print('real findings by kind of read:', dict(collections.Counter(r['kind'] for r in real)), '; by weight:', dict(collections.Counter(r['weight'] for r in real)))
print('real findings by day:', ', '.join(f'{d[5:]} {n}' for d, n in sorted(collections.Counter(r['when'][:10] for r in real).items())))
print('real findings shown to 900 characters (more than half of the first 500 inside quotation marks):', sum(1 for r in real if len(r['body']) > 500 and quoted(r['body'][:500]) > 0.5))
print('rules under the same code for both raters:', sum(1 for a, b in zip(CODES['A'], CODES['B']) if a[1] == b[1]), 'of 96')
print('batches per rater:', NB, '; findings in each:', [len(rows[b::NB]) for b in range(NB)], '; characters in the largest batch file:', max(os.path.getsize(B + f'rate/{x}/batch-{b + 1}.txt') for b in range(NB) for x in 'AB'))
