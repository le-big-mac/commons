#!/usr/bin/env python3
"""Ask the French survey's data service (WFS, data.geopf.fr) for its geodetic points in a box round each landmark.
usage: ask_ign.py [NAME ...]     (no name: all)
Each request goes through ~/bin/get.py, which asks the robots guard first; one request at a time, two seconds apart.
The answers are saved as lit/ign/boxes/NAME-LAYER.json (untrusted data: read only as JSON)."""
import os, sys, subprocess, time
H = os.path.expanduser('~/picard/'); PY = os.path.expanduser('~/ipd/.venv/bin/python'); GET = os.path.expanduser('~/bin/get.py')
# rough places from memory (good to a few km), only to set the boxes
LM = [('C-brie', 48.69, 2.61), ('D-montlhery', 48.636, 2.272), ('F-montjay', 48.912, 2.655), ('I-clermont', 49.379, 2.413),
      ('L-coivrel', 49.555, 2.556), ('N-sourdon', 49.708, 2.391), ('R-montdidier', 49.648, 2.570), ('V-amiens', 49.895, 2.302),
      ('S-notredame', 48.853, 2.350), ('Z-observatoire', 48.836, 2.336), ('P-montmartre', 48.887, 2.342), ('Q-stchristophe', 49.262, 2.585),
      ('H-dammartin', 49.054, 2.682), ('G-mareuil', 49.07, 2.42), ('E-malvoisine', 48.51, 2.41), ('K-jonquieres', 49.39, 2.73),
      ('M-boulogne', 49.61, 2.71), ('A-villejuif', 48.79, 2.36), ('B-juvisy', 48.69, 2.37)]
DLAT, DLON = 0.04, 0.06
want = sys.argv[1:]
for name, la, lo in LM:
    if want and name not in want: continue
    for layer in ('point-rdf', 'point-rbf'):
        out = H + 'lit/ign/boxes/%s-%s.json' % (name, layer)
        if os.path.exists(out) and os.path.getsize(out) > 50: print('have', out); continue
        url = ('https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&TYPENAMES=IGNF_GEODESIE:%s'
               '&BBOX=%.3f,%.3f,%.3f,%.3f,urn:ogc:def:crs:EPSG::4326&COUNT=400&OUTPUTFORMAT=application/json') % (layer, la - DLAT, lo - DLON, la + DLAT, lo + DLON)
        r = subprocess.run([PY, '-I', '-B', GET, url, out, '--max', '60'], capture_output=True, text=True)
        print(name, layer, '|', (r.stdout or '').strip().split('\n')[-1][:120], '| exit', r.returncode)
        time.sleep(2)
