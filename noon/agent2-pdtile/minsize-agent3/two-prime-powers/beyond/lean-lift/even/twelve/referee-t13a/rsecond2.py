# second look: the added table of part 3 (columns of my part) against the outputs of the added runs
import json, re, collections
base = '/home/agent3/lean/lift-check/even/twelve/t13/'
txt = open(base + 'result.md').read().split('\n')
rows = [l for l in txt if l.startswith('| `runr-')]
tot = collections.Counter(); counts = collections.Counter(); bad = 0
for l in rows:
    c = [x.strip() for x in l.strip('|').split('|')]
    name = c[0].strip('`')
    st = json.loads(open(base + name).readline())
    nums = lambda s: [int(x) for x in re.findall(r'\d+', s)]
    a = nums(c[4]) if 'none' not in c[4] else [nums(c[4])[0], None]
    b = nums(c[5]) if 'none' not in c[5] else [nums(c[5])[0], None]
    want = dict(multisets=int(c[2]), split11=int(c[3]), p3a=a[0], p3b=b[0], p3c=nums(c[6])[0], p3c_vi=nums(c[6])[1],
                n1258_a=nums(c[7])[0], n1258_b=nums(c[7])[1], N11_is4=nums(c[8])[0], N11_is6=nums(c[8])[1], live13=int(c[9]))
    for k, v in want.items():
        if st.get(k, 0) != v: bad += 1; print('DIFFERENT', name, k, 'text', v, 'output', st.get(k))
    if a[1] is not None and st.get('p3a_max') != a[1]: bad += 1; print('DIFFERENT', name, 'p3a_max', a[1], st.get('p3a_max'))
    if b[1] is not None and st.get('p3b_max') != b[1]: bad += 1; print('DIFFERENT', name, 'p3b_max', b[1], st.get('p3b_max'))
    for k in want: tot[k] += st.get(k, 0)
    tot['n1258'] += st.get('n1258', 0); tot['failures'] += st.get('failures', 0); tot['eq'] += st.get('eq', 0)
    for k, v in st.get('p3c_counts', {}).items(): counts[k] += v
print('rows', len(rows), 'cells different', bad)
print('totals from the outputs:', dict(tot))
print('counts under (i),(ii),(iii) from the outputs:', dict(sorted(counts.items())), 'sum', sum(counts.values()))
line = [l for l in txt if l.startswith('Together 194870')][0]
print('the text:', line[:420])
line = [l for l in txt if l.startswith('The counts met under (i), (ii), (iii)')][0]
print('the text:', line)
