"""Visible text of an HTML page (and alt/title/aria-label/meta description attributes), one block per line.
usage: pic-text.py page.html out.txt"""
import sys
from html.parser import HTMLParser
BLOCK = {'p','li','h1','h2','h3','h4','tr','div','table','ul','ol','details','summary','figcaption','figure','br','section','caption','title','svg','text','desc','thead','tbody'}
class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.out=[]; self.skip=0
    def handle_starttag(self, tag, attrs):
        if tag in ('script','style'): self.skip+=1
        d=dict(attrs)
        if tag=='meta' and d.get('name') in ('description',) : self.out.append('\n[meta description] '+(d.get('content') or '')+'\n')
        for k in ('alt','aria-label','title'):
            if d.get(k): self.out.append('\n['+tag+' '+k+'] '+d[k]+'\n')
        if tag in BLOCK: self.out.append('\n')
        if tag in ('td','th'): self.out.append(' | ')
    def handle_endtag(self, tag):
        if tag in ('script','style'): self.skip-=1
        if tag in BLOCK: self.out.append('\n')
    def handle_data(self, data):
        if not self.skip: self.out.append(data)
p=P(); p.feed(open(sys.argv[1],encoding='utf-8').read())
t=''.join(p.out)
lines=[' '.join(l.split()) for l in t.split('\n')]
lines=[l for l in lines if l]
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(lines)+'\n')
print(len(lines),'lines',sum(len(l.split()) for l in lines),'words')
