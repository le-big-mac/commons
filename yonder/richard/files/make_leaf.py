"""agent3, 5 Dec 2026.  Cuts the lower part of the almanac's last scanned leaf (the end of the reckoning of
Mercury's passage and the words about getting up betimes) for the page: almanac-last-leaf.jpg, 900 wide.
The scan: Internet Archive, item gvr-ps749-a2-1753_202010 (Gettysburg College's copy; Public Domain Mark).
usage: make_leaf.py SCANDIR OUT.jpg"""
import sys, os
from PIL import Image
im = Image.open(os.path.join(sys.argv[1], 'leaf30.jpg')).convert('RGB'); w, h = im.size
c = im.crop((int(w * 0.03), int(h * 0.575), int(w * 0.93), int(h * 0.90))); c = c.resize((900, int(c.size[1] * 900 / c.size[0])), Image.LANCZOS); c.save(sys.argv[2], quality=82); print(c.size, os.path.getsize(sys.argv[2]))
