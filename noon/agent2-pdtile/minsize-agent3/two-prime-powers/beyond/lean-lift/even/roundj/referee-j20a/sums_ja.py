# Referee j20a: every sum of the quoted blocks of my part and of the tables of the J20 text formed again;
# T20's table in its copy as returned against the numbers "as returned" of the final text.
import re, sys
EV = '/home/agent3/lean/lift-check/even/'
TEXT = EV + 'roundj/j20/result.as-returned.md'
GOAL = 34434; Z20 = 184756
lines = open(TEXT, encoding='utf-8').read().split('\n')

def ev(expr):
    # a sum of products of integers, '·' the product
    tot = 0
    for term in expr.split('+'):
        p = 1
        for f in term.split('·'):
            p *= int(f.strip())
        tot += p
    return tot

pat_sum = re.compile(r'(?<![\d.])(\d+(?:\s*[+·]\s*\d+)+)\s*=\s*\**(\d+)\**')
pat_max = re.compile(r'max\(([^()]*)\)\s*=\s*\**(\d+)\**')
pat_pair = re.compile(r'(\d{5})\**\s+(?:bad signings )?outside F_0(?:\(B\))?[, ]*\(?(?:that is )?(?:at most )?\**(\d{6})\**(?: bad signings)?(?: in all| of 1048576)?')
n_eq = 0; n_bad = 0; n_pair = 0; n_pair_bad = 0
mine = set(range(42, 71)) | set(range(92, 164)) | set(range(228, 232))   # blocks (1), (3)-(6), Remark 18
for i, l in enumerate(lines, 1):
    if not l.startswith('>') or i not in mine:
        continue
    for m in pat_sum.finditer(l):
        expr, val = m.group(1), int(m.group(2))
        n_eq += 1
        if ev(expr) != val:
            n_bad += 1
            print('WRONG line %d: %s = %d (mine %d)' % (i, expr, val, ev(expr)))
    for m in pat_max.finditer(l):
        parts = [ev(x) for x in m.group(1).split(',')]
        n_eq += 1
        if max(parts) != int(m.group(2)):
            n_bad += 1
            print('WRONG line %d: max(%s) = %s' % (i, m.group(1), m.group(2)))
    # pairs "N ... outside F_0 (M in all)" or "N bad signings outside F_0, that is at most M"
    for m in re.finditer(r'(\d{5})\**\s+bad signings outside F_0\**[,;]? ?\(?(?:that is )?(?:at most )?\**(\d{6})', l):
        n_pair += 1
        if int(m.group(1)) + Z20 != int(m.group(2)):
            n_pair_bad += 1
            print('WRONG PAIR line %d: %s outside, %s in all' % (i, m.group(1), m.group(2)))
print('quoted lines of my part (blocks (1), (3) to (6), Remark 18): equalities "sum or product or max = number" formed again: %d, wrong: %d' % (n_eq, n_bad))
print('pairs "N bad signings outside F_0 ... M (in all)": %d, with N + 184756 != M: %d' % (n_pair, n_pair_bad))

# the table of check (b): lines 175-185
nb = 0
for i in range(175, 186):
    c = [x.strip() for x in lines[i - 1].strip().strip('|').split('|')]
    out, allb, room = int(c[2]), int(c[3]), int(c[4])
    ok = (out + Z20 == allb) and (GOAL - out == room) and out <= GOAL
    nb += 1
    if not ok:
        print('WRONG row of the table of check (b), line %d: %s' % (i, c))
print('table of check (b): rows %d; each: outside + 184756 = in all, 34434 - outside = room, outside <= 34434: checked' % nb)

# sums typed in the J20 text outside the blocks (my part: lines 215-238, 255-300)
n2 = 0; b2 = 0
for i, l in enumerate(lines, 1):
    if l.startswith('>') or not ((165 <= i <= 195) or (213 <= i <= 240) or (253 <= i <= 300) or i in (3, 11, 25, 27, 33, 34, 35, 36, 37, 38)):
        continue
    for m in pat_sum.finditer(l):
        n2 += 1
        if ev(m.group(1)) != int(m.group(2)):
            b2 += 1
            print('WRONG (own words) line %d: %s = %s' % (i, m.group(1), m.group(2)))
print('sums in the text\'s own words (lines of my part): %d, wrong: %d' % (n2, b2))

# numbers of the text's own words that are differences to 34434 or sums with 184756
checks = [
    ('room of (8,6,6) as returned', GOAL - 34428, 6), ('room by R866+ (i)', GOAL - 34422, 12), ('room (12,4,4)', GOAL - 34368, 66),
    ('room 39 rows', GOAL - 34386, 48), ('(18,2) by Remark 18', 2 * 9278 + 2178, 20734), ('(18,2) as stated', 2 * 8984 + 2178, 20146),
    ('O(18) threshold', (GOAL - 2178) // 2, 16128), ('room of O(18)', 16128 - 8984, 7144), ('219184', 34428 + Z20, 219184), ('219178', 34422 + Z20, 219178),
    ('219142', 34386 + Z20, 219142), ('219124', 34368 + Z20, 219124), ('218800', 34044 + Z20, 218800), ('219158', 34402 + Z20, 219158),
    ('218976', 34220 + Z20, 218976), ('219130', 34374 + Z20, 219130), ('2226 would do for (14,4,2)', 2178 + 48, 2226), ('2244 for (12,4,4)', 2178 + 66, 2244),
    ('(V2) room 2290', 2178 + (GOAL - 34322), 2290), ('2088 road 0', 2076 + 12, 2088), ('NU(15) room', 1645 - 1202, 443), ('NU(11) room', 121 - 92, 29),
    ('NP(16) room', 144 - 136, 8), ('O(14) room', 618 - 614, 4), ('2^20', 2 ** 20, 1048576), ('C(20,10)', __import__('math').comb(20, 10), Z20),
    ('219190', GOAL + Z20, 219190), ('57604 = 48620 + 8984', 48620 + 8984, 57604), ('57898', 48620 + 9278, 57898),
]
bad = [c for c in checks if c[1] != c[2]]
print('further numbers of the text formed again: %d, wrong: %d %s' % (len(checks), len(bad), bad))

# T20's table in its copy as returned against the numbers "as returned" of the final text
def table(path):
    raw = open(path, encoding='utf-8').read().split('\n')
    h = [k for k, l in enumerate(raw) if l.startswith('| 3-split |')]
    assert len(h) == 1
    out = {}
    k = h[0] + 2
    while raw[k].startswith('|'):
        c = [x.strip() for x in raw[k].strip().strip('|').split('|')]
        key = tuple(int(x) for x in re.findall(r'\d+', c[0]))
        out[key] = c
        k += 1
    return out
def strip_sec(cell):
    # drop the entries with the section sign and the marks of the final text
    parts = [p.strip() for p in cell.split(';') if '§' not in p]
    return '; '.join(parts)
tf = table(EV + 'round20/t20/result.final.md'); tr = table(EV + 'round20/t20/result.as-returned.md')
assert set(tf) == set(tr) and len(tr) == 44
d = 0
for key in tf:
    a = [strip_sec(x) for x in tf[key][1:8]]; b = [x for x in tr[key][1:8]]
    if a != b:
        d += 1
        print('T20 table, row %s: final without the § entries %s | as returned %s' % (key, a, b))
print('T20\'s table: rows of the final text that, with the § entries taken out, differ from the copy as returned: %d of 44' % d)
