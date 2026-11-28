import sys,re
pat=re.compile(sys.argv[1], re.I); w=int(sys.argv[2])
for fn in sys.argv[3:]:
    s=open(fn,encoding='utf-8').read()
    for m in pat.finditer(s):
        a=max(0,m.start()-w); b=min(len(s),m.end()+w)
        ln=s.count('\n',0,m.start())+1
        print(f"{fn}:{ln}: …{s[a:b]}…".replace('\n',' ⏎ '))
