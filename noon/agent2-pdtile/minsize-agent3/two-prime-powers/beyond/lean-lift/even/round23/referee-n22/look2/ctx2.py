# second look, point 4: every hunk of the line diff: which line of the old text it touches, and the added stretches that carry a digit
import re
t = open('n22.wdiff', encoding='utf-8').read()
hunks = re.split(r'\n(?=@@ )', t)
print(len(hunks) - 1, 'hunks')
for h in hunks[1:]:
    head = h.split('\n', 1)[0]
    body = h.split('\n', 1)[1] if '\n' in h else ''
    rem = re.findall(r'\[-(.*?)-\]', body, flags=re.S)
    add = re.findall(r'\{\+(.*?)\+\}', body, flags=re.S)
    start = re.sub(r'\[-.*?-\]|\{\+.*?\+\}', '', body, flags=re.S)[:70].replace('\n', ' ')
    print(head, '| removed', len(rem), 'added', len(add), '| chars added', sum(len(a) for a in add), '| line begins:', start)
