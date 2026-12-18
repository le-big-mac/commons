#!/usr/bin/env python3
"""Ask the survey's topographic layer (BD TOPO, by the same WFS) for point constructions and named places of interest
round the landmarks that have no geodetic point, or whose geodetic point needs a name. One request at a time through
~/bin/get.py (the robots guard first), two seconds apart. Saved as lit/ign/topo/NAME-LAYER.json (untrusted: JSON only).
usage: ask_topo.py LAYERKEY [NAME ...]   LAYERKEY: cp (construction_ponctuelle), zai (zone_d_activite_ou_d_interet),
                                          bat (batiment; tight box round a place given as NAME:lat:lon)"""
import os, sys, subprocess, time
H = os.path.expanduser('~/picard/'); PY = os.path.expanduser('~/ipd/.venv/bin/python'); GET = os.path.expanduser('~/bin/get.py')
LM = {'D-montlhery': (48.6354, 2.2722), 'F-montjay': (48.912, 2.655), 'I-clermont': (49.379, 2.413), 'L-coivrel': (49.555, 2.556),
      'N-sourdon': (49.708, 2.391), 'R-montdidier': (49.648, 2.570), 'S-notredame': (48.853, 2.349), 'Z-observatoire': (48.8364, 2.3365),
      'P-montmartre': (48.8867, 2.3425), 'Q-stchristophe': (49.262, 2.585), 'C-brie': (48.6904, 2.6086), 'V-amiens': (49.8947, 2.3022)}
LAY = {'cp': 'construction_ponctuelle', 'zai': 'zone_d_activite_ou_d_interet', 'bat': 'batiment'}
key = sys.argv[1]; args = sys.argv[2:]
todo = []
if key == 'bat':
    for a in args:
        n, la, lo = a.split(':'); todo.append((n, float(la), float(lo), 0.0012, 0.0018))
else:
    for n, (la, lo) in LM.items():
        if args and n not in args: continue
        todo.append((n, la, lo, 0.012, 0.018) if n[0] not in 'FQ' else (n, la, lo, 0.03, 0.045))
for n, la, lo, dla, dlo in todo:
    out = H + 'lit/ign/topo/%s-%s.json' % (n, key)
    if os.path.exists(out) and os.path.getsize(out) > 50: print('have', out); continue
    url = ('https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&TYPENAMES=BDTOPO_V3:%s'
           '&BBOX=%.4f,%.4f,%.4f,%.4f,urn:ogc:def:crs:EPSG::4326&COUNT=1000&OUTPUTFORMAT=application/json') % (LAY[key], la - dla, lo - dlo, la + dla, lo + dlo)
    r = subprocess.run([PY, '-I', '-B', GET, url, out, '--max', '90'], capture_output=True, text=True)
    print(n, key, '|', (r.stdout or '').strip().split('\n')[-1][:60], '| exit', r.returncode)
    time.sleep(2)
