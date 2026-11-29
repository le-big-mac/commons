# Fills the marks of apart.template.md (which was named apart.md while the two revision programs worked on it): the table from oddtable.out, the list of sizes recounted from the definition, the reading line.
import io, sys
t = io.open('apart.template.md', encoding='utf-8').read()
tab = [l for l in io.open('oddtable.out', encoding='utf-8').read().splitlines() if l.startswith('|')]
assert len(tab) == 13
t = t.replace('@@TABLE@@', '\n'.join(tab))
d = io.open('check-table-definition.out', encoding='utf-8').read().splitlines()
ms = [l.split()[2] for l in d if 'EQUAL' in l]; assert all('DIFFERENT' not in l for l in d)
assert ms[:3] == ['13', '15', '17'], ms
t = t.replace('m = 13, 15, 17@@DEF19@@', 'm = ' + ', '.join(ms[:-1]) + ' and ' + ms[-1])
read = io.open(sys.argv[1], encoding='utf-8').read().strip()
t = t.replace('@@READ@@', read)
t = t.replace('@@REPORT2@@', sys.argv[3] if len(sys.argv) > 3 else '')
assert '@@' not in t
io.open(sys.argv[2], 'w', encoding='utf-8').write(t)
print(sys.argv[2], len(t.split()), 'words; recounted from the definition:', ms)
