import re
p = 'part3.tpl'; t = open(p).read()
def setrx(name, rx):
    global t
    m = re.search(r'^@@' + re.escape(name) + r'@@.*$', t, flags=re.M); assert m, name
    t = t[:m.start()] + '@@' + name + '@@' + rx + t[m.end():]
setrx('t-exh15.out', r'^mode|complete rounds|vector triples|no assertion')
setrx('t-exh105-1.out', r'^mode|in round|count  fourteen as|no assertion')
setrx('t-rand-1.out', r'^mode|count  eighteen on|count  eighteen, |no assertion')
for k in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
    setrx('t-%s-1.out' % k, r'^hand|count  \(|count  eighteen (built|with)|count  eighteen, (at|between)|no assertion|a multiset')
setrx('t-tree-1.out', r'^mode|count  eighteen with a|count  eighteen, |equality met  III|largest met  (BAD|III): |no assertion|the largest')
old = "4. `hand864.py h1 | h2 | h3 | h4 1 …`, outputs `t-h1-1.out` to `t-h4-1.out`:"
new = "4. `hand864.py KIND 1 SECONDS` for the kinds h1 to h6, outputs `t-h1-1.out` to `t-h6-1.out`:"
assert t.count(old) == 1; t = t.replace(old, new)
old = "**The runs.** (Lines of the outputs chosen by program; the whole outputs are the files named.)"
new = "**The runs.** (A few lines of each output, chosen by program: the title, the numbers of multisets by kind, the last lines; the largest values are in the paragraph above; the whole outputs are the files named.)"
assert t.count(old) == 1; t = t.replace(old, new)
open(p, 'w').write(t); print('ok')
