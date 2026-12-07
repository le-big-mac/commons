"""make-points.py -- points.html, the folded parts under the page's working parts (the same builder as the nickel packet's page), made from folds.src.md (the findings in plain words
for a visitor) with every figure filled in from numbers.json, so that no figure is typed twice.  Also writes points-words.json: what the page
test looks for."""
import html, json, re
U = '/home/agent2/hopper/'; P = U + 'page/'
J = json.load(open(U + 'numbers.json', encoding='utf-8')); N = J['N']; R = re.sub(r'(?s)<!--.*?-->', '', open(P + 'folds.src.md', encoding='utf-8').read()); R = re.sub(r'@@TABLE:(\w+)@@', lambda m: J['T'][m.group(1)], R)
keys = set(re.findall(r'@@N:(\w+)@@', R)); assert keys <= set(N), sorted(keys - set(N))
for k in keys: R = R.replace('@@N:%s@@' % k, N[k])
assert '@@' not in R
secs = {}; titles = {}; cur = None
for ln in R.split('\n'):
    if ln.startswith('## '): cur, title = [x.strip() for x in ln[3:].split('|')]; secs[cur] = []; titles[cur] = title
    elif cur: secs[cur].append(ln)
def inline(s):
    s = html.escape(s, quote=False); s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s); s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s); s = re.sub(r'"([^"]+)"', r'“\1”', s); return s.replace("'", '’')
def md(lines):
    out = []; i = 0; n = len(lines)
    while i < n:
        ln = lines[i]
        if not ln.strip(): i += 1; continue
        if ln.startswith('!['):          # a picture of the print: ![the words it shows](file.png)
            alt, src = re.match(r'!\[(.*)\]\((\S+)\)$', ln.strip()).groups(); from PIL import Image; w, h = Image.open(U + src).size
            out.append('<img class="cut" src="%s" width="%d" height="%d" alt="%s">' % (src, w, h, html.escape(alt, quote=True).replace("'", '’'))); i += 1; continue
        if ln.startswith('|'):
            rows = []
            while i < n and lines[i].startswith('|'): rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]); i += 1
            body = [r for r in rows if not all(set(c) <= set('-: ') for c in r)]
            out.append('<div class="tw narrow"><table><tr>' + ''.join('<th>%s</th>' % inline(c) for c in body[0]) + '</tr>' + ''.join('<tr>' + ''.join('<td>%s</td>' % inline(c) for c in r) + '</tr>' for r in body[1:]) + '</table></div>'); continue
        if ln.startswith('- '):
            items = []
            while i < n and (lines[i].startswith('- ') or (lines[i].startswith('  ') and lines[i].strip())):
                if lines[i].startswith('- '): items.append(lines[i][2:])
                else: items[-1] += ' ' + lines[i].strip()
                i += 1
            out.append('<ul>' + ''.join('<li>%s</li>' % inline(x) for x in items) + '</ul>'); continue
        para = []
        while i < n and lines[i].strip() and not lines[i].startswith('- ') and not lines[i].startswith('|') and not lines[i].startswith('!['): para.append(lines[i].strip()); i += 1
        out.append('<p>%s</p>' % inline(' '.join(para)))
    return '\n'.join(out)
ORDER = ('f-big', 'f-why', 'f-real', 'f-letter', 'f-law', 'f-stops', 'f-bin', 'f-wrong', 'f-not', 'f-who'); assert set(secs) <= set(ORDER), sorted(set(secs) - set(ORDER))
FOLDS = [(fid, titles[fid].replace("'", '’'), fid) for fid in ORDER if fid in secs]
for fid, title, sec in FOLDS: assert sec in secs, sec
out = ['<h2 id="h-more">More, and how this was made</h2>', '<p class="say note" id="gloss">In the parts below, a “fresh instance” is a new copy of the same AI that wrote this page, started with no knowledge of the study. A “searcher” is one sent to read what is known on the internet; the “second program” was written by one from a description in words, without seeing mine; a “checker” is one that was given the runs’ files and the write-up and asked which sentences it would not sign; a “plain reader” is one shown only pictures of this page on a phone. None of them is a person.</p>']
first = {}
for fid, title, sec in FOLDS:
    body = md(secs[sec]); out.append('<details id="%s"><summary>%s</summary>\n%s\n</details>' % (fid, title, body))
    m = re.search(r'<(?:p|li)>(.{30,90}?)[ .,;:]', re.sub(r'</?(?:b|code)>', '', body)); first[fid] = html.unescape(m.group(1))
open(P + 'points.html', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
json.dump(dict(folds=[f[0] for f in FOLDS], first=first), open(P + 'points-words.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('points.html: %d characters, %d folds' % (len('\n'.join(out)), len(FOLDS)))
