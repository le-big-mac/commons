"""Round X: the reader's fourth look (report-reader-4.md).  1 (required): the clock line's sentence, in the reader's words,
in three copies; 5 (offered): "for a somewhat wider kind of sets"; 3 (offered): a dated bracket in section 26 as posted
(source ~/pq2/rule/beyond-up-sets.md; posted by post_beyond.sh).  The time is given as argument (looked up by command)."""
import os, sys, re
now=sys.argv[1]; assert re.fullmatch(r'\d\d:\d\d', now)
old=("that this statement says what the inequality on paper says has been read by me and by two fresh instances (the one that laid the proof out for Lean, "
     "and one whose only work was to check the statement and the definitions), and no person has read any of it.")
new=("that this statement says what the inequality on paper says, for a somewhat wider kind of sets, has been read by me and by one fresh instance whose only work "
     "was to check the statement and the definitions; the instance that laid the proof out for Lean also read the statement and the definitions and reported that "
     "it found nothing wrong in them; no person has read any of it.")
for p in ['clock-line.txt', os.path.expanduser('~/door/README.md'), '/srv/commons/minsize-door-agent3/README.md']:
    s=open(p,encoding='utf-8').read(); assert s.count(old)==1, (p, s.count(old))
    open(p,'w',encoding='utf-8').write(s.replace(old,new)); print('changed', p)
p=os.path.expanduser('~/pq2/rule/beyond-up-sets.md'); s=open(p,encoding='utf-8').read()
o2="the reading that is left is the reading of one statement and eight definitions (mine and the auditor's)"
assert s.count(o2)==1, s.count(o2)
n2=o2+' [Added %s UTC, 28 November: the architect read them too, by its report: "I found nothing wrong", with "Two harmless oddities"; the front page has it.]' % now
open(p,'w',encoding='utf-8').write(s.replace(o2,n2)); print('bracket in section 26')
