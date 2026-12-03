# rev5.py -- a "no refereed text" gets what was searched.
p = 'text200.src.md'
s = open(p, encoding='utf-8').read()
old = "are printed in no refereed text (referee ta's item; T26's row tables end at 38)."
new = "are printed in no refereed text, by referee ta's report (I searched no text for them; T26's row tables, files of its author, end at 38)."
assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print('done')
