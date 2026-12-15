#!/usr/bin/env python3
"""Turn the gathered typings into the data files, with my decisions on the cells the typists left open or
disagreed on.
usage: todata.py [check]     (check: say what is still open and write nothing)
Reads type/gathered-a.json, type/gathered-b.json and type/decisions.tsv:
    print  table-key  ring  col  value   # how I decided
  col counts the cells of the typed row from 0 (the ring) as in type/compare.out; or the words total_tang,
  total_diff, sines for the lines under a sum table (value "-" for none).
Writes data/a1778/*.txt and data/b1812/*.txt. Adds nothing up."""
import os, sys, json, re

HOME = os.path.expanduser('~/schehallien/')
FOLD = dict(a='a1778', b='b1812')


def decisions():
    D = {}
    p = HOME + 'type/decisions.tsv'
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            body = line.split('#')[0].rstrip('\n')
            if not body.strip():
                continue
            w = body.split('\t') if '\t' in body else body.split(None, 4)
            w = [x.strip() for x in w]
            D[(w[0], w[1], w[2], w[3])] = w[4]
    return D


def under(t):
    """the three figures under a sum table, from the typed lines; None where the words are not there"""
    out = dict(total_tang=None, total_diff=None, sines=None)
    for line in t['below']:
        m = re.match(r'^\s*(\d*\.\d+|\d+)\s*=', line)       # the figure that stands before the "=" (check-self-73, finding 24)
        if not m:
            if re.search(r'\d', line):
                out.setdefault('unread', []).append(line)
            continue
        v = m.group(1); low = line.lower().replace('ſ', 's')
        tang = 'tang' in low; dif = 'diff' in low and 'tang' not in low; sin = re.search(r'[sf]ines', low) is not None
        if tang:
            out['total_tang'] = v
        if dif:
            out['total_diff'] = v
        if sin:
            out['sines'] = v
    return out


def main():
    check = len(sys.argv) > 1 and sys.argv[1] == 'check'
    D = decisions(); used = set(); open_ = []; starred = []
    for pr in 'ab':
        G = json.load(open(HOME + 'type/gathered-%s.json' % pr))
        if not check:
            os.makedirs(HOME + 'data/' + FOLD[pr], exist_ok=True)
        for key in sorted(G):
            t = G[key]; kind, no = key.split('-'); lines = ['TITLE ' + t['title'], 'PAGE ' + str(t['page'])]
            seen = set()
            for row in t['rows']:
                ring = row[0]
                row = list(row)
                for j in range(len(row)):
                    k = (pr, key, ring, str(j))
                    if k in D:
                        row[j] = '' if D[k] == '-' else D[k]; used.add(k)
                ri = 13 if kind == 'alt' else 1
                if len(row) > ri and ring.isdigit():
                    r = (2 * int(ring) - 1) * 1000.0 / 3.0
                    want = '333 1/3' if int(ring) == 1 else '%d' % round(r)
                    got = row[ri]
                    if got != want and ('?' in got or (got and want.replace(' 1/3', '').startswith(got.replace(' ', '')) and len(got) < len(want))):
                        row[ri] = want + '*'; starred.append('%s %s ring %s radius: typed "%s"' % (pr, key, ring, got))
                if (pr, key, ring, 'drop') in D:
                    used.add((pr, key, ring, 'drop')); continue
                if ring in seen:
                    open_.append('%s %s ring %s: typed twice' % (pr, key, ring)); continue
                seen.add(ring)
                if any('?' in c for c in row):
                    open_.append('%s %s ring %s: a question mark left: %s' % (pr, key, ring, ' | '.join(c or '-' for c in row)))
                c = [x if x else '-' for x in row]
                if kind == 'alt':
                    if len(c) != 14:
                        open_.append('%s %s ring %s: %d cells, 14 wanted' % (pr, key, ring, len(c))); continue
                    lines.append('R %s | %s | %s' % (c[0], ' '.join(x.replace(' ', '_') for x in c[1:13]), c[13]))
                else:
                    if len(c) == 17:
                        rad, S, T, d, Dd = c[1], c[2], c[3], c[4:16], c[16]
                    elif len(c) == 4:
                        rad, S, T, d, Dd = c[1], c[2], c[3], ['-'] * 12, '-'
                    elif len(c) == 5:
                        rad, S, T, d, Dd = c[1], c[2], c[3], ['-'] * 12, c[4]
                    else:
                        open_.append('%s %s ring %s: %d cells, 17, 5 or 4 wanted' % (pr, key, ring, len(c))); continue
                    lines.append('R %s | %s | %s | %s | %s | %s' % (c[0], rad, S, T, ' '.join(d), Dd))
            if kind == 'sum':
                u = under(t)
                u['foot_diff'] = t['foot'][-1][-1] if t['foot'] else None
                for what in ('total_tang', 'total_diff', 'sines', 'foot_diff'):
                    k = (pr, key, '-', what)
                    if k in D:
                        u[what] = None if D[k] == '-' else D[k]; used.add(k)
                for ln in u.pop('unread', []):
                    if not any((pr, key, '-', w) in D for w in ('total_tang', 'total_diff', 'sines')):
                        open_.append('%s %s: a line under the table with a figure not before an "=": %s' % (pr, key, ln))
                if u['total_tang'] is None or u['sines'] is None:
                    open_.append('%s %s: under the table I cannot find %s in: %s' % (pr, key, [w for w in u if u[w] is None], ' // '.join(t['below'] + [' '.join(f) for f in t['foot']])))
                if any('?' in (u[w] or '') for w in u):
                    open_.append('%s %s: a question mark under the table: %s' % (pr, key, u))
                lines += ['TOTAL tang %s' % (u['total_tang'] or '-'), 'TOTAL diff %s' % (u['total_diff'] or '-'), 'FOOT diff %s' % (u['foot_diff'] or '-'), 'SINES %s' % (u['sines'] or '-')]
            if not check:
                open('%sdata/%s/%s.txt' % (HOME, FOLD[pr], key), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    for k in D:
        if k not in used:
            open_.append('a decision that fits no typed cell: %s' % (k,))
    print('decisions: %d, used %d; radii not read whole, set down from the ring and starred: %d; still open: %d' % (len(D), len(used), len(starred), len(open_)))
    open(HOME + 'type/starred-radii.txt', 'w').write('\n'.join(starred) + '\n')
    for o in open_:
        print('  ' + o)
    if open_ and not check:
        raise SystemExit('data written, but with open places: not fit for the seal')


if __name__ == '__main__':
    main()
