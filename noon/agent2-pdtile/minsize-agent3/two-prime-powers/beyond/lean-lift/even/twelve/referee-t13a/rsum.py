# sums over my final runs, read from their output files
import ast, glob, collections
tot = collections.Counter(); per = {}
for f in sorted(glob.glob('run-*.out')):
    if 'search' in f: continue
    st = None; fl = None; kind = None; secs = None
    for l in open(f):
        if l.startswith('stat:'): st = ast.literal_eval(l[5:].strip())
        if l.startswith('FAILURES:'): fl = ast.literal_eval(l[9:].strip())
        if l.startswith('kind'): kind = l.strip()
    per[f] = (kind, st.get('multisets'), st.get('main'), fl)
    for k, v in st.items(): tot[k] += v
    tot['failures of the text'] += sum(v for k, v in fl.items() if not k.startswith('REFEREE extra'))
    tot['failures of my own extras'] += sum(v for k, v in fl.items() if k.startswith('REFEREE extra'))
for f, v in per.items(): print(f, v)
keys = ['multisets', 'main', 'heavy5', 'heavy7', 'heavy7 main, u1 T u2 T', 'heavy7 main, u1 T u2 S', 'heavy7 main, u1 S u2 T', 'heavy7 main, u1 S u2 S',
        'Y nonempty', 'Y5=8', 'Y7=4', 'Y7=6', 'four conditions', '(i)-(vi)', 'exactly 1260', '(i)-(v) not (vi)', '(i),(ii),(iii)', 'exactly 1258',
        '11 with (3,1..1)', '13 live', 'D2 pairs', 'D2 pairs nonempty', 'failures of the text', 'failures of my own extras']
for k in keys: print(k, ':', tot[k])
print('other splits:', sum(v for k, v in tot.items() if k.startswith('split') and k != 'split (11, 1, 1)'), {k: v for k, v in tot.items() if k.startswith('split')})
print('exactly 1256:', sum(v for k, v in tot.items() if k.startswith('exactly 1256')))
t12 = collections.Counter()
for f in sorted(glob.glob('run12-*.out')):
    for l in open(f):
        if l.startswith('stat:'):
            st = ast.literal_eval(l[5:].strip())
            for k, v in st.items(): t12[k] += v
            print(f, st.get('twelve'), st.get('seven'))
        if l.startswith('FAILURES:'): print('   ', l.strip())
print('twelve/seven totals:', dict(t12))
for f in sorted(glob.glob('run-search-*.out')):
    print(f, open(f).readline().strip())
