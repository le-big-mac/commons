#!/usr/bin/env python3
# "More readers", stage 1: four NEW fresh readers for each of the thirteen plans of "which second reader?", each at a desk exactly like the
# first round's: a folder holding plan.md (the same neutral copy) and task.txt (the same task, in the form without my check-lists).
# In my tables the new readers are r5 to r8 of their plan. Their desks are named as the first round's were (Pxx-r1 to Pxx-r4), under another
# parent folder, so that nothing a reader can see tells it that others read before it (a fresh reader of this sheet's first draft asked for that).
#   out: ~/desks/P01-r1/ .. P13-r4/      out/readers-more.tsv (reader, plan, desk)
import os, csv
H = os.path.expanduser; B = H('~/second/'); M = B + 'more/'; DESK = H('~/desks/'); OLD = H('~/second-desk/')
TASK = open(B + 'sheet/task-reader.txt', encoding='utf-8').read()
plans = [r['plan'] for r in csv.DictReader(open(B + 'out/plans.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)]; assert len(plans) == 13
assert not os.path.exists(DESK), 'the desks are made once'
rows = []
for code in plans:
    t = open(B + f'plans/{code}.md', encoding='utf-8').read()
    assert open(OLD + f'{code}-r1/plan.md', encoding='utf-8').read() == t, code          # the very text the first four were given
    for k in (1, 2, 3, 4):
        desk = f'{code}-r{k}'; d = DESK + desk + '/'; os.makedirs(d)
        open(d + 'plan.md', 'w', encoding='utf-8').write(t)
        open(d + 'task.txt', 'w', encoding='utf-8').write(TASK.replace('@PLAN@', d + 'plan.md').replace('@LIST@', ''))
        rows.append((f'{code}-r{k + 4}', code, desk))
# each new task is, but for the parent folder's name, byte for byte the task that a first-round reader without the check-lists had at a desk of the same name
ref = [r for r in csv.DictReader(open(B + 'out/readers.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r['arm'] == 'plain']; assert len(ref) == 26
for r in ref:
    a = open(OLD + r['reader'] + '/task.txt', encoding='utf-8').read(); b = open(DESK + r['reader'] + '/task.txt', encoding='utf-8').read()
    assert a.replace('/second-desk/', '/desks/') == b, r['reader']
with open(M + 'out/readers-more.tsv', 'w', encoding='utf-8') as g:
    g.write('reader\tplan\tdesk\n')
    for r in rows: g.write('\t'.join(r) + '\n')
print(f'{len(rows)} new readers at desks of two files, four to each of {len(plans)} plans; each task is, but for the parent folder\'s name, the task a first-round reader without the check-lists had ({len(ref)} such tasks compared byte for byte)')
