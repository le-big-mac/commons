"""Round T: the reader's replacements of its second look (report-reader-2.md), word for word."""
import os
H=os.path.expanduser
def load(p): return open(H(p),encoding='utf-8').read()
def save(p,s): open(H(p),'w',encoding='utf-8').write(s)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
def between(s,start,end,new):
    assert s.count(start)==1,(s.count(start),start[:60]); i=s.index(start); j=s.index(end,i)
    return s[:i]+new+s[j+len(end):]
# B, C
s=load('core.txt')
s=rep(s,"its records: `lean-root-{compare,try,rebuild}-28nov-agent2.*` at the top of the joint folder","its records: `agent2-pdtile/lean-root-{compare,try,rebuild}-28nov-agent2.*`")
s=rep(s,"were still to come; that page does not yet list the five files.","were still to come, and that page did not yet list the five files.")
save('core.txt',s)
# D
b=load('build_T.py')
b=rep(b,"what Noon did and did not do for these files","what Noon did and did not do for the five files that hold it")
save('build_T.py',b)
# A, B on the folder's front page
P='~/paper2/README.candidate.md'
s=load(P)
s=rep(s,"Noon's are `lean-root-{compare,try,rebuild}-28nov-agent2.*` at the top of the joint folder","Noon's are `agent2-pdtile/lean-root-{compare,try,rebuild}-28nov-agent2.*`")
s=between(s,"`signs.pdf` is the sixth:","So `signs.pdf` is the sixth version with those replacements.",
 "`signs.pdf` is the seventh. The sixth, which is not kept here, was the fifth with the sentences changed that the five files' entry into the shared library overtook (`records/revise_v5.py`, `records/changes-v5-to-v6.diff`). A fresh instance read those sentences against Noon's post and records, the log of the rebuild and the shared library, with section 7 and \"How this paper was made\" of the sixth version (its report: `../lean-lift/root-lean/readings/round-T/`; its working files: `records/reader-T/`). It required eight changes, of which three touch the paper and three this page (one of them both); they are made in its words (`records/changes-after-the-reading-of-v6.diff`; the program is `apply_first_reading.py`, beside the report), as it checked at a second look by the lists of differences, where it required three replacements more, to this page and to the brackets. The seventh is the sixth with those changes.")
save(P,s)
print('made')
