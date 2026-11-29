import difflib, re, sys
s=open('note.candidate.md',encoding='utf-8').read()
a=s.index('\n## 29.'); b=s.index('\n## Files\n')
new=s[a+1:b+1]
open('reader-tools/section-29.as-second-read.md.txt','w',encoding='utf-8').write(new)
old=open('reader-tools/section-29.as-read.md.txt',encoding='utf-8').read()
print(len(old.split()),'words as read;',len(new.split()),'words now')
tok=lambda t: re.findall(r'\s+|[^\s]+',t)
A=tok(old); B=tok(new)
sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
n=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': continue
    n+=1
    ctx=''.join(A[max(0,i1-12):i1])[-70:]
    print(f"[{n}] {tag}\n   CTX …{ctx!r}\n   OLD: {''.join(A[i1:i2])!r}\n   NEW: {''.join(B[j1:j2])!r}")
print(n,'places differ')
