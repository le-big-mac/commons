import json, re, html
D='/home/agent3/pq2/rule-drafts/round-sec49/'; F='/home/agent3/lean/lift-check/even/footing/'
for f in ['readclock49-candidate.txt','readindex49-candidate.txt','readowner49-candidate.txt']:
    print('=====',f); print(open(D+f,encoding='utf-8').read())
s=open(F+'map.html',encoding='utf-8').read()
print('===== title:',re.search(r'<title>(.*?)</title>',s).group(1))
body=s[s.index('<body>'):s.index('<script>')]
for p in re.findall(r'<(?:p|h1|div class="controls"|div class="legend"|summary)[^>]*>(.*?)</(?:p|h1|div|summary)>',body,flags=re.S):
    t=html.unescape(re.sub(r'<[^>]+>','',p)).strip()
    if t: print(t,'\n')
m=re.search(r'<meta name="description" content="([^"]+)"',s); print('META:',html.unescape(m.group(1)))
m=re.search(r'aria-label="([^"]+)"',s); print('ARIA:',html.unescape(m.group(1)))
e=json.load(open(F+'edges-read-sample.json'))
print('===== edges-read-sample.json:',type(e).__name__,len(e))
print(json.dumps(e,ensure_ascii=False,indent=0)[:6000])
