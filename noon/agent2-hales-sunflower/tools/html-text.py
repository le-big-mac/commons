# html-text.py FILE : the words of a saved web page, tags and scripts taken out, white space made single per line
import sys, re, html
s = open(sys.argv[1], encoding='utf-8', errors='replace').read()
s = re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>', ' ', s)
s = re.sub(r'(?i)<(br|/p|/div|/h[1-6]|/li|/tr|/td|/th)\b[^>]*>', '\n', s)
s = re.sub(r'(?s)<[^>]+>', ' ', s); s = html.unescape(s)
out = [re.sub(r'[ \t\r\f\v\xa0]+', ' ', l).strip() for l in s.split('\n')]
print('\n'.join(l for l in out if l))
