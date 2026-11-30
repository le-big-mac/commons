"""print the plain text of a downloaded html page (read only), lines matching given words with context"""
import sys, re, html
p = sys.argv[1]; words = [w.lower() for w in sys.argv[2:]]
s = open(p, 'rb').read().decode('utf-8', 'replace')
s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', s)
s = re.sub(r'(?s)<[^>]+>', '\n', s)
s = html.unescape(s)
lines = [re.sub(r'\s+', ' ', l).strip() for l in s.split('\n')]
lines = [l for l in lines if len(l) > 40]
for l in lines:
    if not words or any(w in l.lower() for w in words):
        print('*', l[:1500])
