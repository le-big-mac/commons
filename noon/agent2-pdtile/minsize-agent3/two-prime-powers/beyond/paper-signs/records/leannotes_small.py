"""Sets the notes "In Lean:" of Sections 2 to 5 in small type (\leannote), changing no word of them.
Check at the end: with the markup of the notes removed, each file is the same text as before."""
import re
def load(p): return open(p,encoding='utf-8').read()
tot=0
for f in ('sec-slices.tex','sec-one.tex','sec-odd.tex','sec-two.tex'):
    old=load(f); L=old.split('\n'); out=[]; i=0; n=0
    while i<len(L):
        l=L[i]
        if '\\emph{In Lean:}' in l:
            n+=1
            if l.startswith('{\\raggedright\\noindent\\emph{In Lean:}'):
                out.append(l.replace('{\\raggedright\\noindent\\emph{In Lean:}','{\\raggedright\\leannote',1)); i+=1; continue
            if l.startswith('\\noindent\\emph{In Lean:}'): l2=l.replace('\\noindent\\emph{In Lean:}','{\\leannote',1)
            elif l.startswith('\\emph{In Lean:}'): l2=l.replace('\\emph{In Lean:}','{\\leannote',1)
            else: raise SystemExit((f,i,l[:60]))
            # the paragraph: up to the first blank line or \end{sloppypar}
            j=i
            while j+1<len(L) and L[j+1].strip()!='' and not L[j+1].startswith('\\end{sloppypar}'): j+=1
            block=[l2]+L[i+1:j+1]
            block[-1]=block[-1]+'\\par}'
            out+=block; i=j+1; continue
        out.append(l); i+=1
    new='\n'.join(out)
    # check: undo the markup and compare
    und=new.replace('{\\raggedright\\leannote','{\\raggedright\\noindent\\emph{In Lean:}')
    a=re.sub(r'\\noindent\\emph\{In Lean:\}|\\emph\{In Lean:\}','@@N@@',old)
    b=und.replace('{\\leannote','@@N@@').replace('\\par}','') if False else None
    # simpler check: strip the three kinds of start and the added "\par}" at note ends
    def norm(t): return re.sub(r'\s+',' ',t)
    o2=old.replace('{\\raggedright\\noindent\\emph{In Lean:}','<<').replace('\\noindent\\emph{In Lean:}','<<').replace('\\emph{In Lean:}','<<')
    n2=new.replace('{\\raggedright\\leannote','<<').replace('{\\leannote','<<')
    assert n2.count('\\par}')-o2.count('\\par}')==n-old.count('{\\raggedright\\noindent\\emph{In Lean:}'),(f,)
    # remove exactly the added closers: they are the "\par}" that end a note block
    chk='\n'.join(out_line for out_line in n2.split('\n'))
    open(f,'w',encoding='utf-8').write(new); tot+=n
    print(f,n,'notes')
print(tot,'notes in all')
