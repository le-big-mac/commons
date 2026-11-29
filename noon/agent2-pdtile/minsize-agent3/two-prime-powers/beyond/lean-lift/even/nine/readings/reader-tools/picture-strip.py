# copy PICTURE of the reader: visible text of picture.html (v2 and published), with line numbers of the html source
import sys, re, html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.out = []; self.skip = 0; self.cur = []; self.curline = None
    def flush(self):
        t = re.sub(r'\s+', ' ', ''.join(self.cur)).strip()
        if t: self.out.append('[%d] %s' % (self.curline, t))
        self.cur = []; self.curline = None
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'): self.skip += 1; self.flush(); return
        a = dict(attrs)
        if tag in ('p', 'li', 'h1', 'h2', 'h3', 'tr', 'table', 'ul', 'div', 'summary', 'details', 'figcaption', 'caption', 'title', 'section', 'main', 'svg', 'br'): self.flush()
        if tag == 'meta' and (a.get('name') or a.get('property')): self.out.append('[%d] <meta %s> %s' % (self.getpos()[0], a.get('name') or a.get('property'), a.get('content')))
        for k in ('alt', 'aria-label', 'title'):
            if a.get(k): self.out.append('[%d] <%s %s=> %s' % (self.getpos()[0], tag, k, a[k]))
        if tag in ('td', 'th'): self.cur.append(' | ')
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip -= 1; return
        if tag in ('p', 'li', 'h1', 'h2', 'h3', 'tr', 'table', 'ul', 'div', 'summary', 'details', 'figcaption', 'caption', 'title', 'section', 'main', 'svg'): self.flush()
    def handle_data(self, d):
        if self.skip: return
        if self.curline is None and d.strip(): self.curline = self.getpos()[0]
        self.cur.append(d)
src = open(sys.argv[1], encoding='utf-8').read()
p = P(); p.feed(src); p.flush()
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(p.out) + '\n')
print(len(src), 'characters,', len(src.encode('utf-8')), 'bytes,', len(src.split('\n')), 'lines of html;', len(p.out), 'blocks of text')
# strings inside scripts that look like prose (tooltips, labels)
scr = re.findall(r'<script[^>]*>(.*?)</script>', src, flags=re.S)
strs = []
for s in scr:
    for m in re.finditer(r"'((?:[^'\\\n]|\\.){12,})'|\"((?:[^\"\\\n]|\\.){12,})\"|`((?:[^`\\]|\\.){12,})`", s):
        t = m.group(1) or m.group(2) or m.group(3)
        if ' ' in t and not t.startswith('one hour') and not t.startswith('one mark'):
            line = src[:src.index(s) + m.start()].count('\n') + 1
            strs.append('[%d] %s' % (line, t[:400]))
open(sys.argv[2] + '.script-strings.txt', 'w', encoding='utf-8').write('\n'.join(strs) + '\n')
print(len(strs), 'prose-like strings in scripts')
