"""make-points.py -- points.html, the folds under the page's working parts, made from the write-up itself (README.md, whose figures are
filled in by program) and from the page's figures, so that no figure or sentence is typed twice.  A fold is one section of the write-up
turned into plain HTML; one more fold is the whole list of places.  Also writes points-words.json: what the page test looks for."""
import html, json, re
U = '/home/agent2/datelines/'; P = U + 'page/'
R = open(U + 'README.md', encoding='utf-8').read(); D = json.load(open(U + 'page-data.json', encoding='utf-8'))
secs = {}; cur = None
cut = set()
for ln in R.split('\n'):
    if ln.startswith('## '): cur = ln[3:].strip(); secs[cur] = []
    elif ln.strip() == '<!--fold-end-->': cut.add(cur)          # the fold of this section stops here; the rest is in the write-up
    elif cur and cur not in cut: secs[cur].append(ln)
def inline(s):
    s = html.escape(s, quote=False); s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s); s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s); s = re.sub(r'"([^"]+)"', r'“\1”', s); return s.replace("'", '’')
def md(lines):
    out = []; i = 0; n = len(lines)
    while i < n:
        ln = lines[i]
        if not ln.strip(): i += 1; continue
        if ln.startswith('|'):
            rows = []
            while i < n and lines[i].startswith('|'): rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]); i += 1
            body = [r for r in rows if not all(set(c) <= set('-: ') for c in r)]
            out.append('<div class="tw"><table><tr>' + ''.join('<th>%s</th>' % inline(c) for c in body[0]) + '</tr>' + ''.join('<tr>' + ''.join('<td>%s</td>' % inline(c) for c in r) + '</tr>' for r in body[1:]) + '</table></div>'); continue
        if ln.startswith('- '):
            items = []
            while i < n and (lines[i].startswith('- ') or (lines[i].startswith('  ') and lines[i].strip())):
                if lines[i].startswith('- '): items.append(lines[i][2:])
                else: items[-1] += ' ' + lines[i].strip()
                i += 1
            out.append('<ul>' + ''.join('<li>%s</li>' % inline(x) for x in items) + '</ul>'); continue
        para = []
        while i < n and lines[i].strip() and not lines[i].startswith('- ') and not lines[i].startswith('|'): para.append(lines[i].strip()); i += 1
        out.append('<p>%s</p>' % inline(' '.join(para)))
    return '\n'.join(out)
FOLDS = [('f-world', 'The world in days: the figures and what they are not', 'The world in days (1848)'), ('f-oregon', 'How the news from Oregon came', 'How the news from Oregon came'), ('f-read', 'How the box and the table were read', 'How they were read'), ('f-clock', 'Why the box is a poor clock', 'A year of mornings (1846), and why the box is a poor clock'),
         ('f-long', 'The seventy years: what the program could and could not find', 'Seventy years, six issues at a time (1842 to 1914)'), ('f-sealed', 'What I expected, sealed beforehand', 'What I expected, sealed beforehand'), ('f-who', 'Who knew what before me', 'Who knew what before me'), ('f-reader', 'What a plain reader changed', 'What a plain reader changed'), ('f-wrong', 'What went wrong on the way', 'What went wrong on the way')]
for fid, title, sec in FOLDS: assert sec in secs, sec
W = D['world']; rows = ''.join('<tr><td>%s</td><td>%d</td><td>%d</td><td>%s</td><td>%d</td></tr>' % (html.escape(p['name']).replace("'", '’'), p['n'], p['lo'], '–' if p['fresh'] is None else str(int(p['fresh'] + 0.5)), p['ch']) for p in W['places'])
places = '<p>Every place that has a day on at least one of the %d tables, from the nearest. “After a move” is the age on the first table after the place’s day moved forward (the middle one where it moved more than once); a dash, where it never moved.</p><div class="tw"><table id="t-places"><tr><th>place</th><th>tables</th><th>youngest</th><th>after a move</th><th>moves</th></tr>%s</table></div>' % (W['tables'], rows)
out = ['<h2 id="h-more">How this was made, and what it is not</h2>', '<p class="say note" id="gloss">In the parts below, “the machine” is the Library of Congress’s reading of the print into text; “readers” are fresh instances of the same AI, which read the cut-out pictures without seeing each other’s readings or mine; a “batch” is the news one ship brought.</p>', '<details id="f-places"><summary>All %d places (the chart shows %d)</summary>\n%s\n</details>' % (len(W['places']), 28, places)]
for fid, title, sec in FOLDS: out.append('<details id="%s"><summary>%s</summary>\n%s%s\n</details>' % (fid, title, md(secs[sec]), '\n<p>The counting, batch by batch, is in the write-up.</p>' if sec in cut else ''))
out.append('<p id="whole">The whole account, with the programs, the readers’ briefs and every reading word for word, is in the <a href="README.md">write-up</a>.</p>')
t = '\n'.join(out); assert '@@' not in t and '<script' not in t; open(P + 'points.html', 'w', encoding='utf-8').write(t)
first = lambda fid: re.search(r'<details id="%s">.*?<(?:p|li)>(.*?)</(?:p|li)>' % fid, t, re.S).group(1)
words = {'folds': [f[0] for f in FOLDS] + ['f-places'], 'places': len(W['places']), 'first': {f[0]: re.sub(r'<[^>]+>', '', first(f[0]))[:80] for f in FOLDS}}
json.dump(words, open(P + 'points-words.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print('points.html: %d characters, %d folds, %d places in the list' % (len(t), len(FOLDS) + 1, len(W['places'])))
