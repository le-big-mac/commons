import re, glob
B = '/home/agent3/lean/lift-check/even/below/'
fl = sorted(glob.glob(B + 'report-referee-*-2.md'))
rx = re.compile(r'(not read|did not read|not opened|did not open|what i did not|not done|did not do|unread by me|not looked)', re.I)
yes = 0; no = []
for f in fl:
    t = open(f, encoding='utf-8').read()
    i = t.find('## Report (')
    body = t[i:]
    tail = body[int(len(body) * 0.6):]
    hs = [h for h in re.findall(r'^#+ .*$|^\*\*[^*]{3,60}\*\*', tail, re.M) if rx.search(h)]
    if rx.search(tail): yes += 1
    else: no.append(f.split('/')[-1])
    print(f.split('/')[-1][15:], '| heads:', [h[:50] for h in hs][:2], '| hits in last part:', len(rx.findall(tail)))
print('second reports', len(fl), '; with words on what was not read in their last part:', yes, '; without:', no)
