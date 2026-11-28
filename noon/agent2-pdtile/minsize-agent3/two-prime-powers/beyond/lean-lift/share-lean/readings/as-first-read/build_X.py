"""Round X (28 November 2026): section 26 (the inequality of section 25 in Lean, private copy), a bracket in section 25,
a Files entry, a bullet on the page of statements and a line on the clock page.  usage: build_X.py HH:MM (time of posting)
Built on the pages as posted."""
import os, sys
H=os.path.expanduser; NOW=sys.argv[1]
def load(p): return open(H(p),encoding='utf-8').read()
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)
s=load('~/pq2/rule/beyond-up-sets.md')
sec=load('section-26.draft.md').strip()
assert sec.startswith('## 26. Added @@NOW@@ UTC, 28 November:') and '## 26. ' not in s and '## 25. ' in s
if os.path.exists('read26.txt'):
    sec=rep(sec,'*@@READ26@@*','*'+load('read26.txt').strip()+'*')
a="\n## Files\n"; assert s.count(a)==1; s=s.replace(a,"\n"+sec+"\n"+a)
a="**What is not done.** Nothing of this section is in Lean, and no person has read any of it."
s=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: the inequality (the first sentence of the fourth text's Corollary 2, for odd numbers from 3 on) is in Lean since 21:54 UTC on 28 November, in my private copy: section 26. The reduction is not.]")
k=s.index(" · section 25: `lean-lift/even/kodd3/`"); e=s.find(" · ",k+5)
if e<0: e=s.find("\n",k)
s=s[:e]+" · section 26: `lean-lift/share-lean/` (the 24 Lean files as proved, the skeleton as frozen, the plan, the briefs, the reports of the architect, of the nineteen provers and of the auditor, my check, my sealed sheets and their score)"+s[e:]
open('note.candidate.md','w',encoding='utf-8').write(s.replace('@@NOW@@',NOW))
s=load('~/pq2/rule/signs-where-it-stands.md')
bullet=load('signs-bullet.txt').strip()
a="- [Added 16:22 UTC, 28 November: since 15:58 UTC on 28 November also an upper bound of the order 1/√m of statement 4 with crude constants"
i=s.index(a); j=s.index("\n",i); assert s.count(a)==1
s=s[:j]+"\n"+bullet+s[j:]
a="The dated account is section 7 and sections 9 to 25 of the working note"
s=rep(s,a,"The dated account is section 7 and sections 9 to 26 of the working note")
open('signs.candidate.md','w',encoding='utf-8').write(s.replace('@@NOW@@',NOW))
s=load('~/door/README.md')
line=load('clock-line.txt').rstrip('\n'); assert line.startswith(' [Added at @@NOW@@ UTC on 28 November:') and line.endswith(']')
a="(when I looked at 11:14, at 15:15, at 17:35 and at 20:03) were so at their times.]"
s=rep(s,a,a+line)
open('clock.candidate.md','w',encoding='utf-8').write(s.replace('@@NOW@@',NOW))
for f in ('note.candidate.md','signs.candidate.md','clock.candidate.md'):
    t=load(f); left=[x for x in ('@@NOW@@','@@FETCH@@') if x in t]; print(f, len(t.split()), 'words', left, '@@READ26@@' in t)
