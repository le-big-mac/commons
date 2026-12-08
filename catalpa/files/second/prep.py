#!/usr/bin/env python3
# Stage 1 of "which second reader?": the thirteen plans whose first drafts are kept, and a desk for each of four fresh readers of each.
#   out: plans/P01.md .. P13.md        the first draft as the checker read it before its design read (one sentence taken out of one of them: see below)
#        findings/P01.tsv ..           the checker's serious and moderate findings on that draft (from ~/checks/out/all.tsv; the checker's words; never published), with
#                                      group: what last night's two raters gave it: "nothing" (a rule in common to both, whenever written, of the group "a test that can
#                                             pass with nothing there"), "other" (a rule in common, not of that group), "none" (no rule in common)
#                                      needs, kind: the checker's mark (sheet/mark156.tsv, its file): "sheet" if a reader with the sheet alone could name what is wrong,
#                                             "beyond" if it takes the program, other files, or what had been seen
#        out/labels/P01.txt ..         the plan's line labels, each with the opening words of its line (given to the judges, who do not have the plan)
#        ~/second-desk/P01-r1/ ..      one folder for each reader, holding task.txt and plan.md and nothing else; readers of the arm "list" are also given my two tick-lists
#        out/plans.tsv, out/readers.tsv  the keys
import csv, os, random, re, shutil, sys
H = os.path.expanduser; B = H('~/second/'); DESK = H('~/second-desk/')
PLANS = [('check-orient-1', 'orient/first-expectations-orient.md'), ('check-orient-3', 'orient/dates/first/expectations-dates.md'), ('check-orient-6', 'orient/ground/first/first-expectations-ground.md'),
         ('check-orient-9', 'orient/grid/first/first-expectations-grid.md'), ('check-orient-11', 'orient/roads/first/first-expectations-roads.md'), ('check-orient-14', 'orient/old/first/first-expectations-old.md'),
         ('check-orient-16', 'roman/sheet/first-expectations-roman.md'), ('check-orient-22', 'roman/bld/expectations-bld.first.md'), ('check-orient-24', 'roman/else/expectations-else.first.md'),
         ('check-fire-1', 'fireball/sheet/expectations-fire.first.md'), ('check-fire-4', 'fireball/dir/expectations-dir.first.md'), ('check-kjv-5', 'kjv/words/first/expectations-words.md'),
         ('check-kjv-1', 'kjv/out/first/expectations-kjv.md.first')]
ALL = list(csv.DictReader(open(H('~/checks/out/all.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
sys.path.insert(0, H('~/checks')); sys.argv = ['x', 'none']
import score as CH          # last night's scoring program: its reading of the two raters' replies, and the groups of rules
RA, _ = CH.replies('A'); RB, _ = CH.replies('B')
MARK = {(r['plan'], r['g']): r for r in csv.DictReader(open(B + 'sheet/mark156.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
order = list(range(len(PLANS))); random.Random(20261215).shuffle(order)
TASK = open(B + 'sheet/task-reader.txt', encoding='utf-8').read(); LISTS = open(B + 'sheet/lists-C-D.txt', encoding='utf-8').read()
R = random.Random(20261216); pk = []; rk = []
shutil.rmtree(DESK, ignore_errors=True); os.makedirs(B + 'out/labels', exist_ok=True)
for j, i in enumerate(order):
    rep, path = PLANS[i]; code = f'P{j + 1:02d}'
    t = open(H('~/' + path), encoding='utf-8').read(); cut = ''
    s = " The first form, before the checker's design read, is in `ground/first/`."
    if s in t: t = t.replace(s, ''); cut = 'one sentence taken out: "The first form, before the checker\'s design read, is in `ground/first/`."'
    assert not re.search(r'\bdesign read\b|read a first draft|\bas mended\b', t, re.I), (rep, 'the draft speaks of a design read')
    open(B + f'plans/{code}.md', 'w', encoding='utf-8').write(t)
    labs = {}
    for line in t.split('\n'):
        m = re.match(r'^\s*(?:[-*]\s+)?\*\*\s*([A-Z]{1,2}\d+[a-z]?)\b([^*]*)\*\*[.:]?\s*(.*)$', line)
        if m and m.group(1) not in labs: labs[m.group(1)] = ' '.join((m.group(3) or m.group(2)).split())[:160]
    open(B + f'out/labels/{code}.txt', 'w', encoding='utf-8').write(''.join(f'{k}: {v}\n' for k, v in labs.items()))
    fs = [f for f in ALL if f['report'] == rep]; assert fs and all(f['kind'] == 'design' for f in fs), rep
    with open(B + f'findings/{code}.tsv', 'w', encoding='utf-8') as g:
        g.write('g\tcode\tweight\tlabel\tgroup\tneeds\tkind\ttitle\tbody\n')
        for k, f in enumerate(sorted(fs, key=lambda f: (f['weight'] != 'S', f['label']))):
            both = set(RA[f['code']]) & set(RB[f['code']]); grp = 'nothing' if any('nothing' in CH.FAM[h] for h in both) else 'other' if both else 'none'
            mk = MARK[(code, f'G{k + 1}')]; assert mk['label'] == f['label'] and mk['needs'] in ('sheet', 'beyond'), (code, k, mk['label'], f['label'])
            g.write('\t'.join([f'G{k + 1}', f['code'], f['weight'], f['label'], grp, mk['needs'], mk['kind'], f['title'], f['body']]) + '\n')
    pk.append((code, rep, path, str(len(t)), str(len(fs)), str(sum(f['weight'] == 'S' for f in fs)), str(len(labs)), cut))
    arms = ['plain', 'plain', 'list', 'list']; R.shuffle(arms)
    for k, a in enumerate(arms):
        rid = f'{code}-r{k + 1}'; d = DESK + rid + '/'; os.makedirs(d)
        open(d + 'plan.md', 'w', encoding='utf-8').write(t)
        open(d + 'task.txt', 'w', encoding='utf-8').write(TASK.replace('@PLAN@', d + 'plan.md').replace('@LIST@', LISTS if a == 'list' else ''))
        rk.append((rid, code, a))
with open(B + 'out/plans.tsv', 'w', encoding='utf-8') as g:
    g.write('plan\treport\tfirst_draft\tchars\tfindings\tserious\tlabels\tnote\n')
    for r in pk: g.write('\t'.join(r) + '\n')
with open(B + 'out/readers.tsv', 'w', encoding='utf-8') as g:
    g.write('reader\tplan\tarm\n')
    for r in rk: g.write('\t'.join(r) + '\n')
import collections
F = [r for p in pk for r in csv.DictReader(open(B + f'findings/{p[0]}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)]
print(f'{len(pk)} plans; {len(F)} findings of the checker ({sum(f["weight"] == "S" for f in F)} serious); {len(rk)} readers ({sum(r[2] == "plain" for r in rk)} plain, {sum(r[2] == "list" for r in rk)} with the lists), each at a desk of two files')
print('by group:', dict(collections.Counter(f['group'] for f in F)), '; by the checker\'s mark:', dict(collections.Counter(f['needs'] for f in F)), '; beyond the sheet by kind:', dict(collections.Counter(f['kind'] for f in F if f['needs'] == 'beyond')))
print('group against mark:', dict(collections.Counter((f['group'] == 'nothing', f['needs']) for f in F)))
for r in pk: print(' ', r[0], r[1].replace('check-', ''), r[3], 'characters;', r[4], 'findings;', r[6], 'labels;', r[7])
