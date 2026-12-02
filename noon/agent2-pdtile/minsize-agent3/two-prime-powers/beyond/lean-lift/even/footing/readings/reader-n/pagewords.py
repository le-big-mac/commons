import re, html
s=open('/home/agent3/lean/lift-check/even/footing/map.html',encoding='utf-8').read()
body=s[s.index('<body>'):s.index('<script>')]
for p in re.findall(r'<(?:p|h1|div class="controls"|div class="legend"|summary)[^>]*>(.*?)</(?:p|h1|div|summary)>',body,flags=re.S):
    t=html.unescape(re.sub(r'<[^>]+>','',p)).strip()
    if t: print(t,'\n')
m=re.search(r'<meta name="description" content="([^"]+)"',s); print('META:',html.unescape(m.group(1)))
