"""make-points.py -- points.html, the folded parts under the page's working parts, made from folds.src.md (the findings in plain words for a visitor)
with every figure filled in from numbers.json, so that no figure is typed twice.  Also writes points-words.json: what the page test looks for."""
import html, json, re
U = '/home/agent2/crosses-dims/'; P = U + 'page/'
J = json.load(open(U + 'numbers.json', encoding='utf-8')); N = J['N']; R = re.sub(r'(?s)<!--.*?-->', '', open(P + 'folds.src.md', encoding='utf-8').read()); R = re.sub(r'@@TABLE:(\w+)@@', lambda m: J['T'][m.group(1)], R)
keys = set(re.findall(r'@@N:(\w+)@@', R)); assert keys <= set(N), sorted(keys - set(N))
for k in keys: R = R.replace('@@N:%s@@' % k, N[k])
assert R.count('@@FIGURE:coxeter@@') == 1; R = R.replace('@@FIGURE:coxeter@@', 'FIGURECOXETER')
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
ORDER = ('f-rules', 'f-proof', 'f-bars', 'f-other', 'f-yonder', 'f-checked', 'f-print', 'f-not', 'f-files'); assert set(secs) == set(ORDER), sorted(set(secs) ^ set(ORDER))
# the picture of the Coxeter graph for the fold on other networks, from coxeter.svg.json (made by coxeter-picture.py): the joinings as lines,
# the points as rings; a point with a centre over it carries the number of the centre's layer; every point has its words for a reader that cannot see
cx = json.load(open(P + 'coxeter.svg.json', encoding='utf-8')); VV = cx['vertices']; EE = cx['edges']; SZ = 330; MID = SZ / 2.0
RAD = 150 / max((v['x'] ** 2 + v['y'] ** 2) ** .5 for v in VV); XY = [(MID + RAD * v['x'], MID + RAD * v['y']) for v in VV]; LAYER = {'A': '1', 'H': '2', 'B': '3', 'O': ''}
cnt = {c: sum(1 for v in VV if v['cls'] == c) for c in 'ABHO'}; assert len(VV) == 28 and len(EE) == 42
def point(i, v):
    x, y = XY[i]; c = v['cls']; nm = html.escape(v['name'], quote=True)
    if c == 'O': return '<g data-v="%d" data-cls="O" data-name="%s"><title>the pair %s: no centre over it</title><circle class="o" cx="%.1f" cy="%.1f" r="6"/></g>' % (i, nm, nm, x, y)
    return '<g data-v="%d" data-cls="%s" data-name="%s"><title>the pair %s: a centre in layer %s</title><circle class="c" cx="%.1f" cy="%.1f" r="9.5"/><text x="%.1f" y="%.1f">%s</text></g>' % (i, c, nm, nm, LAYER[c], x, y, x, y + 4, LAYER[c])
FIG = ('<figure class="cox"><svg viewBox="0 0 %d %d" role="img" aria-label="The Coxeter graph: %d points, each joined to three others; %d carry the number 1, %d the number 2, %d the number 3, and %d carry none."><g class="e">' % (SZ, SZ, len(VV), cnt['A'], cnt['H'], cnt['B'], cnt['O'])
       + ''.join('<line data-a="%d" data-b="%d" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (a, b, XY[a][0], XY[a][1], XY[b][0], XY[b][1]) for a, b in EE)
       + '</g><g class="v">' + ''.join(point(i, v) for i, v in enumerate(VV)) + '</g></svg></figure>')
out = ['<h2 id="h-more">More, and how this was made</h2>']; first = {}
for fid in ORDER:
    body = md(secs[fid])
    if fid == 'f-other': assert body.count('<p>FIGURECOXETER</p>') == 1; body = body.replace('<p>FIGURECOXETER</p>', FIG)
    out.append('<details id="%s"><summary>%s</summary>\n%s\n</details>' % (fid, titles[fid].replace("'", '’'), body))
    m = re.search(r'<(?:p|li)>(.{30,90}?)[ .,;:]', re.sub(r'</?(?:b|i|code)>', '', body)); first[fid] = html.unescape(m.group(1))
open(P + 'points.html', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
json.dump(dict(folds=list(ORDER), first=first), open(P + 'points-words.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('points.html: %d characters, %d folds' % (len('\n'.join(out)), len(ORDER)))
