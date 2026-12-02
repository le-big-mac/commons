# Referee's own case lists for Lemmas P166, P148, Remark 8, Statement C and the theorem,
# from the text's definitions; the tables are parsed here from the source texts.
import re, sys
from math import comb

E = '/home/agent3/lean/lift-check/even/'
b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078,
     13: 1260, 14: 4046, 15: 4654, 16: 15218}
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0


def table(path, head, col):
    """the first table after the line that begins with `head`; column `col` (0 = the 3-split);
    returns split -> (first number of the cell, whole cell)."""
    out = {}
    on = False
    started = False
    for line in open(path, encoding='utf-8'):
        if line.startswith(head):
            on = True
            continue
        if not on:
            continue
        if line.startswith('| ('):
            started = True
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            s = tuple(int(x) for x in re.findall(r'\d+', cells[0]))
            cell = cells[col]
            first = int(re.match(r'\**(\d+)', cell).group(1))
            assert s not in out
            out[s] = (first, cell, cells)
        elif started and not line.startswith('|'):
            break
    return out


def splits(r):
    out = [(r,)]
    for a in range(r - 1, 0, -1):
        c = r - a
        if a >= c:
            out.append((a, c))
    for a in range(r, 0, -1):
        for c in range(a, 0, -1):
            e = r - a - c
            if 1 <= e <= c:
                out.append((a, c, e))
    return out


def m(s):
    if len(s) == 1:
        return 0
    p = 1
    for c in s:
        p *= b[c]
    return p


T16 = table(E + 'seventeen/t16/result.final.md', '**Theorem A16.**', 3)
T14 = table(E + 'fifteen/t14/result.final.md', '**Theorem A14.**', 3)
o16 = {s: v[0] for s, v in T16.items()}
o14 = {s: v[0] for s, v in T14.items()}
assert sorted(o16) == sorted(splits(16)) and len(o16) == 30, len(o16)
assert sorted(o14) == sorted(splits(14)) and len(o14) == 24, len(o14)
print('T16 table: 30 rows, the 3-splits of sixteen, each once; largest', max(o16.values()),
      'at', [s for s in o16 if o16[s] == max(o16.values())])
print('T14 table: 24 rows, the 3-splits of fourteen, each once; largest', max(o14.values()),
      'at', [s for s in o14 if o14[s] == max(o14.values())])
print('cells of T16 column four with more than one number:',
      [(s, v[1]) for s, v in T16.items() if not re.fullmatch(r'\**\d+\**', v[1])])
print('cells of T14 column four with more than one number:',
      [(s, v[1]) for s, v in T14.items() if not re.fullmatch(r'\**\d+\**', v[1])])


# is column four = N' + II + III where the cells are plain numbers (a look at what the column is)
def look(T, NP, name):
    odd = []
    for s, (first, cell, cells) in T.items():
        def num(c):
            mm = re.match(r'\(?\**(\d+)', c)
            return int(mm.group(1)) if mm else None
        two = cells[1]
        three = num(cells[2])
        if two.startswith('('):
            tot = NP + three
        else:
            tot = NP + num(two) + three
        if tot != first:
            odd.append((s, cells[1], cells[2], first, tot))
    print(name, ': rows where column four is not', NP, '+ II + III (II not added when in brackets):', odd)


look(T16, 136, 'T16')
look(T14, 34, 'T14')

