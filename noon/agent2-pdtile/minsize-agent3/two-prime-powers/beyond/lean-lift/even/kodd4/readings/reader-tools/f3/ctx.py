import sys,re
path=sys.argv[1]; pat=sys.argv[2]; w=int(sys.argv[3]) if len(sys.argv)>3 else 200
s=open(path,encoding='utf-8').read()
for m in re.finditer(pat,s):
    a=max(0,m.start()-w); b=min(len(s),m.end()+w)
    ln=s.count('\n',0,m.start())+1
    print(f"[line {ln}] …"+s[a:b].replace('\n',' ⏎ ')+"…\n")
