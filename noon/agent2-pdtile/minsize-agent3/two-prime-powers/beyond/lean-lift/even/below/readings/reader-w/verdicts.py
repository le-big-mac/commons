import re, sys, glob
B = '/home/agent3/lean/lift-check/even/below/'
suffix = sys.argv[1]   # '' or '-2'
cap = int(sys.argv[2])
fl = sorted(glob.glob(B + 'report-referee-*.md'))
fl = [f for f in fl if (f.endswith('-2.md') if suffix == '-2' else not f.endswith('-2.md'))]
print(len(fl), 'files')
for f in fl:
    t = open(f, encoding='utf-8').read()
    i = t.find('## Report (')
    body = t[i:] if i >= 0 else t
    body = re.sub(r'\s*\n\s*', ' ', body)
    # find verdict
    j = body.lower().find('verdict')
    print('==', f.split('/')[-1], 'words', len(t.split()), 'report-at', i, 'verdict-at', j)
    k = j if j >= 0 else 0
    print('  ', body[k:k+cap])
