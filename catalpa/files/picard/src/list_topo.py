#!/usr/bin/env python3
"""List, for each landmark, the steeple points (construction_ponctuelle, nature Clocher) and the named places of
worship, castles, towers and monuments (zone_d_activite_ou_d_interet) of the topographic layer; for each steeple
point the nearest named place and how far its outline's middle lies (metres), and the nearest geodetic point of the
survey read in sheets.tsv with its description. No figure of Picard's is used here."""
import os, json, glob, math, re
H = os.path.expanduser('~/picard/lit/ign/')


def d_m(la1, lo1, la2, lo2):
    return math.hypot((la1 - la2) * 111200, (lo1 - lo2) * 111200 * math.cos(math.radians(la1)))


def centre(g):
    pts = []
    def walk(c):
        if isinstance(c[0], (int, float)): pts.append(c[:2])
        else:
            for x in c: walk(x)
    walk(g['coordinates'])
    return sum(p[1] for p in pts) / len(pts), sum(p[0] for p in pts) / len(pts), len(pts)


geo = [l.rstrip('\n').split('\t') for l in open(H + 'sheets.tsv', encoding='utf-8')]
for f in sorted(glob.glob(H + 'topo/*-cp.json')):
    nm = os.path.basename(f)[:-8]
    cp = [x for x in json.load(open(f, encoding='utf-8'))['features'] if x['properties'].get('nature') in ('Clocher', 'Minaret')]
    zf = H + 'topo/%s-zai.json' % nm
    zs = []
    if os.path.exists(zf):
        for x in json.load(open(zf, encoding='utf-8'))['features']:
            p = x['properties']
            if p.get('categorie') in ('Religieux', 'Culture et loisirs') or re.search(r'(?i)tour|ch[aâ]teau|observatoire|[ée]glise|cath|basilique|prieur|abbaye', str(p.get('toponyme') or '') + str(p.get('nature') or '')):
                la, lo, n = centre(x['geometry']); zs.append((p.get('toponyme'), p.get('nature'), p.get('nature_detaillee'), la, lo))
    print('\n== %s: %d steeple points; %d named places kept' % (nm, len(cp), len(zs)))
    for x in cp:
        lo, la = x['geometry']['coordinates'][:2]; p = x['properties']
        near = sorted((d_m(la, lo, z[3], z[4]), z[0], z[1], z[2]) for z in zs)[:1]
        g = sorted((d_m(la, lo, float(r[7]), float(r[8])), r[1], r[3], r[4][:60]) for r in geo)[:1]
        print('   steeple point %s (stated precision %s m, %s): nearest named place %s; nearest geodetic point %s' % (
            p['cleabs'][-6:], p.get('precision_planimetrique'), p.get('methode_d_acquisition_planimetrique'),
            ('%.0f m: %s [%s/%s]' % near[0]) if near else 'none', ('%.1f m: %s (%s) %s' % g[0]) if g and g[0][0] < 400 else 'none within 400 m'))
    names = sorted(set((z[0] or '?', z[1] or '', z[2] or '') for z in zs))
    keep = [n for n in names if re.search(r'(?i)tour|ch[aâ]teau|observatoire|[ée]glise|cath|basilique|prieur|abbaye|samson|pierre|christophe|notre', n[0] + n[2])]
    print('   named places (of %d): ' % len(names) + '; '.join('%s [%s%s]' % (a, b, '/' + c if c else '') for a, b, c in keep[:40]))
