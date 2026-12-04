"""loc-strip.py OUT-DIR NAME PAGE-RECORD.json -- for one newspaper page at the Library of Congress: its recognised words with their boxes (the
page's ALTO file), the words around "in the struggle", and a strip of the page's picture there, cut by the library's own image service
(two lines above the words to two below, the column and a little more).  Prints the words as recognised and the strip's size."""
import sys, os, re, json, subprocess, time
import xml.etree.ElementTree as ET
from PIL import Image
out, name, rec = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3], encoding='utf-8'))
def get(url, path):
    if not os.path.exists(path):
        subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '240', '-o', path + '.part', url], check=True); time.sleep(2); os.rename(path + '.part', path)
    return path
alto = next(p['url'] for p in rec['page'] if p['url'].endswith('.xml')); iiif = re.sub(r'/full/pct:[\d.]+/0/default\.jpg$', '', next(p['url'] for p in rec['page'] if '/iiif/' in p['url']))
root = ET.parse(get(alto, os.path.join(out, name + '.alto.xml'))).getroot(); info = json.load(open(get(iiif + '/info.json', os.path.join(out, name + '.info.json'))))
W = [(e.get('CONTENT'), float(e.get('HPOS')), float(e.get('VPOS')), float(e.get('WIDTH')), float(e.get('HEIGHT'))) for e in root.iter() if e.tag.endswith('String')]
page = next(e for e in root.iter() if e.tag.endswith('Page')); sx = info['width'] / float(page.get('WIDTH')); sy = info['height'] / float(page.get('HEIGHT'))
L = [re.sub(r'[^a-z]', '', w[0].lower()) for w in W]; hits = [i for i in range(len(L) - 1) if L[i].startswith('strug') and any(x.startswith('deter') for x in L[i:i + 8])]
print('%s: %d words on the page; the passage found %d times' % (name, len(W), len(hits)))
for n, i in enumerate(hits):
    seg = W[max(0, i - 14):i + 22]; print('   as recognised: ' + ' '.join(w[0] for w in seg))
    near = W[max(0, i - 6):i + 8]; h = sorted(w[4] for w in near)[len(near) // 2]
    x0 = min(w[1] for w in near) - 3 * h; x1 = max(w[1] + w[3] for w in near) + 3 * h; y0 = min(w[2] for w in near) - 2.5 * h; y1 = max(w[2] + w[4] for w in near) + 2.5 * h
    reg = '%d,%d,%d,%d' % (max(0, x0 * sx), max(0, y0 * sy), (x1 - x0) * sx, (y1 - y0) * sy); p = get('%s/%s/full/0/default.jpg' % (iiif, reg), os.path.join(out, '%s-%d.jpg' % (name, n + 1)))
    im = Image.open(p); k = min(4.0, max(1.0, 40 / max(1.0, h * sy)))
    if k > 1: im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    im.save(os.path.join(out, '%s-%d.png' % (name, n + 1))); print('   strip %s-%d.png %s' % (name, n + 1, im.size))
