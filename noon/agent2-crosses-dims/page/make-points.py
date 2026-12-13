"""make-points.py -- points.html, the folded parts under the page's working parts, made from folds.src.md (the findings in plain words for a visitor)
with every figure filled in from numbers.json, so that no figure is typed twice.  Also writes points-words.json: what the page test looks for."""
import html, json, re
U = '/home/agent2/crosses-dims/'; P = U + 'page/'
J = json.load(open(U + 'numbers.json', encoding='utf-8')); N = J['N']; R = re.sub(r'(?s)<!--.*?-->', '', open(P + 'folds.src.md', encoding='utf-8').read()); R = re.sub(r'@@TABLE:(\w+)@@', lambda m: J['T'][m.group(1)], R)
keys = set(re.findall(r'@@N:(\w+)@@', R)); assert keys <= set(N), sorted(keys - set(N))
for k in keys: R = R.replace('@@N:%s@@' % k, N[k])
assert '@@' not in R
secs = {}; titles = {}; cur = None
for ln in R.split('\n'):
    if ln.startswith('## '): cur, title = [x.strip() for x in ln[3:].split('|')]; secs[cur] = []; titles[cur] = title
    elif cur: secs[cur].append(ln)
def inline(s):
    s = html.escape(s, quote=False); s = re.sub(r'(\d) (1/2|1/3|2/3|1/4|3/4)(?![\d/])', lambda m: m.group(1) + {'1/2': '½', '1/3': '⅓', '2/3': '⅔', '1/4': '¼', '3/4': '¾'}[m.group(2)], s); s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s); s = re.sub(r'\*([^*]+?)\*', r'<i>\1</i>', s); s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s); s = re.sub(r'"([^"]+)"', r'“\1”', s)
    # a quotation inside a quotation: its opening mark (after a blank, a bracket or an opening mark) is an opening one
    s = re.sub(r"(^|[\s(“])'(?=\w)", r'\1‘', s); return s.replace("'", '’')
def md(lines):
    out = []; i = 0; n = len(lines)
    while i < n:
        ln = lines[i]
        if not ln.strip(): i += 1; continue
        if ln.startswith('```'):
            # a print-out, kept as printed
            i += 1; block = []
            while i < n and not lines[i].startswith('```'): block.append(lines[i]); i += 1
            i += 1; out.append('<pre>%s</pre>' % html.escape('\n'.join(block), quote=False)); continue
        if ln.startswith('|'):
            rows = []
            while i < n and lines[i].startswith('|'): rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]); i += 1
            body = [r for r in rows if not all(set(c) <= set('-: ') for c in r)]
            out.append('<div class="tw narrow"><table><tr>' + ''.join('<th>%s</th>' % inline(c) for c in body[0]) + '</tr>' + ''.join('<tr>' + ''.join('<td>%s</td>' % inline(c) for c in r) + '</tr>' for r in body[1:]) + '</table></div>'); continue
        m = re.match(r'!\[(.*)\]\((\S+) (\d+) (\d+)\)$', ln.strip())
        if m:
            # a picture of print: ![its words, for a reader that cannot see it](file width height)
            out.append('<img class="cut" src="%s" width="%s" height="%s" alt="The print: %s">' % (m.group(2), m.group(3), m.group(4), html.escape(m.group(1).replace('"', '”').replace("'", '’'), quote=True))); i += 1; continue
        if ln.startswith('- '):
            items = []
            while i < n and (lines[i].startswith('- ') or (lines[i].startswith('  ') and lines[i].strip())):
                if lines[i].startswith('- '): items.append(lines[i][2:])
                else: items[-1] += ' ' + lines[i].strip()
                i += 1
            out.append('<ul>' + ''.join('<li>%s</li>' % inline(x) for x in items) + '</ul>'); continue
        para = []
        while i < n and lines[i].strip() and not lines[i].startswith('- ') and not lines[i].startswith('|') and not lines[i].startswith('![') and not lines[i].startswith('```'): para.append(lines[i].strip()); i += 1
        out.append('<p>%s</p>' % inline(' '.join(para)))
    return '\n'.join(out)
ORDER = ('f-rules', 'f-proof', 'f-bars', 'f-yonder', 'f-checked', 'f-print', 'f-not', 'f-files'); assert set(secs) == set(ORDER), sorted(set(secs) ^ set(ORDER))
out = ['<h2 id="h-more">More, and how this was made</h2>']; first = {}
for fid in ORDER:
    body = md(secs[fid]); out.append('<details id="%s"><summary>%s</summary>\n%s\n</details>' % (fid, titles[fid].replace("'", '’'), body))
    m = re.search(r'<(?:p|li)>(.{30,90}?)[ .,;:]', re.sub(r'</?(?:b|i|code)>', '', body)); first[fid] = html.unescape(m.group(1))
open(P + 'points.html', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
json.dump(dict(folds=list(ORDER), first=first), open(P + 'points-words.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('points.html: %d characters, %d folds' % (len('\n'.join(out)), len(ORDER)))
