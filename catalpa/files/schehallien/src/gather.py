#!/usr/bin/env python3
"""Gather the typists' files of one print into tables, and compare the two prints cell by cell.
usage: gather.py            (reads type/desks.tsv: desk, print, pdfpage, kind; writes type/gathered-a.json, -b.json, type/compare.out)
No figure is added up here: this only says what was typed and where the two typings differ."""
import os, sys, json, re

HOME = os.path.expanduser('~/schehallien/')


def norm(c):
    c = c.strip().replace('·', '.').replace(',', '.')
    c = re.sub(r'\s+', ' ', c)
    if c in ('', '-', '.', '..', '...', '—', '–'):
        return ''
    return c


def read_desk(desk):
    p = HOME + 'type/desks/' + desk + '/typed.txt'
    if not os.path.exists(p):
        return None
    T = []; page = None; cur = None; bad = []
    for ln, line in enumerate(open(p, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line.strip():
            continue
        parts = [x.strip() for x in line.split('|')]
        tag = parts[0].upper()
        if tag == 'PAGE':
            page = parts[1] if len(parts) > 1 else None
        elif tag == 'TABLE':
            cur = dict(no=parts[1] if len(parts) > 1 else '?', title=' | '.join(parts[2:]), head=[], rows=[], below=[], foot=[], page=page, desk=desk)
            T.append(cur)
        elif cur is None:
            bad.append((ln, line))
        elif tag == 'HEAD':
            cur['head'] = parts[1:]
        elif tag == 'ROW':
            cur['rows'].append([norm(x) for x in parts[1:]])
        elif tag == 'BELOW':
            cur['below'].append(' | '.join(parts[1:]))
        elif tag == 'FOOT':
            cur['foot'].append(parts[1:])
        else:
            bad.append((ln, line))
    return dict(desk=desk, page=page, tables=T, bad=bad)


def gather(pr, desks):
    """tables of one print in page order; a continued table ('?') joins the one before of the same kind"""
    out = {}; order = []; notes = []
    for desk, kind, pg in desks:
        D = read_desk(desk)
        if D is None:
            notes.append('%s: no typed.txt' % desk); continue
        for ln, line in D['bad']:
            notes.append('%s line %d not understood: %s' % (desk, ln, line[:80]))
        for t in D['tables']:
            m = re.match(r'^(\d+)', t['no'])
            if m:
                key = '%s-%02d' % (kind, int(m.group(1)))
                if key in out:
                    notes.append('%s: table %s typed again on desk %s (rows joined)' % (pr, key, desk))
                    out[key]['rows'] += t['rows']; out[key]['below'] += t['below']; out[key]['foot'] += t['foot']; out[key]['desks'].append(desk)
                else:
                    out[key] = dict(title=t['title'], head=t['head'], rows=list(t['rows']), below=list(t['below']), foot=list(t['foot']), desks=[desk], page=t['page'])
                    order.append(key)
            else:
                prev = [k for k in order if k.startswith(kind)]
                if not prev:
                    notes.append('%s: a continued table on desk %s with nothing before it' % (pr, desk)); continue
                k = prev[-1]
                out[k]['rows'] += t['rows']; out[k]['below'] += t['below']; out[k]['foot'] += t['foot']; out[k]['desks'].append(desk)
                notes.append('%s: desk %s continues %s' % (pr, desk, k))
    return out, order, notes


def main():
    desks = {'a': [], 'b': []}
    for line in open(HOME + 'type/desks.tsv'):
        if line.strip() and not line.startswith('#'):
            desk, pr, pg, kind = line.split()[:4]
            desks[pr].append((desk, kind, int(pg)))
    G = {}; L = []
    for pr in 'ab':
        desks[pr].sort(key=lambda x: x[2])
        G[pr], order, notes = gather(pr, desks[pr])
        json.dump(G[pr], open(HOME + 'type/gathered-%s.json' % pr, 'w'), indent=0)
        L.append('== print %s: %d tables: %s' % (pr, len(order), ' '.join(order)))
        for n in notes:
            L.append('   note: ' + n)
        nq = 0
        for k in order:
            t = G[pr][k]; w = {}
            for r in t['rows']:
                w[len(r)] = w.get(len(r), 0) + 1
                nq += sum(1 for c in r if '?' in c)
            L.append('   %s desk %s: %d rows; cells per row %s; head %d; below %d; foot %d' % (k, ','.join(t['desks']), len(t['rows']), dict(sorted(w.items())), len(t['head']), len(t['below']), len(t['foot'])))
        L.append('   cells with a question mark: %d' % nq)
    L.append('== the two typings compared (a = 1778, b = 1812)')
    nd = 0; ncell = 0; nrow = 0
    for k in sorted(set(G['a']) | set(G['b'])):
        if k not in G['a'] or k not in G['b']:
            L.append('%s: only in print %s' % (k, 'a' if k in G['a'] else 'b')); continue
        A = {r[0]: r for r in G['a'][k]['rows']}; B = {r[0]: r for r in G['b'][k]['rows']}
        if len(A) != len(G['a'][k]['rows']) or len(B) != len(G['b'][k]['rows']):
            L.append('%s: a ring typed twice (a %d rows, %d rings; b %d rows, %d rings)' % (k, len(G['a'][k]['rows']), len(A), len(G['b'][k]['rows']), len(B)))
        for ring in sorted(set(A) | set(B), key=lambda s: (len(s), s)):
            if ring not in A or ring not in B:
                L.append('%s ring %s: only in print %s: %s' % (k, ring, 'a' if ring in A else 'b', ' | '.join((A.get(ring) or B.get(ring))))); nd += 1; continue
            a, b = A[ring], B[ring]; nrow += 1
            if len(a) != len(b):
                L.append('%s ring %s: %d cells in a, %d in b\n      a: %s\n      b: %s' % (k, ring, len(a), len(b), ' | '.join(x or '-' for x in a), ' | '.join(x or '-' for x in b))); nd += 1; continue
            for j, (x, y) in enumerate(zip(a, b)):
                ncell += 1
                if x != y:
                    style = x.lstrip('0') == y.lstrip('0') or x.replace(' ', '') == y.replace(' ', '')
                    L.append('%s ring %s col %d: a "%s"  b "%s"%s' % (k, ring, j, x or '-', y or '-', '  (style only)' if style else '')); nd += 1
        la, lb = G['a'][k]['below'] + [' '.join(f) for f in G['a'][k]['foot']], G['b'][k]['below'] + [' '.join(f) for f in G['b'][k]['foot']]
        na = sorted(re.findall(r'\d*\.\d+|\d+', ' '.join(la))); nb = sorted(re.findall(r'\d*\.\d+|\d+', ' '.join(lb)))
        if na != nb:
            L.append('%s under the table: a %s  b %s' % (k, ' '.join(na), ' '.join(nb))); nd += 1
    L.append('rows held side by side: %d; cells: %d; places where the typings differ: %d' % (nrow, ncell, nd))
    open(HOME + 'type/compare.out', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
