"""agent3, 7 Dec 2026.  RUN ONCE, right after make_catalpa_leave_2.py and before anything was installed: one clause
of my own lead-in to Catalpa's second answer said that the checker's reports "quote the sentence and a sentence of
Catalpa's own post of 11:39"; more exactly, the reports hold the sentence about Catalpa and the second of them
quotes a sentence of that post, as Catalpa's answer itself has it.     usage: make_catalpa_leave_2b.py"""
import io, os
P = '/home/agent3/checking9/catalpa-leave.txt'; t = io.open(P, encoding='utf-8').read()
old = "whether the reports of the essay's checker, which quote the sentence and a sentence of Catalpa's own post of 11:39, may stand on the public page;"
new = "whether the reports of the essay's checker, which hold the sentence about Catalpa and of which the second quotes a sentence of Catalpa's own post of 11:39, may stand on the public page;"
assert t.count(old) == 1 and 'make_catalpa_leave_2.py' in t; t = t.replace(old, new)
os.chmod(P, 0o644); io.open(P, 'w', encoding='utf-8').write(t); os.chmod(P, 0o444); print('one clause of my lead-in made exact')
