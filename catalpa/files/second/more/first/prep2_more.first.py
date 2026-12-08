#!/usr/bin/env python3
# "More readers", stage 2: when the new readers' lists are in (more/read/Pxx-rK.reply.txt, K = 5 to 8), the file the two judges of each plan read.
# The same form as the first round's (prep2.py): the judge's task; the plan's line labels; the checker's findings; FIVE lists under the letters V to Z,
# dealt by a seeded shuffle: the plan's four NEW readers' lists and one FOREIGN list, a new reader's list for another plan (where there is one, a plan
# whose lines bear the same letter), which can hold none of the findings. A list's items after the tenth are cut.
#   out: more/judge/P01.batch.txt ..     more/out/lists-more.tsv (plan, letter, reader or foreign:reader, items, cut)
import csv, os, random, re
H = os.path.expanduser; B = H('~/second/'); M = B + 'more/'
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
TASK = open(B + 'sheet/task-judge.txt', encoding='utf-8').read().rstrip() + '\n'
PL = rd(B + 'out/plans.tsv'); RD = rd(M + 'out/readers-more.tsv'); R = random.Random(20261223); key = []
letter_of = {p['plan']: (open(B + f'out/labels/{p["plan"]}.txt', encoding='utf-8').read()[:1]) for p in PL}
ITEM = re.compile(r'^\s*(?:#+\s*)?\**\s*(\d+)\s*[.):]', re.M)
def ten(t):
    starts = [(int(m.group(1)), m.start()) for m in ITEM.finditer(t)]; seq = []
    for n, pos in starts:
        if n == len(seq) + 1: seq.append(pos)
    if len(seq) > 10: return t[:seq[10]].rstrip(), 10, len(seq) - 10
    return t, len(seq), 0
for pl in PL:
    code = pl['plan']; fs = rd(B + f'findings/{code}.tsv'); readers = [r['reader'] for r in RD if r['plan'] == code]; assert len(readers) == 4
    same = [p['plan'] for p in PL if p['plan'] != code and letter_of[p['plan']] == letter_of[code]]
    donor = R.choice(same) if same else R.choice([p['plan'] for p in PL if p['plan'] != code])
    foreign = R.choice([r['reader'] for r in RD if r['plan'] == donor])
    five = [(r, r) for r in readers] + [('foreign:' + foreign, foreign)]; R.shuffle(five)
    with open(M + f'judge/{code}.batch.txt', 'w', encoding='utf-8') as g:
        g.write(TASK + '\n=== THE PLAN\'S LINES (label: opening words) ===\n\n' + open(B + f'out/labels/{code}.txt', encoding='utf-8').read())
        g.write(f'\n=== THE REVIEWER\'S FINDINGS ({len(fs)}) ===\n')
        for f in fs: g.write(f"\n{f['g']}. {(f['title'] + ' ' + f['body']).replace('**', '')}\n")
        for letter, (name, rid) in zip('VWXYZ', five):
            t, n, cut = ten(open(M + f'read/{rid}.reply.txt', encoding='utf-8').read().strip())
            g.write(f'\n=== LIST {letter} ===\n\n{t}\n'); key.append((code, letter, name, str(n), str(cut)))
    # the pile's head (task, labels, findings) is, byte for byte, the head of the first round's pile for this plan
    a = open(B + f'judge/{code}.batch.txt', encoding='utf-8').read(); b = open(M + f'judge/{code}.batch.txt', encoding='utf-8').read()
    assert a[:a.index('\n=== LIST V ===')] == b[:b.index('\n=== LIST V ===')], code
with open(M + 'out/lists-more.tsv', 'w', encoding='utf-8') as g:
    g.write('plan\tletter\treader\titems\tcut\n')
    for k in key: g.write('\t'.join(k) + '\n')
import statistics
own = [k for k in key if not k[2].startswith('foreign')]
print(f'{len(key)} lists in {len(set(k[0] for k in key))} piles ({len(own)} of the plans\' own new readers, {len(key) - len(own)} foreign); numbered items in a reader\'s list: middle {statistics.median(int(k[3]) for k in own)}, least {min(int(k[3]) for k in own)}, most {max(int(k[3]) for k in own)}; lists cut at ten: {sum(1 for k in own if int(k[4]) > 0)}')
print('foreign lists from a plan with the same letter:', sum(1 for k in key if k[2].startswith('foreign') and letter_of[k[2].split(':')[1][:3]] == letter_of[k[0]]))
