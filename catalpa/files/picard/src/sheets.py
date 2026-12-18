#!/usr/bin/env python3
"""Fetch the survey's sheet for each candidate point of each landmark and read what the point is.
usage: sheets.py            (fetches what is not yet there; prints site, point, the sheet's description; no coordinates)
Candidates: the sites of the landmark's own commune, or (Paris, Montlhery, Montjay) the points within a stated distance
of a remembered place (good to a few hundred metres; used only to pick sheets to read).
Writes lit/ign/sheets.tsv: landmark, site, point name, letter, description, seen-in-place line, lat, lon, sheet file."""
import os, re, sys, json, glob, math, subprocess, time
H = os.path.expanduser('~/picard/'); PY = os.path.expanduser('~/ipd/.venv/bin/python'); GET = os.path.expanduser('~/bin/get.py')
BY_NAME = {'C': ['BRIE-COMTE-ROBERT'], 'I': ['CLERMONT'], 'L': ['COIVREL'], 'N': ['SOURDON'], 'R': ['MONTDIDIER'], 'V': ['AMIENS'],
           'Q': ['FLEURINES'], 'H': ['DAMMARTIN-EN-GOELE'], 'G': ['MAREIL-EN-FRANCE'], 'E': ['CHAMPCUEIL'], 'K': ['JONQUIERES'],
           'M': ['BOULOGNE-LA-GRASSE'], 'A': ['VILLEJUIF'], 'B': ['JUVISY-SUR-ORGE'], 'F': ['VILLEVAUDE'], 'D': ['LINAS', 'MONTLHERY']}
BY_PLACE = {'D': (48.6354, 2.2722, 700), 'F': (48.912, 2.655, 1500), 'S': (48.8532, 2.3490, 300), 'Z': (48.8364, 2.3365, 300), 'P': (48.8867, 2.3425, 400)}


def dist(la1, lo1, la2, lo2):
    return math.hypot((la1 - la2) * 111200, (lo1 - lo2) * 111200 * math.cos(math.radians(la1)))


feats = {}
for f in glob.glob(H + 'lit/ign/boxes/*.json'):
    for x in json.load(open(f, encoding='utf-8')).get('features', []):
        p = x['properties']; lo, la = x['geometry']['coordinates'][:2]
        feats[p['nom']] = (p.get('groupe_info') or '', p.get('no') or '', p.get('url') or '', la, lo, p.get('etat') or '', p.get('reseau') or '')
rows = []
for nom, (site, no, url, la, lo, etat, res) in sorted(feats.items()):
    for L, names in BY_NAME.items():
        if any(site == n or site.startswith(n + ' ') for n in names): rows.append((L, site, nom, no, url, la, lo, etat))
    for L, (pla, plo, r) in BY_PLACE.items():
        if dist(la, lo, pla, plo) <= r and not any(q[0] == L and q[2] == nom for q in rows): rows.append((L, site, nom, no, url, la, lo, etat))
rows.sort()
out = []
for L, site, nom, no, url, la, lo, etat in rows:
    m = re.search(r'/(pt-[a-z]+-\d+\.pdf)$', url)
    if not m: print('odd sheet address for', nom); continue
    fn = H + 'lit/ign/sheets/' + m.group(1)
    if not (os.path.exists(fn) and os.path.getsize(fn) > 1000):
        r = subprocess.run([PY, '-I', '-B', GET, url, fn, '--max', '60'], capture_output=True, text=True)
        if r.returncode != 0: print('NOT FETCHED', nom, (r.stdout or '').strip().split('\n')[-1][:100]); continue
        time.sleep(2)
    t = subprocess.run(['pdftotext', '-layout', fn, '-'], capture_output=True, text=True).stdout
    desc = ' / '.join(re.sub(r'\s+', ' ', x.strip()) for x in re.findall(r'^\s*Point \([^)]*\) :.*$', t, re.M))
    seen = ' / '.join(sorted(set(re.sub(r'\s+', ' ', x.strip()) for x in re.findall(r'Point [a-zéè ]*(?:vu|détruit|disparu|non retrouvé|déterioré|détérioré)[^\n]*', t))))
    loc = re.search(r'localisation :\s*(.*)', t); rem = re.search(r'Remarques :\s*(.*)', t)
    out.append((L, site, nom, no, desc, seen, etat, '%.7f' % la, '%.7f' % lo, m.group(1)))
    print('%s | %-24s | %-11s | %-2s | %s | %s | %s' % (L, site, nom, no, desc[:110], seen[:40], etat))
open(H + 'lit/ign/sheets.tsv', 'w', encoding='utf-8').write('\n'.join('\t'.join(r) for r in out) + '\n')
print('sheets read:', len(out))
