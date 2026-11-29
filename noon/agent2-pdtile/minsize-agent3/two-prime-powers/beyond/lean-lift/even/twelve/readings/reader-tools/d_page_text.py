"""Copy D of the reader, round 31: turn a picture page (HTML) into plain text, in reading order, tables as rows.
usage: d_page_text.py PAGE.html OUT.txt     (writes only OUT.txt, which must lie in reader-tools/)"""
import sys, os, re, html
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []; self.skip = 0; self.cell = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('script', 'style'): self.skip += 1; return
        if self.skip: return
        if tag in ('p', 'h1', 'h2', 'h3', 'li', 'tr', 'table', 'details', 'summary', 'figcaption', 'div', 'ul', 'caption', 'title', 'section', 'main'):
            self.out.append('\n')
        if tag in ('h1', 'h2', 'h3'): self.out.append('#' * int(tag[1]) + ' ')
        if tag == 'li': self.out.append('- ')
        if tag in ('td', 'th'): self.out.append(' | ')
        if tag == 'summary': self.out.append('[summary] ')
        if tag == 'caption': self.out.append('[caption] ')
        if tag == 'title': self.out.append('[title] ')
        if tag == 'meta' and (a.get('name') or a.get('property')):
            self.out.append('\n[meta %s] %s\n' % (a.get('name') or a.get('property'), a.get('content', '')))
        for k in ('alt', 'aria-label', 'title'):
            if a.get(k) and tag != 'meta':
                self.out.append('\n[%s %s] %s\n' % (tag, k, a[k]))
        if tag == 'svg': self.out.append('\n[svg begins]\n')
        if tag == 'text': self.out.append('\n[svg text] ')
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip -= 1; return
        if tag == 'svg': self.out.append('\n[svg ends]\n')
    def handle_data(self, d):
        if self.skip: return
        self.out.append(d)

def main():
    src, dst = sys.argv[1], sys.argv[2]
    assert os.path.realpath(os.path.dirname(os.path.abspath(dst))) == os.path.realpath('/home/agent3/pq2/rule-drafts/round-31/reader-tools')
    assert os.path.basename(dst).startswith('d-') and dst.endswith('.txt')
    t = open(src, encoding='utf-8').read()
    p = P(); p.feed(t)
    s = ''.join(p.out)
    s = re.sub(r'[ \t]+', ' ', s); s = re.sub(r'\n\s*\n+', '\n', s)
    # the script's own strings (labels built at run time) are listed apart, as found
    scripts = re.findall(r'<script[^>]*>(.*?)</script>', t, flags=re.S)
    strs = []
    for sc in scripts:
        for m in re.finditer(r"'((?:[^'\\\n]|\\.){12,})'|\"((?:[^\"\\\n]|\\.){12,})\"|`((?:[^`\\]|\\.){12,})`", sc):
            g = m.group(1) or m.group(2) or m.group(3)
            if re.search(r'[a-z]{3,} [a-z]{2,}', g): strs.append(g)
    open(dst, 'w', encoding='utf-8').write(s.strip() + '\n\n==== strings of some length inside the page\'s scripts ====\n' + '\n'.join(strs) + '\n')
    print(len(s.split()), 'words of text;', len(strs), 'script strings;', len(scripts), 'scripts')
main()
