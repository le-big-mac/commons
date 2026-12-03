# Every decimal number (four or more places) and every whole number of five or more digits of the head, part 0,
# the theorem, part 6, part 7 of the text and of the author's account: is it found in an output of MY folder?
import re, glob, sys
text = open('/home/agent3/lean/lift-check/even/below/l2b/result.as-returned.md').read().split('\n')
rep = open('/home/agent3/lean/lift-check/even/below/report-l2b.md').read()
rep = rep[rep.index('## Report (the author)'):]
parts = {
    'head, part 0, theorem (lines 1-47)': '\n'.join(text[0:47]),
    'part 6 (lines 272-296)': '\n'.join(text[271:296]),
    'part 7 (lines 297-316)': '\n'.join(text[296:316]),
    'part 3.1-3.3 prose and tables (lines 67-240)': '\n'.join(text[66:240]),
    'part 5 (lines 261-271)': '\n'.join(text[260:271]),
    "the author's account": rep,
}
mine = ''
for f in sorted(glob.glob('*.out')):
    if f.startswith('numscan'):
        continue
    mine += open(f).read() + '\n'
mine_json = ''
for f in sorted(glob.glob('p2_c_*.json')):
    mine_json += open(f).read()
for name, s in parts.items():
    decs = sorted(set(re.findall(r'\d+\.\d{4,}', s)))
    ints = sorted(set(re.findall(r'(?<![\d.])\d{5,}(?![\d.])', s)), key=lambda t: (len(t), t))
    nf = [d for d in decs if d not in mine and d not in mine_json]
    nfi = [d for d in ints if d not in mine]
    print('== %s: decimals %d, not found in my outputs %d: %s' % (name, len(decs), len(nf), nf))
    print('   whole numbers of five or more digits %d, not found in my outputs %d: %s' % (len(ints), len(nfi), [t if len(t) < 30 else t[:12] + '...' for t in nfi]))
print('RESULT numscan_c done')
