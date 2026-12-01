"""Second look: the sums of T18's columns (its table of Theorem A18), row by row; with the daggered numbers where a row has them."""
import re
rows = []
for line in open('/home/agent3/lean/lift-check/even/round19/t18/result.final.md', encoding='utf-8'):
    m = re.match(r'^\| \((\d+(?:,\d+)*)\) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|\s*$', line)
    if m and len(rows) < 37:
        split = tuple(int(x) for x in m.group(1).split(','))
        def val(s):
            nums = re.findall(r'\d+', s.replace('**', ''))
            return int(nums[-1]) if nums else 0      # the daggered (last) number where there are two
        E, II, III = val(m.group(2)), val(m.group(3)), val(m.group(4))
        rows.append((split, E, II, III, '†' in line))
print('rows read:', len(rows))
out = []
for split, E, II, III, dag in rows:
    z = III if len(split) == 2 else (0 if len(split) == 1 else E + II + III)
    out.append((z, split, dag))
out.sort(reverse=True)
for z, split, dag in out[:12]:
    print('  ', split, z, 'with a row lemma of T18 (dagger)' if dag else '')
