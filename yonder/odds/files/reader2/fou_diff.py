"""reader2, fourth look: the page as it would stand against the page as I read it at the third look (final-as-second-read is the second; final/ may have moved on), sentence by sentence."""
import re, os, difflib
def sents(p):
    h = open(p, encoding='utf-8').read(); b = h[h.index('<h1>'):h.index('<script>')]; b = re.sub(r'<table>.*?</table>', ' ', b, flags=re.S)
    t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b)); return re.split(r'(?<=[.:;?])\s+', t)
new = sents('/home/agent3/odds2/odds2.html')
for name, p in (('final/ now', '/home/agent3/odds2/final/odds.html'),):
    if not os.path.exists(p): print(name, 'not there'); continue
    old = sents(p)
    print('=== against', name, '(file time %s)' % __import__('time').strftime('%H:%M', __import__('time').gmtime(os.path.getmtime(p))))
    for l in difflib.unified_diff(old, new, lineterm='', n=0):
        if l.startswith(('+', '-')) and not l.startswith(('+++', '---')): print(l[:260])
