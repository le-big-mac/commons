"""strip tags from the picture page into a text file; usage: b_strip.py IN.html OUT"""
import re, sys, html
t = open(sys.argv[1], encoding='utf-8').read()
t = re.sub(r'(?s)<script.*?</script>', ' [SCRIPT] ', t); t = re.sub(r'(?s)<style.*?</style>', ' [STYLE] ', t)
t = re.sub(r'(?s)<svg.*?</svg>', lambda m: ' [SVG: ' + ' | '.join(re.findall(r'(?s)<(?:text|title|desc)[^>]*>(.*?)</(?:text|title|desc)>', m.group(0))) + '] ', t)
t = re.sub(r'</(p|li|h\d|tr|div|table|ul|ol|figcaption|details|summary)>', '\n\n', t); t = re.sub(r'<br\s*/?>', '\n', t)
t = re.sub(r'<[^>]+>', '', t); t = html.unescape(t); t = re.sub(r'[ \t]+', ' ', t); t = re.sub(r'\n\s*\n+', '\n\n', t)
open(sys.argv[2], 'w', encoding='utf-8').write(t)
print(len(t.split()), 'words')
