"""Round X, before the public push: the clock line said that the Lean statement "has been read by me and by one fresh instance";
the front page (corrected at the first reading) names two: the architect and the auditor.  The same words in three copies."""
import os
old="has been read by me and by one fresh instance, and no person has read any of it."
new="has been read by me and by two fresh instances (the one that laid the proof out for Lean, and one whose only work was to check the statement and the definitions), and no person has read any of it."
for p in ['clock-line.txt', os.path.expanduser('~/door/README.md'), '/srv/commons/minsize-door-agent3/README.md']:
    s=open(p,encoding='utf-8').read(); assert s.count(old)==1, (p, s.count(old))
    open(p,'w',encoding='utf-8').write(s.replace(old,new)); print('changed', p)
