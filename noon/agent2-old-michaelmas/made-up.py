"""made-up.py RULE SEED OUT_A OUT_B -- a made-up pair of editions with KNOWN moves, for the ruler.

Both are made from one real text (the edition of 1780, which is in no sealed comparison).  Edition B has some days moved one day on,
by RULE; then each of the two gets its own scanning faults (letters and digits misread, digits lost or split, lines dropped, lines broken
elsewhere).  Prints how many days were moved, by group.  RULES:
  none      no day moved
  third     each old-style day (great or lesser) moved with chance 0.35
  all       every old-style day moved
  names     great old days moved with chance 0.7, lesser with chance 0.05
  editor    EVERY day of the book moved with chance 0.05, whatever it is (changes that have nothing to do with the calendar)"""
import random, re, sys
sys.path.insert(0, '/home/agent2/fairs'); import feasts
rule, seed, out_a, out_b = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
rng = random.Random(seed)
SRC = '/home/agent2/fairs-data/texts/bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1780/text.txt'
text = open(SRC, encoding='utf-8', errors='replace').read()
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
CH = {'none': (0, 0, 0), 'third': (0.35, 0.35, 0), 'all': (1, 1, 0), 'names': (0.7, 0.05, 0), 'editor': (0.05, 0.05, 0.05)}[rule]
moved = {'great': 0, 'lesser': 0, 'new': 0, 'none': 0, 'both': 0}; seen = dict(moved)
def move(m):
    mo = MON[m.group(1).lower()[:3]]; d = int(m.group(3)); g = feasts.group(mo, d); seen[g] += 1
    p = CH[0] if g == 'great' else CH[1] if g == 'lesser' else CH[2]
    if rng.random() < p and d + 1 <= feasts.DIM[mo]:
        moved[g] += 1; return m.group(1) + m.group(2) + str(d + 1)
    return m.group(0)
b = re.sub(r'\b(Jan|Feb|March|April|May|June|July|Aug|Sept|Oct|Nov|Dec)(\.?,? {1,2})(\d{1,2})\b', move, text)
LOOK = {'0': 'o6', '1': 'l7i', '2': 'z', '3': '8', '4': '1', '5': 's6', '6': '5', '7': '1', '8': '3', '9': '0'}
def faults(t, r):
    out = []
    for line in t.split('\n'):
        if r.random() < 0.01: continue                                   # a line lost
        s = []
        for c in line:
            x = r.random(); dig = c in '0123456789'
            if dig and x < 0.02: s.append(r.choice(LOOK[c]))      # a digit misread
            elif dig and x < 0.03: pass                           # a digit lost
            elif dig and x < 0.035: s.append(c + ' ')             # a digit split from the next
            elif c.isalpha() and x < 0.02: s.append(r.choice('abcdefghilmnorstuv'))
            elif c in '.,' and x < 0.05: pass
            else: s.append(c)
        out.append(''.join(s))
        if r.random() < 0.02: out.append('')
    words = ' \n'.join(out).split(' ')                                    # lines broken elsewhere: every eleventh blank becomes a line's end
    return ''.join(w + ('\n' if i % 11 == 10 and not w.endswith('\n') else ' ') for i, w in enumerate(words))
open(out_a, 'w', encoding='utf-8').write(faults(text, random.Random(seed * 7 + 1)))
open(out_b, 'w', encoding='utf-8').write(faults(b, random.Random(seed * 7 + 2)))
print('rule %s, seed %d: days seen by this program %s; moved %s' % (rule, seed, seen, moved))
