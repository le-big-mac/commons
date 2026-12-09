"""windows.py [ID ...] -- the hits and near hits again, for reading: a block of up to 300 words whole; of a longer block only the
stretches within 60 words of a star word that also hold a word of measure (several stretches joined where they overlap).  Each is headed
by the text, its year, the block's number and how many words the block has."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import corpus, finder
want = set(sys.argv[1:]); n = w = 0
for b in corpus.books():
    if want and b['id'] not in want: continue
    bl = finder.blocks(finder.D + b['id'] + '.xml'); star, hit, near = finder.hits(bl)
    for i in sorted(hit + near):
        words = bl[i].split(); n += 1
        if len(words) <= 300: out = [' '.join(words)]
        else:
            idx = [k for k, x in enumerate(words) if finder.STAR.search(' '.join(words[max(0, k - 1):k + 2]).lower()) and finder.STAR.search((words[k] + ' ' + (words[k + 1] if k + 1 < len(words) else '')).lower())]
            spans = []
            for k in idx:
                a, z = max(0, k - 60), min(len(words), k + 61)
                if not finder.MEAS.search(' '.join(words[a:z]).lower()): continue
                if spans and a <= spans[-1][1]: spans[-1][1] = max(spans[-1][1], z)
                else: spans.append([a, z])
            out = ['[words %d to %d] ' % (a, z) + ' '.join(words[a:z]) for a, z in spans] or ['[no stretch with a star word and a measure within 60 words; first 120 words] ' + ' '.join(words[:120])]
        w += sum(len(x.split()) for x in out)
        print('== %s %s (%s) block %d, %d words%s' % (b['id'], b['date'], b['author'][:30], i, len(words), '' if i in hit else ', NEAR HIT'))
        for x in out: print(x)
        print()
print('WINDOWS: %d blocks, %d words shown' % (n, w))
