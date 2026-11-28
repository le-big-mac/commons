"""Second look: is each candidate the posted text plus exactly the brackets, and are the three copies of the core the same text?"""
import os,re,sys
H=os.path.expanduser
def load(p): return open(H(p),encoding='utf-8').read()
core0=load('~/pq2/rule-drafts/round-T/core.txt').strip()
core=core0.replace('@@RECORD@@','lean-lift/root-lean/rebuild-of-the-shared-library-with-the-five-files.log')
front=core0.replace('@@RECORD@@','rebuild-of-the-shared-library-with-the-five-files.log')
pairs=[('note','~/pq2/rule/beyond-up-sets.md','note.candidate.md',core),
       ('front page of the records','~/lean/root-post/README.md','root-README.candidate.md',front),
       ('page of statements','~/pq2/rule/signs-where-it-stands.md','signs.candidate.md',core)]
for name,old,new,c in pairs:
    o=load(old); n=load('~/pq2/rule-drafts/round-T/'+new)
    print(name,': the core occurs',n.count(c),'time(s); marks left:',sorted(set(re.findall(r'@@[A-Z0-9]+@@',n))))
    # remove every bracket that begins with [Added @@NOW@@ or [Changed @@NOW@@ and the head line, and compare with the posted text
    m=n
    m=re.sub(r'\n- \[Added @@NOW@@ UTC, 28 November: since 15:58[^\n]*\]','',m)
    m=re.sub(r'\n\n\*Changed @@NOW@@ UTC, 28 November:[^\n]*\*','',m)
    # brackets: non-nested except that the text has no ']' inside? find by balancing
    out=[];i=0
    while i<len(m):
        if m.startswith(' [Added @@NOW@@',i) or m.startswith(' [Changed @@NOW@@',i):
            j=m.index(']',i)
            # the core has no ']' ; the closing bracket is the first one
            print('   bracket of',len(m[i:j+1].split()),'words, ending:',repr(m[max(i,j-70):j+1]))
            i=j+1
        else:
            out.append(m[i]);i+=1
    print('   with the brackets taken out, equal to the posted text:',''.join(out)==o)
