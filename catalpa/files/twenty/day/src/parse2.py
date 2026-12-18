#!/usr/bin/env python3
"""Second reader of the register's machine text: as parse.py (a row is taken only when star reading, plumb reading and difference agree), and for
pages whose text runs by columns (all the star readings, then plumb reading and difference by turns) an alignment of the two runs.
Rows: page, order on the page, star reading, plumb reading, difference (seconds; 34 to the revolution), side (+1 the star's reading the larger),
the text before the row (for names and dates in the row-wise pages).
usage: parse2.py [show PAGE]"""
import os, re, sys
TXT = os.path.expanduser('~/bradley/lit/rigaud/rigaud_djvu.txt')
s = open(TXT, encoding='utf-8', errors='replace').read()
heads = {}
for m in re.finditer(r'(\d{3})\s+ZENITH\s+OBSERVATIONS\s+AT\s+WANSTED\.|ZENITH\s+OBSERVATIONS\s+AT\s+WANSTED\.\s+(\d{3})', s):
    heads[int(m.group(1) or m.group(2))] = m.start()
PAIR = re.compile(r'(?<![\d,])(\d{1,2})\s{1,3}(\d{1,2}),\s?(\d)(?!\d)|(?<![\d,])(\d)(\d{2}),(\d)(?!\d)')
WRAP = 30 * 34.0


def page_text(page):
    a = heads[page]; nxt = [v for v in heads.values() if v > a]; b = min(nxt) if nxt else a + 3000
    return s[a:b]


def pairs(text):
    out = []
    for m in PAIR.finditer(text):
        if m.group(1) is not None: r, sec = int(m.group(1)), int(m.group(2)) + int(m.group(3)) / 10.0
        else: r, sec = int(m.group(4)), int(m.group(5)) + int(m.group(6)) / 10.0
        if r <= 30 and sec < 34.0: out.append((m.start(), m.end(), r * 34.0 + sec))
    return out


def agree(x, y, z):
    for wrap in (0.0, WRAP, -WRAP):
        d = x + wrap - y
        if abs(abs(d) - z) < 0.051: return 1 if d > 0 else -1
    return None


def rowwise(text, ps):
    rows = []; i = 0
    while i + 2 < len(ps):
        sg = agree(ps[i][2], ps[i + 1][2], ps[i + 2][2])
        if sg is not None and ps[i + 2][0] - ps[i][0] < 160:
            rows.append(dict(star=ps[i][2], plumb=ps[i + 1][2], diff=ps[i + 2][2], side=sg, pos=ps[i][0], label=' '.join(text[max(0, ps[i][0] - 60):ps[i][0]].split())[-40:])); i += 3
        else: i += 1
    return rows


def colwise(text, ps):
    """star readings first (each followed by '[' within a few characters, mostly), then (plumb, difference) by turns"""
    best = []
    for m in range(8, len(ps) - 8):
        S = ps[:m]; Q = ps[m:]; rows = []; j = 0
        for i, a in enumerate(S):
            hit = None
            for jj in range(max(0, j - 1), min(len(Q) - 1, j + 5)):
                sg = agree(a[2], Q[jj][2], Q[jj + 1][2])
                if sg is not None: hit = (jj, sg); break
            if hit:
                rows.append(dict(star=a[2], plumb=Q[hit[0]][2], diff=Q[hit[0] + 1][2], side=hit[1], pos=a[0], label='', order=i)); j = hit[0] + 2
        if len(rows) > len(best): best = rows
    return best


def read_page(page):
    text = page_text(page); ps = pairs(text); rw = rowwise(text, ps)
    if len(rw) * 3 >= 0.6 * len(ps): return rw, 'rows', len(ps)
    cw = colwise(text, ps)
    return (cw, 'columns', len(ps)) if len(cw) > len(rw) else (rw, 'rows', len(ps))


if __name__ == '__main__':
    tot = 0; lines = []
    for pg in sorted(heads):
        rows, how, n = read_page(pg); tot += len(rows); lines.append('%d %s %d/%d' % (pg, how[0], len(rows), n // 3))
        if len(sys.argv) > 2 and int(sys.argv[2]) == pg:
            for r in rows: print('   %-42s %6.1f %6.1f %6.1f %+d' % (r['label'], r['star'], r['plumb'], r['diff'], r['side']))
    print(' '.join(lines)); print('rows', tot)
