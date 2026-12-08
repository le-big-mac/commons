#!/usr/bin/env python3
# Stage 2: when the readers' lists are in (read/Pxx-rK.reply.txt), the files the two judges of each plan read.
#   out: judge/P01.batch.txt ..  the judge's task, the checker's findings on the plan (its words: title and up to 900 characters), and the four lists
#        under the letters W, X, Y, Z (dealt by a seeded shuffle, so that a judge cannot tell which reader had the author's lists)
#        out/lists.tsv         the key: plan, letter, reader
import csv, os, random, re
H = os.path.expanduser; B = H('~/second/')
rd = lambda p: list(csv.DictReader(open(B + p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
TASK = open(B + 'sheet/task-judge.txt', encoding='utf-8').read().rstrip() + '\n'
R = random.Random(20261217); key = []
for pl in rd('out/plans.tsv'):
    code = pl['plan']; fs = rd(f'findings/{code}.tsv'); readers = [r['reader'] for r in rd('out/readers.tsv') if r['plan'] == code]; R.shuffle(readers)
    with open(B + f'judge/{code}.batch.txt', 'w', encoding='utf-8') as g:
        g.write(TASK + f'\n=== THE REVIEWER\'S FINDINGS ({len(fs)}) ===\n')
        for f in fs: g.write(f"\n{f['g']}. {(f['title'] + ' ' + f['body']).replace('**', '')}\n")
        for letter, rid in zip('WXYZ', readers):
            t = open(B + f'read/{rid}.reply.txt', encoding='utf-8').read().strip()
            g.write(f'\n=== LIST {letter} ===\n\n{t}\n'); key.append((code, letter, rid, str(len(re.findall(r'^\s*\**\s*(\d+)[.)]', t, re.M)))))
with open(B + 'out/lists.tsv', 'w', encoding='utf-8') as g:
    g.write('plan\tletter\treader\titems\n')
    for k in key: g.write('\t'.join(k) + '\n')
import statistics
print(f'{len(key)} lists in {len(set(k[0] for k in key))} batches; numbered items in a list: middle {statistics.median(int(k[3]) for k in key)}, least {min(int(k[3]) for k in key)}, most {max(int(k[3]) for k in key)}; largest batch {max(os.path.getsize(B + f"judge/{c}.batch.txt") for c in set(k[0] for k in key))} characters')
