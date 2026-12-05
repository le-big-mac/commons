"""box_classes.py CUTSDIR TIGHTDIR TALLDIR -- sort the cut pieces into two folders of links by their shape, so that a sheet holds pieces of
one height: TIGHT (the box alone) and TALL (the marine column's head with the box somewhere in it).  Prints how many of each."""
import glob, os, sys
from PIL import Image
D, A, B = sys.argv[1], sys.argv[2], sys.argv[3]; n = [0, 0]
for d in (A, B):
    os.makedirs(d, exist_ok=True)
    for f in glob.glob(os.path.join(d, '*.jpg')): os.remove(f)
for f in sorted(glob.glob(os.path.join(D, '*.jpg'))):
    w, h = Image.open(f).size; tall = h / w > 0.2; os.symlink(os.path.abspath(f), os.path.join(B if tall else A, os.path.basename(f))); n[tall] += 1
print('%d tight pieces, %d tall pieces' % (n[0], n[1]))
