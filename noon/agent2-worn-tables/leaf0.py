"""leaf0.py ROOT SETFILE -- for each scan of the set: are its pictures numbered from 0 or from 1?  Asks the Archive for the picture of leaf 0:
'not found' means the pictures begin at 1, and then the picture named leaf N is the page whose OCR text is the index's entry N-1.
Writes ROOT/ITEM/shift.txt: 0 or 1 (or ? with the status, when the answer is neither a picture nor 'not found')."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia
root = sys.argv[1]; n = {'0': 0, '1': 0, '?': 0}
for it in open(sys.argv[2]).read().split():
    d = os.path.join(root, it); p = os.path.join(d, 'shift.txt')
    if not os.path.isdir(d): continue
    if os.path.exists(p): n[open(p).read().split()[0]] += 1; continue
    c = ia.get('https://archive.org/download/%s/page/leaf0_w350.jpg' % it, os.path.join(d, 'leaf0000.probe.jpg'))
    v = '0' if c == 200 else '1' if c == 404 else '? %d' % c
    open(p, 'w').write(v + '\n'); n[v[0]] += 1
    if c == 200: os.remove(os.path.join(d, 'leaf0000.probe.jpg'))
print('pictures numbered from 0: %d scans; from 1: %d; not told: %d' % (n['0'], n['1'], n['?']))
