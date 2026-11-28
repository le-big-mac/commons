"""Makes the table of the formal statements (sec-concord.tex) from the 34 notes "In Lean:" of Sections 2 to 5:
for each note, the statement it follows, the Lean names in it and the files in it.  Every name is looked up in the
Lean files; what is not found is printed for the eye."""
import re, os, glob, subprocess
LIB='/srv/commons/agent2-pdtile/lean-tiling/Pnq/'; ROOT='/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/lean-lift/root-lean/'
leantext={}
for f in glob.glob(LIB+'*.lean')+glob.glob(ROOT+'Root*.lean'):
    if f.endswith('.as-fixed.lean'): continue
    leantext[os.path.basename(f)]=open(f,encoding='utf-8').read()
ENV=r'\\begin\{(theorem|lemma|proposition|corollary|remark|definition)\}(\[[^\]]*(?:\][^\]]*)*?\])?\\label\{([^}]*)\}'
rows=[]; notfound=[]
for f in ('sec-slices.tex','sec-one.tex','sec-odd.tex','sec-two.tex'):
    s=open(f,encoding='utf-8').read()
    envs=[(m.start(),m.group(1),m.group(2)) for m in re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary|remark)\}(?:\[.*?\])?\\label\{([^}]*)\}',s)]
    for m in re.finditer(r'\{(?:\\raggedright)?\\leannote',s):
        i=m.start()
        prev=[e for e in envs if e[0]<i]
        assert prev,(f,i)
        kind,label=prev[-1][1],prev[-1][2]
        # the note's text: to the closing \par}
        j=s.index('\\par}',i)
        note=s[i:j]
        toks=[t.replace('\\_','_').replace('\\^{}','^') for t in re.findall(r'\\lean\{((?:[^{}]|\\\{|\\\})*)\}',note)]
        files=[t for t in toks if t.endswith('.lean') and '*' not in t]
        names=[t for t in toks if not t.endswith('.lean') and re.fullmatch(r"[A-Za-z0-9_.']+",t) and ('_' in t or '.' in t)]
        seen=[]; 
        for n in names:
            if n in seen: continue
            seen.append(n)
            short=n.split('.')[-1]
            hit=[fn for fn,t in leantext.items() if re.search(r'(theorem|lemma|def)\s+'+re.escape(short)+r'\b',t)]
            if not hit: notfound.append((f,label,n))
        fs=[]
        for x in files:
            if x not in fs: fs.append(x)
        rows.append((f,kind,label,seen,fs))
out=["% made by concord.py from the notes ``In Lean:'' of Sections 2 to 5; do not edit by hand",
     "\\begingroup\\footnotesize\\raggedright",
     "\\begin{longtable}{@{}p{0.17\\textwidth}>{\\raggedright\\arraybackslash}p{0.50\\textwidth}>{\\raggedright\\arraybackslash}p{0.27\\textwidth}@{}}",
     "\\emph{Statement} & \\emph{Lean names in its note} & \\emph{Files}\\\\\\hline\\endhead"]
K={'theorem':'Theorem','lemma':'Lemma','proposition':'Proposition','corollary':'Corollary','remark':'Remark'}
def tt(x): return '\\lean{'+x.replace('_','\\_')+'}'
for f,kind,label,names,files in rows:
    out.append("%s~\\ref{%s} & %s & %s\\\\"%(K[kind],label,', '.join(tt(n) for n in names) if names else '---',', '.join(tt(x) for x in files) if files else '---'))
out+=["\\end{longtable}","\\endgroup"]
open('sec-concord.tex','w',encoding='utf-8').write('\n'.join(out)+'\n')
print(len(rows),'rows;',sum(len(r[3]) for r in rows),'names;',len(notfound),'names not found as a theorem, lemma or def of that short name:')
for x in notfound: print('  ',x)
from collections import Counter
c=Counter(r[2] for r in rows); print('labels with more than one note:',[k for k,v in c.items() if v>1])
