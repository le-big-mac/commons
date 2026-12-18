"""patch-rings-46c.py [write] : the piece's write-up after the search for superlatives (late on 17 December 2026; for the eleventh change).
patch-rings-46b.py brought the fold to say that there are filled networks of 14 points and that the Coxeter graph is the smallest
found "that looks the same from every point".  I then searched the built page and the write-up for "smallest" and the like and read
every hit against the new fact.  The page: nothing else.  The write-up (stops.src.md): "The Coxeter graph. A finite example, and the
smallest of its kind (see the census below)" names no kind where it stands; and the paragraph on 84 said nothing of 14 vertices.
  stops.src.md                    "the smallest with all points alike (see the census below)"; one sentence more in the paragraph on 84
  suzuki-writeup-paragraph.txt    the same sentence
  make-numbers.py                 the sentence's count held against the checker's report and my print-out
  publish-crosses.py              this patch
The paper says "the smallest cubic vertex-transitive graph ... with this property" and is not touched.
All patterns are asserted first; files are written at the end, and only with "write"."""
import re, sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:90])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
rd = lambda f: open(f, encoding='utf-8').read(); K = D + 'alike/cayley3/'
m14 = re.search(r'There are (\d+) different filled networks of 14 points, all in one piece', rd(K + 'reader/check-B-ninth-report.md')); g14 = re.search(r'they are at least (\d+) different networks, (\d+) of them in one piece', rd(K + 'suzuki/fourteen.out'))
assert m14 and g14 and m14.group(1) == g14.group(1) == g14.group(2); F14 = m14.group(1)
old = "the Coxeter graph itself has such a packing on 28 vertices, and it is not a Cayley graph."
new = (old + " Nor is 28 the least number of vertices of a graph of degree 3 with such a packing: there are %s on 14 vertices, none of them with all points alike "
       "(`alike/cayley3/suzuki/fourteen.py` goes through every way of making one; the count up to isomorphism is that of the copy of the AI told of in the next sentence, by a program of its own)." % F14)
patch('suzuki-writeup-paragraph.txt', [(old, new)])
patch('stops.src.md', [(old, new), ("**The Coxeter graph.** A finite example, and the smallest of its kind (see the census below).", "**The Coxeter graph.** A finite example, and the smallest with all points alike (see the census below).")])
JD = "json.dump({'N': N, 'T': {}}, open(D + 'numbers.json', 'w', encoding='utf-8'), indent=1); print(N)"
L = ("# 17 December 2026, late (patch-rings-46c.py): the write-up's sentence on 14 vertices has its count typed: held here\n"
     "assert ('there are %s on 14 vertices, none of them with all points alike' % N['F14N']) in st46_ and 'A finite example, and the smallest with all points alike (see the census below).' in st46_ and 'the smallest of its kind' not in st46_\n")
patch('make-numbers.py', [(JD, L + JD)])
patch('publish-crosses.py', [("'patch-rings-46b.py',", "'patch-rings-46b.py', 'patch-rings-46c.py',")])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-36s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
