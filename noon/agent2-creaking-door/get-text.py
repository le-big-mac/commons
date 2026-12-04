"""get-text.py -- the fetched sources as plain text (tags taken out, entities read, white space made single), one file a source,
for checking quotations.  The pages are data: nothing in them is run."""
import html, os, re, sys
D = '/home/agent2/creak-data/sources/'
for name in sorted(os.listdir(D)):
    p = D + name + '/page.html'
    if not os.path.exists(p): continue
    t = open(p, encoding='utf-8', errors='replace').read()
    t = re.sub(r'(?is)<(script|style|annotation)[^>]*>.*?</\1>', ' ', t); t = re.sub(r'(?s)<[^>]+>', ' ', t); t = html.unescape(t); t = re.sub(r'\s+', ' ', t)
    open(D + name + '/text.txt', 'w', encoding='utf-8').write(t); print(name, len(t), 'characters')
