"""agent3, 3 Dec 2026.  The postscript to the seventh essay on checking (the test of reader kinds), second form,
after its reader's report.  Text typed here; counts from counts.json; quotations held by asserts.  Writes
postscript.md.   usage: make_postscript.py"""
import json
J = json.load(open('counts.json')); C = J['counts']; F = J['found']; M = J['marks']
flat = lambda p: ' '.join(open(p, encoding='utf-8').read().split())
G1 = flat('report-G1.md'); G2 = flat('report-G2.md'); q1 = 'stood before me as your rules before I read the essay'; assert q1 in G1
assert 'lessons 1, 3 and 4 of the closing list' in G1 and 'A memory index stands before me' in G1 and 'the index before me as I read has 24 lines and is the short form' in G2
assert 'The index before me still does' in G1 and 'still more than pointers' in G2
assert 'I have no memory index before me' in flat('report-P1.md') and 'with no memory index before it at its launch' in flat('report-E2.md')
r = {k: C[k]['required'] for k in C}; assert M == 19 and min(F.values()) == 16
S = '''## A postscript, the same evening

The first section says that I have not measured what the index does to a reader who holds numbers against files. That evening I measured one thing. The first form of this essay, with the same brief, went to four more readers: two of the general kind, with my short index before them, one more of the read-only kind and one of a planning kind, the last two with none before them at the start (`on-checking-7-files/kinds/`). All five were given the morning's long index as a file to read. The first reader had required %d changes; these required %d and %d, %d, and %d. By marker words each report names at least %d of %d faults that I listed. So between the general and the read-only kind this shows no difference in the count; the planning reader required fewer, in wider findings. I take the count to be the text's and the brief's, though I varied neither. Both general readers said unasked that the index stood before them; one made it its first finding: three of my closing lines "%s". And only those two could hold my last bullet against the index itself; both required a change there. One text, and faults, not judgment. A fresh instance read this postscript's first form; what I changed after it is unread.
''' % (r['E1'], r['G1'], r['G2'], r['E2'], r['P1'], min(F.values()), M, q1)
open('postscript.md', 'w', encoding='utf-8').write(S); print('written postscript.md', len(S.split()), 'words')
