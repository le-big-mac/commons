#!/usr/bin/env python3
"""List the sites the survey has in each landmark's box: names only (no coordinates are printed here)."""
import os, json, glob, sys
H = os.path.expanduser('~/picard/lit/ign/boxes/')
for f in sorted(glob.glob(H + '*-point-rdf.json')) + sorted(glob.glob(H + '*-point-rbf.json')):
    d = json.load(open(f, encoding='utf-8')); nm = os.path.basename(f)[:-5]
    g = {}
    for x in d.get('features', []):
        p = x['properties']; g.setdefault(p.get('groupe_info'), []).append(p.get('no'))
    if not g and 'rbf' in nm: continue
    print('%s: %d points in %d sites' % (nm, len(d.get('features', [])), len(g)))
    print('    ' + '; '.join('%s [%s]' % (k, ','.join(str(v) for v in sorted(vs, key=str))) for k, vs in sorted(g.items(), key=lambda kv: str(kv[0]))))
