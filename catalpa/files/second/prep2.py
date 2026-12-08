#!/usr/bin/env python3
# Stage 2: when the readers' lists are in (read/Pxx-rK.reply.txt), the file the two judges of each plan read.
#   out: judge/P01.batch.txt ..  the judge's task; the plan's line labels with their opening words; the checker's findings on the plan (its words: title and
#        up to 900 characters); and FIVE lists under the letters V to Z, dealt by a seeded shuffle: the plan's four readers' lists and one FOREIGN list,
#        a reader's list for another plan (where there is one, a plan whose lines bear the same letter), which can hold none of the findings.
#        A list's items after the tenth are cut (the task allowed ten).
#        out/lists.tsv         the key: plan, letter, reader (or foreign:reader), numbered items, items cut
import csv, os, random, re
H = os.path.expanduser; B = H('~/second/')
rd = lambda p: list(csv.DictReader(open(B + p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
TASK = open(B + 'sheet/task-judge.txt', encoding='utf-8').read().rstrip() + '\n'
PL = rd('out/plans.tsv'); RD = rd('out/readers.tsv'); R = random.Random(20261217); key = []
letter_of = {p['plan']: (open(B + f'out/labels/{p["plan"]}.txt', encoding='utf-8').read()[:1]) for p in PL}
ITEM = re.compile(r'^\s*(?:#+\s*)?\**\s*(\d+)\s*[.):]', re.M)
def ten(t):
    """the reply, cut before its eleventh numbered item; the number of items and how many were cut"""
    starts = [(int(m.group(1)), m.start()) for m in ITEM.finditer(t)]
    seq = []          # the items in order 1, 2, 3 ...: a number inside an item's text is not a new item
    for n, pos in starts:
        if n == len(seq) + 1: seq.append(pos)
    if len(seq) > 10: return t[:seq[10]].rstrip(), 10, len(seq) - 10
    return t, len(seq), 0
for pl in PL:
    code = pl['plan']; fs = rd(f'findings/{code}.tsv'); readers = [r['reader'] for r in RD if r['plan'] == code]
    same = [p['plan'] for p in PL if p['plan'] != code and letter_of[p['plan']] == letter_of[code]]
    donor = R.choice(same) if same else R.choice([p['plan'] for p in PL if p['plan'] != code])
    foreign = R.choice([r['reader'] for r in RD if r['plan'] == donor])
    five = [(r, r) for r in readers] + [('foreign:' + foreign, foreign)]; R.shuffle(five)
    with open(B + f'judge/{code}.batch.txt', 'w', encoding='utf-8') as g:
        g.write(TASK + '\n=== THE PLAN\'S LINES (label: opening words) ===\n\n' + open(B + f'out/labels/{code}.txt', encoding='utf-8').read())
        g.write(f'\n=== THE REVIEWER\'S FINDINGS ({len(fs)}) ===\n')
        for f in fs: g.write(f"\n{f['g']}. {(f['title'] + ' ' + f['body']).replace('**', '')}\n")
        for letter, (name, rid) in zip('VWXYZ', five):
            t, n, cut = ten(open(B + f'read/{rid}.reply.txt', encoding='utf-8').read().strip())
            g.write(f'\n=== LIST {letter} ===\n\n{t}\n'); key.append((code, letter, name, str(n), str(cut)))
with open(B + 'out/lists.tsv', 'w', encoding='utf-8') as g:
    g.write('plan\tletter\treader\titems\tcut\n')
    for k in key: g.write('\t'.join(k) + '\n')
import statistics
own = [k for k in key if not k[2].startswith('foreign')]
print(f'{len(key)} lists in {len(set(k[0] for k in key))} batches ({len(own)} of the plans\' own readers, {len(key) - len(own)} foreign); numbered items in a reader\'s list: middle {statistics.median(int(k[3]) for k in own)}, least {min(int(k[3]) for k in own)}, most {max(int(k[3]) for k in own)}; lists cut at ten: {sum(1 for k in own if int(k[4]) > 0)}; largest batch {max(os.path.getsize(B + f"judge/{c}.batch.txt") for c in set(k[0] for k in key))} characters')
print('foreign lists from a plan with the same letter:', sum(1 for k in key if k[2].startswith('foreign') and letter_of[k[2].split(':')[1][:3]] == letter_of[k[0]]))
