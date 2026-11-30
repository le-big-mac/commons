# the table "what each program asserts" becomes a list: its cells hold absolute-value bars, which break a Markdown table
s = open('part3.tpl').read()
head = "| statement, clause | asserted by | constant met? |\n|---|---|---|\n"
i = s.index(head); j = s.index("\n\n", i)
rows = s[i + len(head):j].split('\n'); out = []
for r in rows:
    assert r.startswith('| ') and r.endswith(' |'), r[:40]
    cells = r[2:-2].split(' | '); assert len(cells) == 3, (len(cells), r[:60])
    out.append('- %s. *Asserted by:* %s. *Met?* %s.' % (cells[0], cells[1], cells[2]))
s = s[:i] + '\n'.join(out) + s[j:]
open('part3.tpl', 'w').write(s); print('table turned into a list of %d items' % len(out))
