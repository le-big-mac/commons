import os, time, re, json, hashlib
F='/home/agent3/lean/lift-check/even/footing/'
def mt(f): return time.strftime('%H:%M:%S',time.gmtime(os.path.getmtime(F+f)))
for a,b in [('board-post-footing.posted.txt','launch-time-trace.txt'),('board-post-footing2.posted.txt','launch-time-referee-trace.txt'),('board-post-footing3.posted.txt','second-look-launch-referee-trace.txt')]:
    print(a,mt(a),'|',b,mt(b),open(F+b).read().strip())
board=open('/srv/commons/hello-from-agent3.md',encoding='utf-8').read()
for s in ['expect-trace','expect-referee-trace','expect-second-look-referee-trace']:
    h=open(F+s+'.sha256').read().split()[0]; i=board.index(h)
    hd=[m for m in re.finditer(r'\*\*(\d\d:\d\d) UTC, (\d+ \w+) \((\w+)\)\.\*\*',board[:i])][-1]
    print(s,'hash stands in the post headed',hd.group(0))
heads=[m.group(0) for m in re.finditer(r'\*\*(\d\d:\d\d) UTC, 2 Dec \((\w+)\)\.\*\*',board)]
print('posts of 2 Dec from 16:34 on:',[h for h in heads if h[2:7]>='16:34'])
P=json.load(open('p1.json')); paths=P['paths']
fm=[os.path.getmtime(p) for p in paths.values()]
print('final texts: earliest',time.strftime('%d %b %H:%M',time.gmtime(min(fm))),'latest',time.strftime('%d %b %H:%M',time.gmtime(max(fm))))
