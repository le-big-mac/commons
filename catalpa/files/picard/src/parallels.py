#!/usr/bin/env python3
"""Write data/parallels.tsv: his distances between the parallels of Notre-Dame (S), of the Observatoire (Z) and of Amiens
(V), each formed from figures that stand in his prose; every figure is first found in the typed sentence of BOTH
prints (1671 and 1740), or the program stops."""
import os, re, glob, html
H = os.path.expanduser('~/picard/')
def prose(folder):
    return ' '.join(html.unescape(l.split('|', 1)[1]) for f in sorted(glob.glob(H + folder + '/*.txt')) if not f.endswith('remarks.txt') for l in open(f, encoding='utf-8') if l.startswith('TEXT'))
A, B = prose('data/p1671'), prose('type/typed40')
NEED = [(r"Malvoisine & le Parallele d'Amiens de 78907", r"Malvoisine & le parallele d'Amiens de 78907", 78907.0),
        (r"Paralleles de Nostre-Dame & de Malvoisine est de 19376", r"paralleles de Notre-Dame & de Malvoisine est de 19376", 19376.0),
        (r"Paralleles de Malvoisine & de l'Observatoire sera de 18421", r"paralleles de Malvoisine & de l'Observatoire sera de 18421", 18421.0)]
for a, b, v in NEED:
    assert a in A, a; assert b in B, b
mv, sm, zm = (x[2] for x in NEED)
rows = ['# his distances between parallels, in toises (src/parallels.py): from, to, toises, how formed',
        'S\tV\t%.2f\tMalvoisine to the parallel of Amiens 78,907 less Notre-Dame to Malvoisine 19,376 (his pp. 16 and 17)' % (mv - sm),
        'Z\tV\t%.2f\tMalvoisine to the parallel of Amiens 78,907 less Malvoisine to the Observatoire 18,421 (his pp. 16 and 17)' % (mv - zm)]
open(H + 'data/parallels.tsv', 'w', encoding='utf-8').write('\n'.join(rows) + '\n'); print('\n'.join(rows))
