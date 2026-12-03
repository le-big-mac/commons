import re, sys, glob
B = '/home/agent3/lean/lift-check/even/below/'
subj = re.compile(r"(your brief|the brief|brief's|my brief|coordinator|your message|the message|message's|\blead\b|lead's|your board|the board|your sheet)", re.I)
bad = re.compile(r"(\bslip|untrue|does not hold|do not hold|is wrong|was wrong|are wrong|wrong\b|mistake|\berror|not so\b|\bfalse\b|misquot|short by|off by|contradict|not true|did not hold|fails\b|failed\b|is short|was short|not there|stands nowhere|not found)", re.I)
fl = sorted(glob.glob(B + 'report-*.md'))
which = sys.argv[1]
n = 0
for f in fl:
    name = f.split('/')[-1]
    isref = name.startswith('report-referee')
    if which == 'ref1' and not (isref and not name.endswith('-2.md')): continue
    if which == 'ref2' and not (isref and name.endswith('-2.md')): continue
    if which == 'auth' and isref: continue
    t = open(f, encoding='utf-8').read()
    i = t.find('## Report (')
    if i < 0: i = 0
    body = re.sub(r'\s*\n\s*', ' ', t[i:])
    sents = re.split(r'(?<=[.;:])\s+(?=[A-Z"(*\-])', body)
    out = []
    for s in sents:
        if subj.search(s) and bad.search(s):
            out.append(s[:int(sys.argv[2])])
    if out:
        print('==', name, len(out))
        for s in out[:int(sys.argv[3])]:
            print('   -', s)
