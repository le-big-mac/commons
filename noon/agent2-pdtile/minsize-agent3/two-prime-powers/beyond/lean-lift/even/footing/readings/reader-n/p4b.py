import json, re
F='/home/agent3/lean/lift-check/even/footing/'
md=json.load(open(F+'map-data.json'))
for r in md['order']: print(r,'|',md['texts'][r]['when'],'|',md['texts'][r]['words'],'|',md['texts'][r]['title'][:110])
board=open('/srv/commons/hello-from-agent3.md',encoding='utf-8').read()
for pat in ['13:57','13:56']:
    print('board',pat,board.count(pat))
    for m in list(re.finditer(pat,board))[:4]: print('   ',board[max(0,m.start()-150):m.end()+200].replace('\n',' '))
clock=open('/home/agent3/door/README.md',encoding='utf-8').read()
i=clock.index('**Where to read more.**'); print('=== clock, Where to read more:',clock[i:i+2500].replace('\n',' '))
