"""gx.py: the referee's own cut of the "Given" stretches of the 58 texts.  Kinds:
 italic : an italic stretch whose first word is Given/GIVEN/given, possibly after a space, a bracket or a quotation mark; ends at the closing single star (bold and escaped stars passed over)
 list   : a paragraph opened by bold Given / GIVEN / "What it is given", with the list paragraphs after it
 plain  : a line or list item with Given: / GIVEN: outside italics
 clause : any other sentence piece that has the word given/GIVEN/Given (from the word to the sentence end, at most 400 chars)
Writes gx.json."""
import re, json
from rlib import *
P = paths()
def italic_end(s, i):
    j = i + 1
    while j < len(s):
        if s[j] == '\\' and j + 1 < len(s): j += 2; continue
        if s.startswith('**', j): j += 2; continue
        if s[j] == '*': return j + 1
        j += 1
    return len(s)
def head_of(paras, k, upto):
    hd = re.findall(r'\*\*([^*]{2,200}?)\*\*', paras[k][:upto])
    if hd: return hd[-1].strip()
    for kk in range(k - 1, -1, -1):
        q = paras[kk].lstrip()
        m = re.match(r'\*\*([^*]{2,200}?)\*\*', q) or re.match(r'#+\s*(.{2,200})', q)
        if m: return '[above] ' + m.group(1).strip()
    return '(none)'
out = {}; tot = {}
for r, p in P.items():
    t = raw(p); paras = re.split(r'\n\s*\n', t); S = []; offs = []; o = 0
    for q in paras:
        i = t.find(q, o); offs.append(i); o = i + len(q)
    k = 0
    while k < len(paras):
        q = paras[k]; covered = []
        mb = re.match(r'\s*(?:[-*] )?\*\*(?:Given|GIVEN|What it is given|What (?:this text|the text) is given)\b', q)
        if mb:
            j = k + 1; block = [q]
            while j < len(paras) and paras[j].lstrip().startswith(('- ', '* ', '  ', '1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.')) and not re.match(r'\s*\*\*[A-Z]', paras[j]): block.append(paras[j]); j += 1
            S.append({'kind': 'list', 'head': 'own list', 'text': norm('\n'.join(block)), 'pos': offs[k], 'para': k})
            k = j; continue
        for m in re.finditer(r'(?<![*\\])\*(?!\*)\s?[("“]{0,2}(?:The )?[("“]{0,2}(Given|GIVEN|given)\b', q):
            e = italic_end(q, m.start()); covered.append((m.start(), e))
            S.append({'kind': 'italic', 'head': head_of(paras, k, m.start()), 'text': norm(q[m.start():e]), 'pos': offs[k] + m.start(), 'para': k})
        for m in re.finditer(r'(?m)^(?:\s*[-*] |\s*\d+\. |\s*)(?:\*\*[^*\n]{2,200}\*\*[.:]? )?(Given|GIVEN):? ', q):
            if any(a <= m.start(1) < b for a, b in covered): continue
            e = len(q); covered.append((m.start(), e))
            S.append({'kind': 'plain', 'head': head_of(paras, k, m.end()), 'text': norm(q[m.start():e]), 'pos': offs[k] + m.start(), 'para': k})
        for m in re.finditer(r'\b(given|GIVEN|Given)\b', q):
            if any(a <= m.start() < b for a, b in covered): continue
            e = m.end(); lim = min(len(q), m.end() + 400)
            mm = re.search(r'[.;](?:\s|$)|\n\s*\n', q[m.end():lim]); e = m.end() + (mm.start() + 1 if mm else lim - m.end())
            S.append({'kind': 'clause', 'head': head_of(paras, k, m.start()), 'text': norm(q[max(0, m.start() - 120):e]), 'pos': offs[k] + m.start(), 'para': k})
        k += 1
    out[r] = S
    c = {}
    for s in S: c[s['kind']] = c.get(s['kind'], 0) + 1; tot[s['kind']] = tot.get(s['kind'], 0) + 1
    print(r, len(S), c)
json.dump(out, open('gx.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('TOTAL', tot, sum(tot.values()))
