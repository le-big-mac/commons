"""The "Given" stretches of the 58 final texts, by a wider pattern than given.py's:
 (a) an italic stretch that begins *Given / *GIVEN (bold inside it is passed over, the stretch ends at the first single star);
 (b) a bold **Given…** / **GIVEN…** that opens a paragraph or a list: the paragraph and the list lines after it up to the next heading or bold-opened paragraph;
 (c) a line or list item with a plain 'Given:' / 'GIVEN:' outside italics.
Each stretch gets the head it stands under (the last bold before it in its paragraph, else the nearest earlier paragraph that opens with bold or '#').
Writes gv.json (role -> list of stretches with kind, head, text, position)."""
import re, json
from lib58 import *
P = paths()
def italic_end(s, i):
    # s[i] is the opening single star; return index after the closing single star
    j = i + 1
    while j < len(s):
        if s.startswith('**', j): j += 2; continue
        if s[j] == '*': return j + 1
        j += 1
    return len(s)
def head_of(paras, k, upto):
    hd = re.findall(r'\*\*([^*]{2,160}?)\*\*', paras[k][:upto])
    if hd: return hd[-1].strip()
    for kk in range(k - 1, -1, -1):
        q = paras[kk].lstrip()
        m = re.match(r'\*\*([^*]{2,200}?)\*\*', q) or re.match(r'#+\s*(.{2,200})', q)
        if m: return '[above] ' + m.group(1).strip()
    return '(none)'
out = {}
for r, p in P.items():
    t = raw(p); paras = re.split(r'\n\s*\n', t); S = []; pos = 0
    offs = []; o = 0
    for q in paras:
        i = t.find(q, o); offs.append(i); o = i + len(q)
    k = 0
    while k < len(paras):
        q = paras[k]
        # (b)
        mb = re.match(r'\s*(?:[-*] )?\*\*(Given|GIVEN)\b', q)
        if mb:
            j = k + 1; block = [q]
            while j < len(paras) and (paras[j].lstrip().startswith(('- ', '* ', '  ', '1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.')) and not re.match(r'\s*\*\*[A-Z]', paras[j])): block.append(paras[j]); j += 1
            S.append({'kind': 'list', 'head': "the text's own list of what it is given", 'text': norm('\n'.join(block)), 'pos': offs[k]})
            k = j; continue
        for m in re.finditer(r'(?<!\*)\*(?!\*)\s?(Given|GIVEN)\b', q):
            e = italic_end(q, m.start()); S.append({'kind': 'italic', 'head': head_of(paras, k, m.start()), 'text': norm(q[m.start():e]), 'pos': offs[k] + m.start(), 'rest': norm(q[e:])[:1500]})
        for m in re.finditer(r'(?m)^(?:\s*[-*] |\s*\d+\. |\s*)(?:\*\*[^*\n]{2,160}\*\*[.:]? )?(Given|GIVEN):? ', q):
            if not mb: S.append({'kind': 'plain', 'head': head_of(paras, k, m.end()), 'text': norm(q[m.start():]), 'pos': offs[k] + m.start()})
        k += 1
    out[r] = S
json.dump(out, open('gv.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
for r in out:
    c = {}
    for s in out[r]: c[s['kind']] = c.get(s['kind'], 0) + 1
    print(r, len(out[r]), c, 'chars in list:', sum(len(s['text']) for s in out[r] if s['kind'] == 'list'))
