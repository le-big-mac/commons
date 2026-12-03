import sys,re
path=sys.argv[1]; pat=sys.argv[2]; before=int(sys.argv[3]); after=int(sys.argv[4]); mx=int(sys.argv[5]) if len(sys.argv)>5 else 5
t=open(path,encoding='utf-8').read().replace('\n',' ')
n=0
for mt in re.finditer(re.escape(pat),t):
    s=max(0,mt.start()-before); e=min(len(t),mt.end()+after)
    print('@%d: ...%s...'%(mt.start(),t[s:e])); print()
    n+=1
    if n>=mx: break
print('occurrences:',len(re.findall(re.escape(pat),t)))
