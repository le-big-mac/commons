#!/usr/bin/env python3
"""Gather the typists' files of Maskelyne's tables (two copies of one printing) and set them side by side.
usage: gather.py          reads type/desks.tsv (desk, copy, pdf page, printed page); writes type/gathered-a.json,
                          type/gathered-c.json and type/compare.out. Nothing is reckoned here."""
import os, re, json

HOME = os.path.expanduser('~/maskelyne/')


def norm(s):
    return re.sub(r'\s+', ' ', s.strip())


def read_desk(desk):
    p = HOME + 'type/desks/' + desk + '/typed.txt'
    D = dict(desk=desk, page=None, side='', faces=[], stars=[], notes=[], bad=[])
    cur = None
    for ln, line in enumerate(open(p, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line.strip():
            continue
        parts = [norm(x) for x in line.split('|')]
        tag = parts[0].upper()
        if tag == 'PAGE':
            D['page'] = parts[1] if len(parts) > 1 else None
        elif tag == 'SIDE':
            D['side'] = ' | '.join(parts[1:])
        elif tag == 'FACES':
            D['faces'] = parts[1:]
        elif tag == 'STAR':
            cur = dict(name=parts[1] if len(parts) > 1 else '', limb=parts[2] if len(parts) > 2 else '', obs=[])
            D['stars'].append(cur)
        elif tag == 'OBS' and cur is not None:
            cur['obs'].append(dict(col=parts[1] if len(parts) > 1 else '', date=parts[2] if len(parts) > 2 else '', reading=parts[3] if len(parts) > 3 else ''))
        elif tag == 'NOTE':
            D['notes'].append(' | '.join(parts[1:]))
        else:
            D['bad'].append((ln, line))
    return D


def key_reading(s):
    """a reading with its accidents of punctuation taken out, for comparing two typings: letter, digits, colons"""
    return re.sub(r'[ .,]', '', s)


def key_date(s):
    return re.sub(r'[ .,:]', '', s).lower()


def main():
    desks = {}
    for line in open(HOME + 'type/desks.tsv'):
        if line.strip():
            desk, cp, pdf, page = line.split()
            desks.setdefault(cp, []).append((int(page), desk))
    G = {}; L = []
    for cp in sorted(desks):
        G[cp] = {}
        for page, desk in sorted(desks[cp]):
            D = read_desk(desk); G[cp][str(page)] = D
            L.append('copy %s p. %d (desk %s): printed page "%s"; side "%s"; faces %s; stars %d; observations %d; notes %d; question marks %d%s'
                     % (cp, page, desk, D['page'], D['side'][:60], D['faces'], len(D['stars']), sum(len(s['obs']) for s in D['stars']), len(D['notes']),
                        sum(1 for s in D['stars'] for x in [s['name'], s['limb']] + [o['date'] + o['reading'] for o in s['obs']] if '?' in x),
                        ('; LINES NOT UNDERSTOOD %d' % len(D['bad'])) if D['bad'] else ''))
        json.dump(G[cp], open(HOME + 'type/gathered-%s.json' % cp, 'w'), indent=0)
    cps = sorted(G); assert len(cps) == 2
    A, C = G[cps[0]], G[cps[1]]
    L.append('== the two typings side by side (copy %s against copy %s)' % (cps[0], cps[1]))
    nd = ns = no = 0; nstyle = 0
    for page in sorted(A, key=int):
        a, c = A[page], C[page]
        if norm(a['side']).lower().rstrip('.') != norm(c['side']).lower().rstrip('.'):
            L.append('p. %s side: a "%s"  c "%s"' % (page, a['side'], c['side'])); nd += 1
        if [f.lower() for f in a['faces']] != [f.lower() for f in c['faces']]:
            L.append('p. %s faces: a %s  c %s' % (page, a['faces'], c['faces'])); nd += 1
        if len(a['stars']) != len(c['stars']):
            L.append('p. %s: %d star rows in a, %d in c' % (page, len(a['stars']), len(c['stars']))); nd += 1
        for i, (sa, sc) in enumerate(zip(a['stars'], c['stars']), 1):
            ns += 1
            if sa['name'].lower().rstrip('.') != sc['name'].lower().rstrip('.'):
                L.append('p. %s row %d name: a "%s"  c "%s"' % (page, i, sa['name'], sc['name'])); nd += 1
            if sa['limb'].replace(' ', '') != sc['limb'].replace(' ', ''):
                L.append('p. %s row %d (%s) limb: a "%s"  c "%s"' % (page, i, sa['name'], sa['limb'], sc['limb'])); nd += 1
            if len(sa['obs']) != len(sc['obs']):
                L.append('p. %s row %d (%s %s): %d observations in a, %d in c\n      a: %s\n      c: %s' % (page, i, sa['name'], sa['limb'], len(sa['obs']), len(sc['obs']),
                         ' ; '.join('%s %s %s' % (o['col'], o['date'], o['reading']) for o in sa['obs']), ' ; '.join('%s %s %s' % (o['col'], o['date'], o['reading']) for o in sc['obs']))); nd += 1
                continue
            for j, (oa, oc) in enumerate(zip(sa['obs'], sc['obs']), 1):
                no += 1
                if oa['col'] != oc['col'] or key_date(oa['date']) != key_date(oc['date']) or key_reading(oa['reading']) != key_reading(oc['reading']):
                    L.append('p. %s row %d (%s %s) obs %d: a "%s | %s | %s"  c "%s | %s | %s"' % (page, i, sa['name'], sa['limb'], j, oa['col'], oa['date'], oa['reading'], oc['col'], oc['date'], oc['reading'])); nd += 1
                elif oa['date'] != oc['date'] or oa['reading'] != oc['reading']:
                    nstyle += 1
    L.append('star rows side by side: %d; observations: %d; places where the typings differ: %d; differing only in a stop, a comma or a space: %d' % (ns, no, nd, nstyle))
    open(HOME + 'type/compare.out', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
