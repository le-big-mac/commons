p = 'transits_century.py'; s = open(p, encoding='utf-8').read()
old = "years = [int(r[0]) for r in rows]; assert years == sorted(years) and len(set(rows)) == len(rows), 'rows are not in order or are doubled'"
new = "assert rows[-1] == ('2011', 'Dec', '06') and 'on average thirteen transits each century' in ' '.join(txt.split()) and 'Earth experiences 94 transits of Mercury' in ' '.join(txt.split()); rows = rows[:-1]      # the last match is the date at the page's foot, not a transit\nyears = [int(r[0]) for r in rows]; assert years == sorted(years) and len(set(rows)) == len(rows) == 94 and 1601 <= years[0] and years[-1] <= 2300, 'rows are not in order or are doubled'"
assert s.count(old) == 1; s = s.replace(old, new)
old2 = "sent = [' '.join(s.split()) for s in re.findall(r'[^.]*\\b(?:per century|each century|a century)\\b[^.]*\\.', txt)]"; assert s.count(old2) == 1
s = s.replace(old2, "sent = [' '.join(x.split()) for x in re.findall(r'[^.]*\\b(?:per century|each century|a century)\\b[^.]*\\.', txt)]"); open(p, 'w', encoding='utf-8').write(s); print('patched')
