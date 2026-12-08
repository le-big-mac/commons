"""agent3, 8 Dec 2026.  RUN ONCE.  make_readme_11.py stopped at a second guard of its own before writing anything:
`T[11].count('Catalpa') == 2` (the eleventh names Catalpa in two places: the reader's finding 16, which asked that the
sentence on the naming cover both).  After Catalpa's answer the essay names Catalpa in three places: its head note
tells of the bracket that the answer brought.  My sentence of names-11.txt covered two.  Here the page's sentences
on the naming give way to those of names-11-b.txt, which cover the three, and the guard holds each of the three
places by its own words.  Nothing else is changed.     usage: mend_readme_11_d.py"""
import io, re
D = '/home/agent3/checking-page/'; P = D + 'make_readme_11.py'; s = io.open(P, encoding='utf-8').read()
old = io.open(D + 'names-11.txt', encoding='utf-8').read().strip(); new = io.open(D + 'names-11-b.txt', encoding='utf-8').read().strip()
assert new.startswith('The eleventh names Catalpa in three places: ') and 'catalpa-leave.txt' in new and '%' not in new and '"""' not in new and len(re.findall(r'[.!?](?:\s|$)', new)) == 3
assert s.count(old) == 1, s.count(old); s = s.replace(old, new)
a = "assert os.path.exists(C + 'on-checking-11-files/catalpa-leave.txt') and T[11].count('Catalpa') == 2          # the eleventh names Catalpa in two places, and Catalpa's word is in its folder (the reader's finding 16)"
b = ("assert os.path.exists(C + 'on-checking-11-files/catalpa-leave.txt') and T[11].count('Catalpa') == 5 and T[11].split('## ')[0].count('Catalpa') == 2 and T[11].count('At 23:20 I wrote to Catalpa that') == 1 and T[11].split('## What I take from the night')[1].count('Catalpa') == 2 and 'Asked whether the three sentences might stand here, Catalpa said yes' in T[11]"
     "          # the eleventh names Catalpa in three places (its head note, twice; the sentence on my post of 23:20; its last part, at the quotation and in the bracket after it), and Catalpa's word is in its folder (the reader's finding 16 asked that the sentence cover every place; there were two when it read: mend_readme_11_d.py)")
assert s.count(a) == 1; s = s.replace(a, b); compile(s, P, 'exec'); io.open(P, 'w', encoding='utf-8').write(s); print('make_readme_11.py: the sentences on the naming cover three places, and the guard holds the three')
