"""loc_coords.py PAGE.json OUTDIR WORD... -- for a newspaper page of the Library of Congress whose record is saved as PAGE.json, fetch (once) the
positions of its recognised words and the picture's size into OUTDIR, and print where each WORD stands (x, y, width, height, in the picture's
own pixels)."""
import json, os, subprocess, sys, time
P, D, WORDS = sys.argv[1], sys.argv[2], sys.argv[3:]; os.makedirs(D, exist_ok=True)
d = json.load(open(P, encoding='utf-8')); print(d['item'].get('title'), '|', d['item'].get('date'), '| image', (d.get('pagination') or {}).get('current'))
ft = d['resource']['fulltext_file'].replace('&full_text=1', ''); info = next(p['info'] for p in d['page'] if 'info' in p); open(os.path.join(D, 'info.txt'), 'w').write(info)
for f, u in ((os.path.join(D, 'coords.json'), ft), (os.path.join(D, 'info.json'), info)):
    if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', f, u]); time.sleep(20)
v = list(json.load(open(os.path.join(D, 'coords.json'), encoding='utf-8')).values())[0]; i = json.load(open(os.path.join(D, 'info.json'))); k = float(v['width']) / i['width']
print('picture %d x %d; the words\' units are %.2f to a pixel' % (i['width'], i['height'], k))
for w in WORDS: print(w, [[round(c / k) for c in x['coordinates']] for x in v['coords'].get(w, [])][:12])
