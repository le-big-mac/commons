"""longread.py -- what windows.py hid: for every marked block of more than 300 words, EVERY stretch that holds a star word, whether or
not a word of measure stands near (in a table the word of measure is in the heading): the row of the table (rows end " // "), or, in
prose, the 45 words before and after.  Written after the checker found two rows of the Pole Star that windows.txt had not shown."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import corpus, finder
n = rows = 0
for b in corpus.books():
    bl = finder.blocks(finder.D + b['id'] + '.xml'); star, hit, near = finder.hits(bl)
    for i in sorted(hit + near):
        words = bl[i].split()
        if len(words) <= 300: continue
        n += 1; out = []
        if ' // ' in bl[i]:
            head = bl[i].split(' // ')[0]
            for r in bl[i].split(' // '):
                if finder.STAR.search(r.lower()): out.append('ROW: ' + r.strip())
            out = ['HEADING: ' + head.strip()[:400]] + out if out else out
        else:
            idx = [k for k in range(len(words)) if finder.STAR.search((words[k] + ' ' + (words[k + 1] if k + 1 < len(words) else '')).lower())]; spans = []
            for k in idx:
                a, z = max(0, k - 45), min(len(words), k + 46)
                if spans and a <= spans[-1][1]: spans[-1][1] = max(spans[-1][1], z)
                else: spans.append([a, z])
            out = ['[words %d to %d] ' % (a, z) + ' '.join(words[a:z]) for a, z in spans]
        rows += len(out)
        print('== %s %s (%s) block %d, %d words%s' % (b['id'], b['date'], b['author'][:30], i, len(words), '' if i in hit else ', NEAR HIT'))
        for x in out: print(x)
        print()
print('LONGREAD: %d blocks of more than 300 words; %d stretches shown' % (n, rows))
