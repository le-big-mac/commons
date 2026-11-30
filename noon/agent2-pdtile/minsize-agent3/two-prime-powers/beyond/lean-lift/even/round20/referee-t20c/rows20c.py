# Referee's own table of the 44 first splits of twenty elements, written from the
# TEXT of the Rules (R0) to (R6) in result.as-returned.md (not from tables20.py).
from math import comb
import re, sys

def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)

O = dict(zip(range(1, 19), [0, 0, 2, 0, 8, 2, 28, 8, 96, 40, 344, 154, 1260, 614, 4654, 2348, 17394, 8984]))
NP = dict(zip(range(2, 19, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544]))
NUodd = dict(zip(range(1, 20, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668]))
OS = dict(zip(range(3, 16, 2), [0, 2, 8, 30, 124, 626, 4384]))
OS[17] = O[17]          # trivial, as the proof of Theorem A20 says
OS[1] = 0
NPRIME = 2178
TARGET = 219190 - comb(20, 10)

def NU(r): return NUodd[r] if r % 2 else Z(r) + NP[r]

def PP(a, b): return O[a] * O[b] - (O[a] - OS[a]) * (O[b] - OS[b]) // 2

def R2(parts):
    p1 = 1; p2 = 1
    for r in parts:
        p1 *= Z(r) + O[r]; p2 *= Z(r)
    return p1 - p2

def Ecount(x, y, z):
    tot = 0
    for s in range(-min(x, y, z), min(x, y, z) + 1):
        if s == 0 or (x + s) % 2: continue
        tot += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
    return tot

def Sprime(x, y, z):
    def t(a, b, c): return NP[a + b] * NP[a + c] / 2
    def u(a, b, c): return min(t(a, b, c), NP[a + b] * M(c), NP[a + c] * M(b))
    tX, tY, tZ = t(x, y, z), t(y, x, z), t(z, x, y)
    uX, uY, uZ = u(x, y, z), u(y, x, z), u(z, x, y)
    v = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
    assert v == int(v)
    return int(v)

def R6_II(x, y, z):
    def one(y, z): return NU(x + y) * min(NU(x + z) / 2, M(z) + NP[y + z] / 2, 2 ** z)
    v = min(one(y, z), one(z, y))
    assert v == int(v)
    return int(v)

def row(parts):
    """returns (E, IIother, III) by the Rules alone"""
    parts = tuple(parts)
    if len(parts) == 1: return (0, 0, 0)
    if len(parts) == 2:
        a, b = parts
        if b == 1: return (0, 0, 0)                      # (19,1): (R1)
        if a % 2 == 0: return (0, 0, R2(parts))           # (R1), (R2)
        return (0, 0, PP(a, b))                           # (R1), (R3)
    a, b, c = parts
    if all(r % 2 == 0 for r in parts):
        return (Ecount(a, b, c), Sprime(a, b, c), R2(parts))   # (R4), (R2)
    if c == 1:                                            # (R5): (a,b,1)
        v = 2 * (NU(a + 1) / 2) * (NU(b + 1) / 2)
        assert v == int(v)
        return (0, int(v), 0)
    ev = [r for r in parts if r % 2 == 0]; od = [r for r in parts if r % 2]
    assert len(ev) == 1 and len(od) == 2 and min(od) >= 3
    x = ev[0]; y, z = od
    return (0, R6_II(x, y, z), Z(x) * PP(y, z) + O[x] * O[y] * O[z])

LEMMA_III = {(17, 3): 30688, (15, 5): 24428, (12, 6, 2): 2 * 3704, (10, 8, 2): 2 * 3504,
             (8, 6, 6): 5120, (10, 6, 4): 6 * 976, (8, 8, 4): 6 * 816}

def partitions20():
    out = [(20,)]
    for a in range(19, 9, -1): out.append((a, 20 - a))
    for a in range(18, 0, -1):
        for b in range(a, 0, -1):
            c = 20 - a - b
            if 1 <= c <= b: out.append((a, b, c))
    return out

def table():
    T = {}
    for p in partitions20():
        E, II, III = row(p)
        III2 = LEMMA_III.get(p, III)
        T[p] = dict(E=E, II=II, III_rules=III, III=III2, row_rules=E + II + III + NPRIME, row=E + II + III2 + NPRIME)
    return T

if __name__ == '__main__':
    T = table()
    print('partitions:', len(T))
    # the text's table
    txt = open(sys.argv[1], encoding='utf-8').read()
    rows = re.findall(r'^\| \(([0-9,]+)\) \| ([0-9]+) \| ([0-9]+) \| ([0-9; †]+) \| ([0-9]+) \| ([0-9; †]+) \| ([0-9]+) \| (.*?) \|$', txt, re.M)
    print('rows parsed from the text:', len(rows))
    diffs = 0; seen = set()
    for r in rows:
        p = tuple(int(v) for v in r[0].split(','))
        seen.add(p)
        mine = T[p]
        def two(s):
            s = s.replace('†', '').strip()
            v = [int(w) for w in s.split(';')]
            return (v[0], v[-1])
        E, II = int(r[1]), int(r[2]); III_r, III_l = two(r[3]); Np = int(r[4]); row_r, row_l = two(r[5]); tot = int(r[6])
        status = r[7]
        mystatus = 'closed' if mine['row'] <= TARGET else 'open'
        ok = (E == mine['E'] and II == mine['II'] and III_r == mine['III_rules'] and III_l == mine['III'] and Np == NPRIME
              and row_r == mine['row_rules'] and row_l == mine['row'] and tot == mine['row'] + comb(20, 10)
              and (('closed' in status) == (mystatus == 'closed')))
        if 'open' in status:
            above = int(re.search(r'\((\d+) above\)', status).group(1))
            ok = ok and above == mine['row'] - TARGET
        if not ok:
            diffs += 1; print('DIFFERS', p, r, mine)
    print('rows of mine not in the text:', sorted(set(T) - seen), '; rows of the text not mine:', sorted(seen - set(T)))
    print('rows that differ:', diffs)
    closed = [p for p in T if T[p]['row'] <= TARGET]; opened = [p for p in T if T[p]['row'] > TARGET]
    print('closed:', len(closed), 'open:', len(opened), sorted(((T[p]['row'], p) for p in opened), reverse=True))
    print('largest row:', max(T[p]['row'] for p in T), '+', comb(20, 10), '=', max(T[p]['row'] for p in T) + comb(20, 10))
    oa = [p for p in T if T[p]['row_rules'] > TARGET]
    print('by the Rules alone: closed', len(T) - len(oa), '; open:', sorted(((T[p]['row_rules'], p) for p in oa), reverse=True))
    print('room of the closed rows (smallest first):', sorted((TARGET - T[p]['row'], p) for p in closed)[:8])
    for p in partitions20():
        m = T[p]; print(p, m['E'], m['II'], m['III_rules'], m['III'], m['row_rules'], m['row'])
