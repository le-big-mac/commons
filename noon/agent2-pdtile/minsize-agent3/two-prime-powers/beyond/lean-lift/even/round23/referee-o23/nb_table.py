# NUM-B: the table of Lemma S23 recomputed from the rules as the TEXT states them (not from the author's code).
# Numbers typed here from the SOURCES (looked up by me; the report says where each stands).
import re, sys
from math import comb

NB = 237866                      # Lemma B23 of the text under review
# nu(r), r odd: bound on |N| of r elements
NU_ODD = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1204, 17: 4448, 19: 16668, 21: 62838}
# nu'(r), r even: bound on |N'| of r elements
NUP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178}
# b(r) = 2^r beta(r)
B = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046,
     15: 4654, 16: 15218, 17: 17394, 18: 57604, 19: 65526, 20: 219190, 21: 248462}


def nu(r):
    if r % 2:
        return NU_ODD[r]
    return comb(r, r // 2) + NUP[r]


def splits(m):
    out = []
    for a in range(m, 0, -1):
        for b in range(min(a, m - a), -1, -1):
            c = m - a - b
            if c > b or c < 0:
                continue
            out.append(tuple(x for x in (a, b, c) if x > 0))
    return out


def M3(cs):
    tot = 0
    for s in range(-max(cs), max(cs) + 1):
        if (s - cs[0]) % 2:
            continue
        p = 1
        for c in cs:
            if abs(s) > c or (c + s) % 2:
                p = 0
                break
            p *= comb(c, (c + s) // 2)
        tot += p
    return tot


def row(sp, special=True):
    """returns (rule name, II outside N, III)"""
    if len(sp) == 1:
        return 'nosplit', 0, 0
    if len(sp) == 2:
        a, b = sp
        if b == 1:
            return '(22,1)', 0, 0
        return '(a,b)', 0, B[a] * B[b]
    a, b, c = sp
    if c == 1:
        if b == 1:
            return 'single3', None, None
        return '(a,b,1)', 2 * (nu(a + 1) // 2) * (nu(b + 1) // 2), 0
    III = B[a] * B[b] * B[c]
    odd = [x for x in sp if x % 2]
    if len(odd) == 1:
        o = odd[0]
        ev = [x for x in sp if x % 2 == 0]
        assert len(ev) == 2
        e1, e2 = ev
        return 'one odd', min(nu(e1 + o) * 2 ** e2, nu(e2 + o) * 2 ** e1), III
    assert len(odd) == 3, sp
    if special and sp == (17, 3, 3):
        assert M3(sp) == 476476
        return '(17,3,3)', 476476 + 3 * NUP[20], III
    II = M3(sp)
    for i in range(3):
        s, t = [sp[j] for j in range(3) if j != i]
        II += NUP[s + t] * 2 ** sp[i]
    return 'all odd', II, III


def main():
    sps = splits(23)
    print('number of 3-splits:', len(sps))
    mine = {}
    rules = {}
    for sp in sps:
        name, II, III = row(sp)
        rules[name] = rules.get(name, 0) + 1
        if name == 'single3':
            continue
        mine[sp] = (NB, II, III, NB + II + III)
    print('rows other than (21,1,1):', len(mine), ' by rule:', rules)
    top = sorted(((v[3], k) for k, v in mine.items()), reverse=True)[:6]
    print('largest rows:', top)
    print('largest II + III:', max((v[1] + v[2], k) for k, v in mine.items()))
    g = row((17, 3, 3), special=False)
    print('(17,3,3) by the general rule: II', g[1], 'total', NB + g[1] + g[2], '; by the rule used: II', mine[(17, 3, 3)][1],
          'total', mine[(17, 3, 3)][3], '; M =', M3((17, 3, 3)))
    # rows that use b(18..21)
    use = [k for k in mine if mine[k][2] and any(x >= 18 for x in k)]
    print('rows whose III uses b(18), ..., b(21):', use)
    # which rows use nu(21), nu'(20)
    # P23's numbers
    m23 = max(v[1] + v[2] for v in mine.values())
    print('P23: prime to 5, other split: 49164 + 4490 + %d = %d ; prime to 7: 184756 + 4490 + %d = %d' % (
        m23, 49164 + 4490 + m23, m23, 184756 + 4490 + m23))
    # compare with the text's table
    for path in sys.argv[1:]:
        txt = open(path).read()
        found = {}
        if True:
            for mm in re.finditer(r'^\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$', txt, re.M):
                sp = tuple(int(x) for x in mm.group(1).split(','))
                found[sp] = tuple(int(mm.group(i)) for i in (2, 3, 4, 5))
        else:
            for mm in re.finditer(r'\(([0-9, ]+)\)\D+?(\d+)\D+?(\d+)\D+?(\d+)\D+?(\d+)\s*$', txt, re.M):
                try:
                    sp = tuple(int(x) for x in mm.group(1).replace(' ', '').split(',') if x)
                except ValueError:
                    continue
                if sum(sp) == 23 and sp not in found:
                    found[sp] = tuple(int(mm.group(i)) for i in (2, 3, 4, 5))
        diff = [(k, mine[k], found.get(k)) for k in mine if found.get(k) != mine[k]]
        extra = [k for k in found if k not in mine]
        print('compared with', path, ': rows found there', len(found), '; rows of mine', len(mine), '; differing', len(diff),
              '; rows there that are not mine', extra)
        for d in diff:
            print('   DIFF', d)
    for k in sorted(mine, key=lambda k: (len(k), [-x for x in k])):
        print(k, *mine[k])


main()
