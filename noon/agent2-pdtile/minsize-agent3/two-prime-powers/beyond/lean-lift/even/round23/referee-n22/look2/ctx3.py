import re
t = open('n22.wdiff', encoding='utf-8').read()
hunks = re.split(r'\n(?=@@ )', t)
for h in hunks[1:]:
    head = h.split('\n', 1)[0]
    if head.startswith('@@ -170 ') or head.startswith('@@ -302,2') or head.startswith('@@ -261 ') or head.startswith('@@ -29 ') or head.startswith('@@ -309 '):
        body = h.split('\n', 1)[1]
        print(head[:20])
        for m in re.finditer(r'\[-(.*?)-\]|\{\+(.*?)\+\}', body, flags=re.S):
            a = max(0, m.start() - 60)
            print('   ', body[a:m.end()].replace('\n', ' ')[:420])
