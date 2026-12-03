# checktext.py : every decimal number with three or more places, and every integer of six or more digits, in plan-tail.md:
# is it printed in an output file of this folder (or in one of the texts named)?  Lists those that are not.
import re, glob
txt = open('plan-tail.md', encoding='utf-8').read()
outs = ''
for f in sorted(glob.glob('*.out') + glob.glob('*.tsv')):
    outs += open(f, encoding='utf-8', errors='replace').read() + '\n'
src = ''
for f in ('../r/result.final.md', '../t26/result.as-returned.md', '../sb/result.as-returned.md', '../sa/result.as-returned.md',
          '../plan/plan-below.md', '../brief-plan-tail.md'):
    src += open(f, encoding='utf-8').read() + '\n'
toks = sorted(set(re.findall(r'\d+\.\d{3,}', txt)) | set(re.findall(r'(?<![\d.])\d{6,}(?![\d.])', txt)))
miss = []
for t in toks:
    if t in outs:
        continue
    # a number printed with more places counts if the text's number is its rounding or its beginning
    if '.' in t and re.search(re.escape(t[:-1]) + r'\d', outs) and len(t.split('.')[1]) >= 4:
        m = re.findall(re.escape(t[:-1]) + r'\d+', outs)
        if any(abs(float(x) - float(t)) < 0.6 * 10 ** (-len(t.split('.')[1])) for x in m):
            continue
    where = 'in a named text' if t in src else 'NOT FOUND'
    miss.append((t, where))
print('%d numbers looked up; not in an output file of this folder:' % len(toks))
for t, w in miss:
    i = txt.index(t)
    print('  %s  [%s]  ...%s...' % (t, w, txt[max(0, i - 60):i + len(t) + 30].replace('\n', ' ')))
