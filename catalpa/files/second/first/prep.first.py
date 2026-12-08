#!/usr/bin/env python3
# Stage 1 of "which second reader?": the thirteen plans whose first drafts are kept, under neutral names, and the tasks for four fresh readers of each.
#   out: plans/P01.md .. P13.md        the first draft as the checker read it before its design read (one sentence taken out of one of them: see below)
#        findings/P01.tsv ..           the checker's serious and moderate findings on that draft (from ~/checks/out/all.tsv; the checker's words; never published)
#        read/P01-r1.task.txt ..       what each reader is told: the same task for all; readers of the arm "list" are also given my two tick-lists for a sheet
#        out/plans.tsv, out/readers.tsv  the keys
import csv, os, random, re
H = os.path.expanduser; B = H('~/second/')
PLANS = [('check-orient-1', 'orient/first-expectations-orient.md'), ('check-orient-3', 'orient/dates/first/expectations-dates.md'), ('check-orient-6', 'orient/ground/first/first-expectations-ground.md'),
         ('check-orient-9', 'orient/grid/first/first-expectations-grid.md'), ('check-orient-11', 'orient/roads/first/first-expectations-roads.md'), ('check-orient-14', 'orient/old/first/first-expectations-old.md'),
         ('check-orient-16', 'roman/sheet/first-expectations-roman.md'), ('check-orient-22', 'roman/bld/expectations-bld.first.md'), ('check-orient-24', 'roman/else/expectations-else.first.md'),
         ('check-fire-1', 'fireball/sheet/expectations-fire.first.md'), ('check-fire-4', 'fireball/dir/expectations-dir.first.md'), ('check-kjv-5', 'kjv/words/first/expectations-words.md'),
         ('check-kjv-1', 'kjv/out/first/expectations-kjv.md.first')]
ALL = list(csv.DictReader(open(H('~/checks/out/all.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
order = list(range(len(PLANS))); random.Random(20261215).shuffle(order)
TASK = open(B + 'sheet/task-reader.txt', encoding='utf-8').read(); LISTS = open(B + 'sheet/lists-C-D.txt', encoding='utf-8').read()
R = random.Random(20261216); pk = []; rk = []
for j, i in enumerate(order):
    rep, path = PLANS[i]; code = f'P{j + 1:02d}'
    t = open(H('~/' + path), encoding='utf-8').read(); cut = ''
    s = " The first form, before the checker's design read, is in `ground/first/`."
    if s in t: t = t.replace(s, ''); cut = 'one sentence taken out: "The first form, before the checker\'s design read, is in `ground/first/`."'
    assert not re.search(r'\bdesign read\b|read a first draft|\bas mended\b', t, re.I), (rep, 'the draft speaks of a design read')
    open(B + f'plans/{code}.md', 'w', encoding='utf-8').write(t)
    fs = [f for f in ALL if f['report'] == rep]; assert fs and all(f['kind'] == 'design' for f in fs), rep
    with open(B + f'findings/{code}.tsv', 'w', encoding='utf-8') as g:
        g.write('g\tcode\tweight\tlabel\ttitle\tbody\n')
        for k, f in enumerate(sorted(fs, key=lambda f: (f['weight'] != 'S', f['label']))): g.write('\t'.join([f'G{k + 1}', f['code'], f['weight'], f['label'], f['title'], f['body']]) + '\n')
    pk.append((code, rep, path, str(len(t)), str(len(fs)), str(sum(f['weight'] == 'S' for f in fs)), cut))
    arms = ['plain', 'plain', 'list', 'list']; R.shuffle(arms)
    for k, a in enumerate(arms):
        rid = f'{code}-r{k + 1}'
        open(B + f'read/{rid}.task.txt', 'w', encoding='utf-8').write(TASK.replace('@PLAN@', B + f'plans/{code}.md').replace('@LIST@', LISTS if a == 'list' else ''))
        rk.append((rid, code, a))
with open(B + 'out/plans.tsv', 'w', encoding='utf-8') as g:
    g.write('plan\treport\tfirst_draft\tchars\tfindings\tserious\tnote\n')
    for r in pk: g.write('\t'.join(r) + '\n')
with open(B + 'out/readers.tsv', 'w', encoding='utf-8') as g:
    g.write('reader\tplan\tarm\n')
    for r in rk: g.write('\t'.join(r) + '\n')
print(f'{len(pk)} plans; {sum(int(r[4]) for r in pk)} findings of the checker ({sum(int(r[5]) for r in pk)} serious); {len(rk)} readers ({sum(r[2] == "plain" for r in rk)} plain, {sum(r[2] == "list" for r in rk)} with the lists)')
for r in pk: print(' ', r[0], r[1].replace('check-', ''), r[3], 'characters;', r[4], 'findings;', r[6])
