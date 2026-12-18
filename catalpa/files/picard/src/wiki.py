#!/usr/bin/env python3
"""From the saved encyclopedia articles: the coordinates each article gives, and its sentences about a steeple, spire or
tower being rebuilt, destroyed or added. usage: wiki.py [words]  (words: print the sentences too)"""
import os, re, sys, glob, html
H = os.path.expanduser('~/picard/lit/wiki/')
for f in sorted(glob.glob(H + '*.html')):
    s = open(f, encoding='utf-8', errors='replace').read()
    co = re.findall(r'data-lat="([-0-9.]+)"\s+data-lon="([-0-9.]+)"', s) or re.findall(r'"lat":([-0-9.]+),"lon":([-0-9.]+)', s)
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S); t = html.unescape(re.sub(r'<[^>]+>', ' ', t)); t = re.sub(r'\s+', ' ', t)
    print('%s: coordinates %s' % (os.path.basename(f)[:-5], co[0] if co else 'none found'))
    if len(sys.argv) > 1:
        sents = re.split(r'(?<=[.!?])\s+', t); n = 0
        for x in sents:
            if re.search(r'(?i)(clocher|fl[eè]che|tour\b|donjon)', x) and re.search(r'(?i)(reconstrui|d[ée]trui|incendi|rebât|refai|1918|guerre|xix|xviii|17\d\d|18\d\d|19\d\d|foudre|ajout|élev|édifi)', x) and len(x) < 420:
                print('     - ' + x[:400]); n += 1
                if n >= int(sys.argv[2]) if len(sys.argv) > 2 else n >= 6: break
