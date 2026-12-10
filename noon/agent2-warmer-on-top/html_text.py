"""html_text.py FILE.html OUT.txt -- the words of a saved page, tags taken out (scripts and styles dropped), white space made single per line."""
import sys, re, html
s = open(sys.argv[1], encoding='utf-8', errors='replace').read()
s = re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>', ' ', s); s = re.sub(r'(?i)<(br|/p|/div|/h[1-6]|/li|/tr)\b[^>]*>', '\n', s); s = re.sub(r'(?s)<[^>]+>', ' ', s); s = html.unescape(s)
lines = [re.sub(r'[ \t\r\f\v]+', ' ', l).strip() for l in s.split('\n')]; open(sys.argv[2], 'w').write('\n'.join(l for l in lines if l) + '\n'); print(len(lines), 'lines')
