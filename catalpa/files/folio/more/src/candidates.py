# Candidate pairs of spellings of one word in the First Folio, made by rule from whole-book totals of the dialogue (no regard to place).
# usage: python3 -I candidates.py [MIN, default 40]   -> prints the pairs by class with both totals; writes ~/folio/more/candidates.tsv
# A pair is kept when both forms stand MIN times or more.  Classes of difference (one change between the two forms):
#   e   a final e added:            do/doe, he/hee, son/sonne is class nn
#   y   y against ie at the end:    very/verie
#   iy  i against y inside or at the end before e/es: daies/dayes, lie/lye, voice/voyce
#   ll  final l against ll:         wil/will
#   ee  ee against ea or ie:        deere/deare, greefe/griefe; and e against ee: here/heere
#   ou  or against our; o, oo against ou: honor/honour, yong/young, blood/bloud
#   nn  a doubled final consonant with e against the single: sonne/son, warre/war
#   ap  an apostrophe:              ha's/has, i'le/ile, do's/does
import sys, os, re, collections
MIN = int(sys.argv[1]) if len(sys.argv) > 1 else 40; HOME = os.path.expanduser('~'); C = collections.Counter(); TOKEN = re.compile(r"[a-z]+(?:'[a-z]+)*")
with open(HOME + '/folio/out/lines.tsv', encoding='utf-8') as f:
    next(f)
    for l in f:
        r = l.rstrip('\n').split('\t')
        if len(r) >= 6 and r[4] in ('l', 'p'):
            for t in TOKEN.findall(r[5].lower().replace('’', "'")): C[t] += 1
W = {w for w, n in C.items() if n >= MIN}; pairs = {}
def add(cls, a, b):
    if a in W and b in W and a != b: pairs.setdefault(tuple(sorted((a, b), key=lambda w: (len(w), w))), cls)
for w in W:
    add('e', w, w + 'e')
    if w.endswith('y'): add('y', w, w[:-1] + 'ie')
    if w.endswith('ys'): add('y', w, w[:-2] + 'ies')
    for i, ch in enumerate(w):
        if ch == 'y' and 0 < i and not w.endswith('y'): add('iy', w[:i] + 'i' + w[i + 1:], w)
    if w.endswith('ye'): add('iy', w[:-2] + 'ie', w)
    if w.endswith('l') and not w.endswith('ll'): add('ll', w, w + 'l')
    for a, b in (('ee', 'ea'), ('ee', 'ie')):
        for m in re.finditer(a, w): add('ee', w, w[:m.start()] + b + w[m.end():])
    for m in re.finditer(r'(?<!e)e(?!e)', w):
        if 0 < m.start() < len(w) - 1: add('ee', w, w[:m.start()] + 'ee' + w[m.end():])
    for a, b in (('or', 'our'), ('oo', 'ou'), ('on', 'oun')):
        for m in re.finditer(a, w): add('ou', w, w[:m.start()] + b + w[m.end():])
    if len(w) >= 2 and w[-1] not in 'aeiouy': add('nn', w, w + w[-1] + 'e')
    if "'" in w: add('ap', w.replace("'", ''), w)
    if w.endswith("'s"): add('ap', w[:-2] + 'es', w)
out = sorted(pairs.items(), key=lambda kv: (kv[1], -min(C[kv[0][0]], C[kv[0][1]])))
with open(HOME + '/folio/more/candidates.tsv', 'w') as f:
    f.write('class\tform_a\tn_a\tform_b\tn_b\n'); [f.write(f'{cls}\t{a}\t{C[a]}\t{b}\t{C[b]}\n') for (a, b), cls in out]
by = collections.defaultdict(list)
for (a, b), cls in out: by[cls].append(f'{a} {C[a]}/{b} {C[b]}')
print(f'forms standing {MIN} times or more: {len(W)}; pairs: {len(out)}')
for cls in ('e', 'y', 'iy', 'll', 'ee', 'ou', 'nn', 'ap'): print(f'\n{cls} ({len(by[cls])}): ' + '; '.join(by[cls]))
