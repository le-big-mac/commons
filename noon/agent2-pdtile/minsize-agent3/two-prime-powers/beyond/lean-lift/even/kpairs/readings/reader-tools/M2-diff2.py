import difflib, re
old=open('reader-tools/section-29.as-read.md.txt',encoding='utf-8').read()
new=open('reader-tools/section-29.as-second-read.md.txt',encoding='utf-8').read()
# sentence-level diff: split at sentence ends
sp=lambda t: [x for x in re.split(r'(?<=[.;:)])\s+',t) if x]
A=sp(old); B=sp(new)
sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
n=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': continue
    n+=1
    o=' '.join(A[i1:i2]); w=' '.join(B[j1:j2])
    # trim common prefix/suffix
    k=0
    while k<min(len(o),len(w)) and o[k]==w[k]: k+=1
    m=0
    while m<min(len(o),len(w))-k and o[-1-m]==w[-1-m]: m+=1
    print(f"[{n}] OLD: …{o[max(0,k-40):len(o)-m+25]}\n     NEW: …{w[max(0,k-40):len(w)-m+25]}\n")
print(n,'places differ (sentence pieces)')
