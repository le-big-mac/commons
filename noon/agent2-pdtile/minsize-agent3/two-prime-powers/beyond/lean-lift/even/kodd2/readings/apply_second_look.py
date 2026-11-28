"""Round U: the reader's eleven replacements of its second look (report-reader-2.md), word for word, each exactly once."""
import os
H=os.path.expanduser
def load(p): return open(H(p),encoding='utf-8').read()
def save(p,s): open(H(p),'w',encoding='utf-8').write(s)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
s=load('read24.txt')
s=rep(s,"(my own bullet two lines above named 5²·11 and 7²·11)","(my own bullet on road B's referee, three bullets above, named 5²·11 and 7²·11)")  # 1
s=rep(s,"the credits followed the texts as returned and not as corrected","the credits gave my brief what is section 23's referee A's (the inequality of Theorem A) and road C's (the subset sums), stopped Lemma 1's credit one text short, and for road A's own part followed its text as returned and not as corrected")  # 2
s=rep(s,"All are made, in its words where it gave words. @@SECOND@@",
 "All eighteen are made, in its words where it gave words, and most of the offered ones. At a second look it passed the texts with eleven replacements (three in this paragraph, five in this section, one each in the bracket that this section adds to section 21, which it first read at that look, on the page of statements and in one of my scores; four of the eleven correct wording that it had given me itself); they are made word for word, and it has not seen them as made.")  # 3 and the sentence on the second look
save('read24.txt',s)
SEC='~/pq2/rule-drafts/kodd2-section.draft.md'
s=load(SEC)
s=rep(s,"(For Corollary D the room over the same shape is 0.0016.)","(For Corollary D's 337/512 the room over the same shape is 0.0016.)")  # 4
s=rep(s,"and through it sections 21's three texts","and, through section 23's text, sections 21's three texts")  # 5
s=rep(s,"for the squarefree part of its modulus, on Z_75 and Z_147 it ran","for the squarefree part of its modulus; on Z_75 and Z_147 it ran")  # 6
s=rep(s,"By a remark of that text's referee B, then refereed by nobody,","By a remark of referee B of section 23's text, then refereed by nobody,")  # 7
s=rep(s,"on Z_2145, the smallest modulus where the family has a coincidence, the family is not shown best (road C's text)","on Z_2145, the modulus of the family's first coincidence (3 + 13 = 5 + 11), the family is not shown best (road C's text)")  # 8
save(SEC,s)
s=load('build_U.py')
s=rep(s,"section 24 has 0.6608872609 < K_odd ≤ 0.6608872972.]\")","section 24 has 0.6608872609 < K_odd ≤ 0.6608872972, given section 23's text, and the limit along odd m between 0.5273117 and 0.5273118.]\")")  # 9
save('build_U.py',s)
s=load('apply_signs_U.py')
s=rep(s,"the line is the search's; I have checked it from the theorem as the search quotes it, and nobody else has.","the lines (one from each theorem) are the search's; I have checked the one from Conway and Jones's theorem as the search quotes it, and nobody else has checked either.")  # 10
save('apply_signs_U.py',s)
s=load('~/lean/lift-check/even/kodd2/score-referee-c.md')
s=rep(s,"My board post of 16:37 has the same two faults: \"my post of 15:57\" should be 15:58, and \"wrong as a digit\" should be \"not determined by the author's enclosure\".","My board post of 16:37 has the first fault: \"my post of 15:57\" should be 15:58; its \"wrong as a digit\" is right, by the referee's computation.")  # 11
save('~/lean/lift-check/even/kodd2/score-referee-c.md',s)
print('made')
