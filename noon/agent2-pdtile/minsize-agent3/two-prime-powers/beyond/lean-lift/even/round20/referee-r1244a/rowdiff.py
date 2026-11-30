# Which rows of T12's Theorem A (table and proof) differ between the text as returned, as at the second look, and final?
import re, sys
base = '/home/agent3/lean/lift-check/even/twelve/t12/'
def norm(s):
    return ' '.join(s.split())
def table(txt):
    rows = {}
    for line in txt.splitlines():
        m = re.match(r'\|\s*\(([\d,]+)\)\s*\|\s*([\d\*]+)\s*\|\s*([\d\*]+)\s*\|\s*([\d\*]+)\s*\|', line)
        if m and m.group(1) not in rows:
            rows[m.group(1)] = tuple(int(x.strip('*')) for x in m.group(2, 3, 4))
    return rows
def proofrows(txt):
    i = txt.index('**Proof of Theorem A.**')
    j = txt.index('These are the nineteen partitions', i)
    body = txt[i:j]
    items = re.split(r'\n- (?=\()', body)
    out = {}
    for it in items[1:]:
        key = it[:it.index(')') + 1]
        out[key] = norm(it)
    return out, norm(items[0])
T = {}
for name in ['result.as-returned.md', 'result.as-at-second-look.md', 'result.final.md']:
    txt = open(base + name).read()
    T[name] = (table(txt), proofrows(txt))
names = list(T)
print("table rows:", [len(T[n][0]) for n in names])
for a, b in [(names[0], names[1]), (names[1], names[2]), (names[0], names[2])]:
    ta, tb = T[a][0], T[b][0]
    dif = [(k, ta.get(k), tb.get(k)) for k in tb if ta.get(k) != tb.get(k)]
    print("TABLE", a, "->", b, ": rows that differ:", dif)
    pa, pb = T[a][1][0], T[b][1][0]
    dif = [k for k in pb if pa.get(k) != pb.get(k)]
    print("PROOF ROWS", a, "->", b, ": rows whose text differs:", dif, "; opening paragraph equal:", T[a][1][1] == T[b][1][1])
fin = T['result.final.md'][0]
print("final table, by 3-split: II, III, total; II+III:")
for k, v in fin.items():
    print("  (%s): %d + %d = %d ; total %d = sum + 8: %s" % (k, v[0], v[1], v[0] + v[1], v[2], v[2] == v[0] + v[1] + 8))
print("largest II+III:", sorted(((v[0] + v[1]), k) for k, v in fin.items())[-4:])
# the list of Statement O12+ in the text under review, held against the final table
txt = open('/home/agent3/lean/lift-check/even/round20/r1244/result.as-returned.md').read()
st = txt[txt.index('**1. Statement O12'):txt.index('**2. Lemma III12')]
claimed = {}
for m in re.finditer(r'(\d+) for ((?:\([\d,]+\)(?:, )?)+)', st.replace('**', '')):
    for k in re.findall(r'\(([\d,]+)\)', m.group(2)):
        claimed[k] = int(m.group(1))
print("Statement O12+ names", len(claimed), "rows; differing from T12's II+III:", [(k, claimed[k], fin[k][0] + fin[k][1]) for k in claimed if claimed[k] != fin[k][0] + fin[k][1]], "; rows of T12 not named:", [k for k in fin if k not in claimed])
pr = txt[txt.index('**Proof of Statement O12'):txt.index('**Proof of Lemma III12')]
pairs = re.findall(r'\(([\d,]+)\): (\d+)(?: \+ (\d+))?', pr)
bad = []
for k, a, b in pairs:
    if b == '':
        if fin[k][0] + fin[k][1] != int(a): bad.append((k, a))
    elif (int(a), int(b)) != fin[k][:2]: bad.append((k, a, b))
print("proof of Statement O12+ lists", len(pairs), "rows; differing from T12's two columns:", bad)
# my own typed dictionary in o12.py against the file
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r1244a')
import o12
mine = {','.join(map(str, k)): v for k, v in o12.ROW.items()}
print("my ROW dictionary equals T12's final table (two columns):", all(mine[k] == fin[k][:2] for k in fin) and len(mine) == len(fin))
