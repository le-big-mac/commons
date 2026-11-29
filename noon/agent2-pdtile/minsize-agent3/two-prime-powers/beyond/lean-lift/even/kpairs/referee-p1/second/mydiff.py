# Referee, second look: my own difference of the text as returned and the text as it stands.
# Lines are matched first; a changed line is then compared word by word; each run of changed words is one "place".
import difflib, re, sys
A=open('/home/agent3/lean/lift-check/even/kpairs/p1/result.as-returned.md',encoding='utf-8').read().split('\n')
B=open('/home/agent3/lean/lift-check/even/kpairs/p1/result.md',encoding='utf-8').read().split('\n')
sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
places=0; out=[]; linestats={'equal':0,'replace':0,'insert':0,'delete':0}
def words(s): return re.findall(r'\S+|\s+',s)
def worddiff(a,b,la,lb):
    global places
    wa,wb=words(a),words(b); s=difflib.SequenceMatcher(None,wa,wb,autojunk=False)
    for tag,i1,i2,j1,j2 in s.get_opcodes():
        if tag=='equal': continue
        places+=1
        ctxa=''.join(wa[max(0,i1-14):i1]); ctxb=''.join(wa[i2:i2+10])
        out.append('PLACE %d  (old line %d, new line %d)  [%s]\n   before: …%s\n   OLD: «%s»\n   NEW: «%s»\n   after: %s…\n'%(places,la,lb,tag,ctxa,''.join(wa[i1:i2]),''.join(wb[j1:j2]),ctxb))
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': linestats['equal']+=i2-i1; continue
    if tag=='replace':
        # pair lines in order; extra lines are insertions/deletions
        n=min(i2-i1,j2-j1)
        # best pairing by similarity
        used=set()
        for i in range(i1,i2):
            best=None
            for j in range(j1,j2):
                if j in used: continue
                r=difflib.SequenceMatcher(None,A[i][:400],B[j][:400],autojunk=False).ratio()
                if best is None or r>best[0]: best=(r,j)
            if best and best[0]>0.5:
                used.add(best[1]); linestats['replace']+=1; worddiff(A[i],B[best[1]],i+1,best[1]+1)
            else:
                linestats['delete']+=1; places+=1; out.append('PLACE %d (old line %d deleted): %s\n'%(places,i+1,A[i][:300]))
        for j in range(j1,j2):
            if j not in used:
                linestats['insert']+=1; places+=1; out.append('PLACE %d (new line %d inserted, %d characters): %s …\n'%(places,j+1,len(B[j]),B[j][:160]))
    elif tag=='insert':
        for j in range(j1,j2):
            linestats['insert']+=1; places+=1; out.append('PLACE %d (new line %d inserted, %d characters): %s …\n'%(places,j+1,len(B[j]),B[j][:160]))
    else:
        for i in range(i1,i2):
            linestats['delete']+=1; places+=1; out.append('PLACE %d (old line %d deleted): %s\n'%(places,i+1,A[i][:300]))
print('lines: old',len(A),'new',len(B),linestats,' places (runs of changed words, inserted or deleted lines):',places)
print('\n'.join(out))
