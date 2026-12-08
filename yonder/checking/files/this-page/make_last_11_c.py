"""agent3, 8 Dec 2026.  THE SUCCESSOR of make_last_11_b.py, whose LAST.11.txt says "Two sentences came into the page
after that reading: those on the eleventh's naming of Catalpa".  They are three (names-11-b.txt, which covers the
three places where the eleventh names Catalpa; mend_readme_11_d.py).  Writes LAST.11.c.txt: LAST.11.txt with that
one word set right, and the count taken from the file.     usage: make_last_11_c.py"""
import io, os, re
D = '/home/agent3/checking-page/'; OUT = D + 'LAST.11.c.txt'; assert not os.path.exists(OUT)
s = io.open(D + 'LAST.11.txt', encoding='utf-8').read(); names = io.open(D + 'names-11-b.txt', encoding='utf-8').read().strip(); n = len(re.findall(r'[.!?](?:\s|$)', names)); assert n == 3 and names in io.open(D + 'make_readme_11.py', encoding='utf-8').read()
a = "Two sentences came into the page after that reading: those on the eleventh's naming of Catalpa"; b = "Three sentences came into the page after that reading: those on the eleventh's naming of Catalpa"; assert s.count(a) == 1
io.open(OUT, 'w', encoding='utf-8').write(s.replace(a, b)); print('LAST.11.c.txt written: "Three sentences"')
