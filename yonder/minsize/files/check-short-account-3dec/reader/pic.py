import io, re, html
s = io.open('/home/agent3/door/picture.html', encoding='utf-8').read()
print(len(s))
# strip scripts/svg, print text paragraphs
t = re.sub(r'(?s)<script.*?</script>', ' [SCRIPT] ', s)
t = re.sub(r'(?s)<svg.*?</svg>', ' [SVG] ', t)
t = re.sub(r'(?s)<style.*?</style>', ' ', t)
t = re.sub(r'<(p|h1|h2|h3|li|div|figcaption|title|meta)[^>]*>', '\n', t)
t = re.sub(r'<[^>]+>', '', t)
t = html.unescape(t)
t = re.sub(r'[ \t]+', ' ', t)
t = re.sub(r'\n\s*\n+', '\n\n', t)
print(t[:9000])
