"""s48.py: the coordinator's section 48 as posted (a single file that the brief of the role names): hits of Z20 / T20's table / (18,2) / Theorem 7, line breaks taken out."""
import re, io
t = re.sub(r'\s+', ' ', io.open('/home/agent3/pq2/rule-drafts/round-sec48/section-48.posted.md.txt', encoding='utf-8').read())
print(len(t), 'chars;', len(t.split()), 'words')
for pat in (r'Z20', r"T20[’']s (?:table|Rules|columns?)", r'\(18,2\)', r'Theorem 7', r'numbers of its table', r'nobody has made it'):
    H = list(re.finditer(pat, t)); print('==', pat, len(H))
    for m in H[:6]: print('   …%s⟦%s⟧%s…' % (t[max(0, m.start() - 220):m.start()], m.group(0), t[m.end():m.end() + 260]))
