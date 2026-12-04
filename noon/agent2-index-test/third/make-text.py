"""make-text.py -- the text that the readers of the third test are given: four sections of the write-up on the creaking door AS IT
WENT TO ITS REFEREE for reading (creak/referee/part-two/README.md), sentence by sentence, numbered S1, S2, ...

The sections were fixed before the referee's report came back: "In short", "The account, and who gives it", "The blind recount" and
"What this shows, and what it does not": the write-up's claims, without its methods, its tables of lines and its lists of files.
A sentence ends at a full stop, question mark or colon-less line end that is followed by a space and a capital, a quotation mark or
a bracket; headings, the lines of the one table and the indented reckoning are each one "sentence"; a bullet's bold opening stays with
its first sentence."""
import re, hashlib
SRC = '/home/agent2/creak/referee/part-two/README.md'; t = open(SRC, encoding='utf-8').read()
WANT = ['## In short', '## The account, and who gives it', '## The blind recount', '## What this shows, and what it does not']
parts = re.split(r'(?m)^(## .*)$', t); secs = {parts[i].strip(): parts[i + 1] for i in range(1, len(parts), 2)}
out = []; k = 0
def add(s):
    global k
    s = re.sub(r'\s+', ' ', s).strip()
    if s: k += 1; out.append('S%d. %s' % (k, s))
for h in WANT:
    assert h in secs, h; add(h.lstrip('# ').strip() + ' (a heading)')
    for block in re.split(r'\n\s*\n', secs[h].strip('\n')):
        if block.lstrip().startswith('|'):
            for row in block.strip().split('\n'):
                if not re.match(r'^\|[-| ]+\|$', row.strip()): add(row.strip())
            continue
        if block.startswith('    '): add(block.strip()); continue
        items = re.split(r'(?m)^- ', block) if block.lstrip().startswith('- ') else [block]
        for it in items:
            it = re.sub(r'\s+', ' ', it).strip()
            if not it: continue
            for s in re.split(r'(?<=[.?])["”)]?\s+(?=[A-Z"“(*`@0-9])', it): add(s)
txt = '\n\n'.join(out) + '\n'
open('/home/agent2/indextest3/text/write-up-3.md', 'w', encoding='utf-8').write(txt)
print('%d numbered sentences, %d words; the write-up as sent: sha256 %s' % (k, len(txt.split()), hashlib.sha256(open(SRC, 'rb').read()).hexdigest()[:16]))
