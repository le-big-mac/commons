import re
B = '/home/agent3/lean/lift-check/even/below/'
E = re.sub(r'\s+', ' ', open(B + 'e/result.final.md', encoding='utf-8').read())
for q in ['without the transferred lemma', "T200's theorem in its form", 'transferred lemma']:
    for m in re.finditer(re.escape(q), E):
        print('[%s at %d] …%s…\n' % (q, m.start(), E[max(0, m.start() - 500):m.end() + 400]))
