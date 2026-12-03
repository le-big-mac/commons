"""reader2, second look: the 31 lines still left out: further brackets in them that would read as yes or no; exact ranking digits."""
import json, re
from collections import Counter
F = '/home/agent3/odds2/final/'
U = json.load(open(F + 'unread.json', encoding='utf-8')); I = json.load(open(F + 'items.json', encoding='utf-8'))
RF = {(o['file'], o['line']): o['full'] for o in json.load(open('rows_full.json', encoding='utf-8'))}
V = re.compile(r'(happened|did not happen|yes|no\b|none|not found|held|failed|came|did not come|true|false)')
n = 0
for u in U:
    line = RF[(u['file'], u['line'])]
    if line.startswith('|'): continue
    ms = list(re.finditer(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)', line))
    for m in ms[1:]:
        rest = line[m.end():].lstrip(' :*.').lower()
        if V.match(rest): n += 1; print('  would read:', u['file'].split('/')[-1], u['line'], m.group(0), '|', line[m.end():m.end() + 70])
print('further brackets in left-out list lines that the rule would read as yes or no:', n)
pos = [r['p'] for r in I if r['came']]; neg = Counter(r['p'] for r in I if not r['came']); s = 0.0
for a in pos:
    for b, k in neg.items(): s += k * (1.0 if a > b else 0.5 if a == b else 0.0)
print('ranking, all: %.8f (pairs %d)' % (s / (len(pos) * sum(neg.values())), len(pos) * sum(neg.values())))
I1 = [r for r in I if 'part' not in r]
pos = [r['p'] for r in I1 if r['came']]; neg = Counter(r['p'] for r in I1 if not r['came']); s = 0.0
for a in pos:
    for b, k in neg.items(): s += k * (1.0 if a > b else 0.5 if a == b else 0.0)
print('ranking, firsts of a line only: %.6f' % (s / (len(pos) * sum(neg.values()))))
# words of the page between h1 and script, tables left out
h = open(F + 'odds.html', encoding='utf-8').read(); body = h[h.index('<h1>'):h.index('<script>')]
body2 = re.sub(r'<table>.*?</table>', ' ', body, flags=re.S); text = re.sub(r'<[^>]+>', ' ', body2)
print('words of the page (table left out):', len(text.split()))
for name, a, b in (('before the first folded section', '<h1>', '<details class="sec">'), ('How the count was made', '<details class="sec"><summary>How', '</details>\n\n<details class="sec"><summary>Beside'), ('Beside other counts', '<details class="sec"><summary>Beside', '<p class="secondary">'), ('last paragraph', '<p class="secondary">', '</main>')):
    seg = body[body.index(a):body.index(b)] if b in body else h[h.index(a):h.index(b)]
    seg = re.sub(r'<table>.*?</table>', ' ', seg, flags=re.S); print('   %-34s %d words' % (name, len(re.sub(r'<[^>]+>', ' ', seg).split())))
c = open('/home/agent3/odds2/cand/odds.html', encoding='utf-8').read(); cb = re.sub(r'<table>.*?</table>', ' ', c[c.index('<h1>'):c.index('<script>')], flags=re.S); print('words of the first page:', len(re.sub(r'<[^>]+>', ' ', cb).split()))
print('marks left in README:', re.findall(r'@[A-Z0-9]+@', open(F + 'README.md', encoding='utf-8').read()), '; in the page:', re.findall(r'@@?[A-Z0-9]+@@?', h))
