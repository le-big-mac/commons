"""founders-table.py -- the second, unsealed eye check laid beside the recognised text: for each of the 46 founders' strips, what the blind reader
copied and what sites.py had read from the scan's text (the three newspaper pages from the Library of Congress have no reading by sites.py: their
recognised words are in loc-may1865.out and the strips' own output).  Prints the table and how many strips agree in the word."""
import json, re
F = json.load(open('/home/agent2/fall-data/founders.json', encoding='utf-8')); L = json.load(open('/home/agent2/fall-data/founders-loc.json', encoding='utf-8'))
R = dict((a, [x.strip() for x in b.split('|')]) for a, b in re.findall(r'^(f\d\d):\s*(.+?)\s*$', open('/home/agent2/fall/eye/reader-founders.md', encoding='utf-8').read(), re.M)); assert len(R) == 46
rows = [(it['year'] or 0, it['name'], it['title'][:54], it['ocr'], it['key']) for it in F] + [(1865, n, t[:54], '-', 'Library of Congress') for n, t in L.items()]
same = n = 0
print('year  strip  the reader: between "that we" and "in" | after "the support of" | after "The"   [recognised word]   printing')
for y, name, title, ocr, key in sorted(rows):
    a, b, c = R[name]; w = a.split()[-1] if a else '?'
    if ocr != '-': n += 1; same += (w == ocr)
    print('%4d  %s  %-9s | %-36s | %-11s  [%s]  %s  (%s)' % (y, name, a, b, c, ocr, title, key[:40]))
print('FOUNDERS: %d strips; of the %d from the Internet Archive the reader\'s word is the recognised word in %d' % (len(rows), n, same))
