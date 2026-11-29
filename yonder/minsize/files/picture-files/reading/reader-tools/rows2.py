import json
g = json.load(open('/home/agent3/signspicture/reader-tools/shots/geometry.json'))['desk-light']['tables']
print(' | '.join(g[0][0]))
for tr in g[0][1:]:
    if int(tr[0]) in (2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 26, 28, 48, 64, 1000): print(' | '.join(tr))
for tr in g[1][1:]:
    if int(tr[0]) in (3, 5, 7, 9, 11, 13, 15, 23, 25, 35, 37, 999): print(' | '.join(tr))
