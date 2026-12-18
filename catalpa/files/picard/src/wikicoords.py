"""the coordinates each saved encyclopedia article gives (first pair found)"""
import os, re, glob
def read():
    H = os.path.expanduser('~/picard/lit/wiki/'); W = {}
    for f in sorted(glob.glob(H + '*.html')):
        s = open(f, encoding='utf-8', errors='replace').read()
        co = re.findall(r'data-lat="([-0-9.]+)"\s+data-lon="([-0-9.]+)"', s) or re.findall(r'"lat":([-0-9.]+),"lon":([-0-9.]+)', s)
        if co: W[os.path.basename(f)[:-5]] = (float(co[0][0]), float(co[0][1]))
    return W
