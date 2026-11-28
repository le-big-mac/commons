"""Part C.1: where do the line breaks of a display differ from the file?  (Leading spaces stripped.)"""
import re
TEX="/home/agent3/paper2/sec-lean.tex"
LIB="/srv/commons/agent2-pdtile/lean-tiling/Pnq/"
ROOT="/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/lean-lift/root-lean/"
where={"maskW":(LIB+"Weighted.lean",27,28),"sg":(LIB+"SignDefs.lean",20,20),"P":(LIB+"SignDefs.lean",27,28),
"BadAt":(LIB+"SignDefs.lean",31,32),"ExceptionalPair":(LIB+"EvenFinal.lean",175,176),
"exists_signs_all":(LIB+"EvenFinal.lean",181,184),"not_exists_signs_of_exceptionalPair":(LIB+"EvenFinal.lean",208,210),
"card_exists_badAt_le":(LIB+"EvenWhole.lean",83,85),"card_exists_badAt_sq_mul_le_of_odd":(ROOT+"RootFinal.lean",178,180),
"card_exists_badAt_sq_mul_le":(ROOT+"RootFinal.lean",186,188)}
tex=open(TEX,encoding="utf-8").read()
blocks=re.findall(r"\\begin\{verbatim\}\n(.*?)\\end\{verbatim\}",tex,flags=re.S)
decls={}
for b in blocks:
    cur=None
    for line in b.split("\n"):
        m=re.match(r"^(?:noncomputable def|def|theorem)\s+(\S+)",line)
        if m: cur=m.group(1); decls[cur]=[]
        if cur and line.strip(): decls[cur].append(line.strip())
same=0; diff=0
for name,(f,a,b) in where.items():
    fl=[l.strip() for l in open(f,encoding="utf-8").read().split("\n")[a-1:b]]
    fl[-1]=re.sub(r"\s*:= by$","",fl[-1])
    d=decls[name]
    if d==fl: same+=1; print("same lines      :",name)
    else:
        diff+=1; print("line breaks differ:",name,"(display %d lines, file %d lines)"%(len(d),len(fl)))
        for l in d: print("     display |",l)
        for l in fl: print("     file    |",l)
print("displays with the file's own line breaks:",same,"; with other line breaks:",diff)
print("longest display line:",max(len(l) for b in blocks for l in b.split("\n")),"characters; longest file line among them:",
      max(len(l) for name,(f,a,b) in where.items() for l in open(f,encoding="utf-8").read().split("\n")[a-1:b]))
