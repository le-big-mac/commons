"""make-candidates-list.py -- candidates-list.tsv: the sealed search's candidates without the words that the search showed beside them (those
are other people's, some in copyright).  One thing is masked: an item of the Archive whose name is somebody's network address has the
address taken out of its identifier and title (it is no text that this study read)."""
import csv, os, re
U = os.path.expanduser('~/bells/'); rows = list(csv.DictReader(open(U + 'candidates.tsv', encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE))
# (not \b round the figures: an underscore before them is a letter to it, and the first form of the next line missed the identifier)
IP = re.compile(r'(?<!\d)\d{1,3}(?:\.\d{1,3}){3}(?!\d)'); masked = 0; out = ['collection\tyear\tN\tC\tid\tpage\ttitle\tasked\n']
for r in rows:
    if IP.search(r['id']) or IP.search(r['title']): masked += 1; r = dict(r, id=IP.sub('(a network address)', r['id']), title=IP.sub('(a network address)', r['title']))
    out.append('\t'.join(r[k] for k in ('collection', 'year', 'N', 'C', 'id', 'page', 'title', 'asked')) + '\n')
t = ''.join(out); assert not IP.search(t); p = U + 'candidates-list.tsv'
if not (os.path.exists(p) and open(p, encoding='utf-8').read() == t): open(p, 'w', encoding='utf-8').write(t)
print('candidates-list.tsv: %d rows; %d with a network address in the name, masked' % (len(rows), masked))
