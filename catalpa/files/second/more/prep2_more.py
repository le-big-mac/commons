#!/usr/bin/env python3
# "More readers", stage 2: when the new readers' lists are in (more/read/Pxx-rK.reply.txt, K = 5 to 8), the piles the judges read.
# TWO piles for each plan (a and b), each in the first round's form (prep2.py): the judge's task; the plan's line labels; the checker's findings;
# FIVE lists under the letters V to Z. In each pile: two of the plan's four NEW lists, two of its four OLD lists (one of a reader who had my
# check-lists and one of a reader who had not), and one FOREIGN list (a reader's list, new or old, for another plan: where there is one, a plan
# whose lines bear the same letter), which can hold none of the findings. So old and new lists stand before the same judges, unmarked.
# Which lists go to which pile, the foreign lists and the letters: one seeded draw (20261223). A list's items after the tenth are cut.
#   out: more/judge/P01-a.batch.txt, P01-b.batch.txt ..     more/out/lists-more.tsv (plan, pile, letter, reader or foreign:reader, round, items, cut)
import csv, os, random, re
H = os.path.expanduser; B = H('~/second/'); M = B + 'more/'
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
TASK = open(B + 'sheet/task-judge.txt', encoding='utf-8').read().rstrip() + '\n'
PL = rd(B + 'out/plans.tsv'); NEW = rd(M + 'out/readers-more.tsv'); OLD = rd(B + 'out/readers.tsv'); R = random.Random(20261223); key = []
letter_of = {p['plan']: (open(B + f'out/labels/{p["plan"]}.txt', encoding='utf-8').read()[:1]) for p in PL}
path = lambda rid: (M if int(rid[-1]) >= 5 else B) + f'read/{rid}.reply.txt'
ITEM = re.compile(r'^\s*(?:#+\s*)?\**\s*(\d+)\s*[.):]', re.M)
def ten(t):
    """the reply, cut before its eleventh numbered item; the number of items and how many were cut"""
    starts = [(int(m.group(1)), m.start()) for m in ITEM.finditer(t)]; seq = []
    for n, pos in starts:
        if n == len(seq) + 1: seq.append(pos)
    if len(seq) > 10: return t[:seq[10]].rstrip(), 10, len(seq) - 10
    return t, len(seq), 0
everyone = [r['reader'] for r in OLD] + [r['reader'] for r in NEW]
for pl in PL:
    code = pl['plan']; fs = rd(B + f'findings/{code}.tsv')
    new = [r['reader'] for r in NEW if r['plan'] == code]; plain = [r['reader'] for r in OLD if r['plan'] == code and r['arm'] == 'plain']; lst = [r['reader'] for r in OLD if r['plan'] == code and r['arm'] == 'list']
    assert len(new) == 4 and len(plain) == 2 and len(lst) == 2, code
    R.shuffle(new); R.shuffle(plain); R.shuffle(lst)
    same = [p['plan'] for p in PL if p['plan'] != code and letter_of[p['plan']] == letter_of[code]]
    for k, pile in enumerate('ab'):
        donor = R.choice(same) if same else R.choice([p['plan'] for p in PL if p['plan'] != code])
        foreign = R.choice([r for r in everyone if r[:3] == donor])
        five = [(r, r, 'new') for r in new[2 * k:2 * k + 2]] + [(plain[k], plain[k], 'old'), (lst[k], lst[k], 'old'), ('foreign:' + foreign, foreign, 'foreign')]; R.shuffle(five)
        with open(M + f'judge/{code}-{pile}.batch.txt', 'w', encoding='utf-8') as g:
            g.write(TASK + '\n=== THE PLAN\'S LINES (label: opening words) ===\n\n' + open(B + f'out/labels/{code}.txt', encoding='utf-8').read())
            g.write(f'\n=== THE REVIEWER\'S FINDINGS ({len(fs)}) ===\n')
            for f in fs: g.write(f"\n{f['g']}. {(f['title'] + ' ' + f['body']).replace('**', '')}\n")
            for letter, (name, rid, rnd) in zip('VWXYZ', five):
                t, n, cut = ten(open(path(rid), encoding='utf-8').read().strip())
                g.write(f'\n=== LIST {letter} ===\n\n{t}\n'); key.append((code, pile, letter, name, rnd, str(n), str(cut)))
        # the pile's head (task, labels, findings) is, byte for byte, the head of the first round's pile for this plan
        a = open(B + f'judge/{code}.batch.txt', encoding='utf-8').read(); b = open(M + f'judge/{code}-{pile}.batch.txt', encoding='utf-8').read()
        assert a[:a.index('\n=== LIST V ===')] == b[:b.index('\n=== LIST V ===')], code
with open(M + 'out/lists-more.tsv', 'w', encoding='utf-8') as g:
    g.write('plan\tpile\tletter\treader\tround\titems\tcut\n')
    for k in key: g.write('\t'.join(k) + '\n')
import statistics, collections
c = collections.Counter(k[4] for k in key); assert c == {'new': 52, 'old': 52, 'foreign': 26}, c
assert sorted(k[3] for k in key if k[4] != 'foreign') == sorted(everyone)          # every list, old and new, stands in exactly one pile
nw = [k for k in key if k[4] == 'new']
print(f'{len(key)} lists in {len(set((k[0], k[1]) for k in key))} piles (two for a plan): {c["new"]} new, {c["old"]} old, {c["foreign"]} foreign; numbered items in a new reader\'s list: middle {statistics.median(int(k[5]) for k in nw)}, least {min(int(k[5]) for k in nw)}, most {max(int(k[5]) for k in nw)}; new lists cut at ten: {sum(1 for k in nw if int(k[6]) > 0)}; new lists with fewer than ten items: {sum(1 for k in nw if int(k[5]) < 10)}')
print('foreign lists from a plan with the same letter:', sum(1 for k in key if k[4] == 'foreign' and letter_of[k[3].split(':')[1][:3]] == letter_of[k[0]]), '; foreign lists that are a new reader\'s:', sum(1 for k in key if k[4] == 'foreign' and int(k[3][-1]) >= 5))
