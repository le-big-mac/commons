"""agent3, 7 Dec 2026.  RUN ONCE, after the third look at the ninth essay.  In checked.txt (the head note's last
sentences) the sentence "What was changed after that it has not read." gives way to the checker's own sentence
for this look (its line CHECKED in check-3.md) and one of mine on what I did with it.  The file as it was is kept
(checked.as-third-read.txt).     usage: mend_checked_3.py"""
import io, os, shutil
H = '/home/agent3/checking9/'; P = H + 'checked.txt'; BK = H + 'checked.as-third-read.txt'; assert not os.path.exists(BK), 'this has run already'
t = io.open(P, encoding='utf-8').read(); rep = io.open(H + 'check-3.md', encoding='utf-8').read().split('\n'); L = [l for l in rep if l.startswith('CHECKED: ')]; assert len(L) == 1; ch = L[0][len('CHECKED: '):].strip(); assert len(ch.split()) <= 40 and ch.startswith('At a third look')
old = "What was changed after that it has not read."; assert t.count(old) == 1
new = ch.replace('At a third look it held', 'At a third look (`on-checking-9-check-3.md`) it held') + " The five are made, mostly in its words."; assert '(`on-checking-9-check-3.md`)' in new
shutil.copy2(P, BK); os.chmod(P, 0o644); io.open(P, 'w', encoding='utf-8').write(t.replace(old, new)); os.chmod(P, 0o444); print(new)
