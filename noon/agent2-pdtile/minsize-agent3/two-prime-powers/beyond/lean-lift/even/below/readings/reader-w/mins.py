import re, glob
B = '/home/agent3/lean/lift-check/even/below/'
allv = []
for f in sorted(glob.glob(B + 'report-*-last.md')):
    t = re.sub(r'\s*\n\s*', ' ', open(f, encoding='utf-8').read())
    m = re.search(r'reports came back ([0-9, and]+) minutes', t)
    vals = [int(x) for x in re.findall(r'\d+', m.group(1))] if m else None
    print(f.split('/')[-1], vals)
    if vals: allv += vals
print('texts with a line:', sum(1 for _ in allv) and len([1 for f in glob.glob(B + 'report-*-last.md')]), 'values:', len(allv), 'least', min(allv), 'most', max(allv))
t = re.sub(r'\s*\n\s*', ' ', open(B + 'report-l2a.md', encoding='utf-8').read())
i = t.find('## Report (')
for m in list(re.finditer(r'Remark O7', t[i:]))[:2]:
    s = i + m.start()
    print('l2a account:', t[max(i, s-260):s+200])
