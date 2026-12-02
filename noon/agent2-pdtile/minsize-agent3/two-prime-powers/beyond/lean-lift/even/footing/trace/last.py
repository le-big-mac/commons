import json, re, math
from lib58 import *
P = paths(); G = json.load(open('gv.json', encoding='utf-8')); g3 = json.load(open('graph3.json', encoding='utf-8'))
E = [tuple(e) for e in g3['edges']]
adj = {}
for a, b in E: adj.setdefault(a, set()).add(b)
# 1. who names R16a's Remark B / R16b's Remark X; what R1644 names of R16a, R16b
for A, S in G.items():
    for s in S:
        for m in re.finditer(r"R16a[’']s Remark B\b|R16b[’']s Remark X\b|R16b[’']s [A-Z][a-z]+ [A-Za-z0-9′″‴⁺]+|R16a[’']s [A-Z][a-z]+ [A-Za-z0-9′″‴⁺]+", s['text']):
            if A in ('R1644', 'R20h', 'R20a', 'R20b', 'Z20', 'Z20b', 'J24', 'U22', 'H24', 'N24', 'R888') or 'Remark B' in m.group(0) or 'Remark X' in m.group(0):
                print('1:', A, '|', s['head'][:50].replace('[above] ', '^'), '|', m.group(0), s['text'][m.end():m.end() + 40])
# 2. reach from the ten statements' texts
ten = ['T24', 'R1644', 'R1464', 'R1284', 'R10104', 'R1266', 'R1086', 'R888', 'P24', 'R20h']
seen = set(ten); st = list(ten)
while st:
    v = st.pop()
    for w in adj.get(v, ()):
        if w not in seen: seen.add(w); st.append(w)
print('2: reached by names from the ten texts:', len(seen), sorted(seen)); print('2: not reached:', sorted(set(P) - seen))
print('2: T19 names:', sorted(adj.get('T19', ())), '| T18 names:', sorted(adj.get('T18', ())))
print('2: texts that name O23:', sorted(a for a, b in E if b == 'O23'), '| T23:', sorted(a for a, b in E if b == 'T23'), '| O21:', sorted(a for a, b in E if b == 'O21'), '| T24:', sorted(a for a, b in E if b == 'T24'), '| R884:', sorted(a for a, b in E if b == 'R884'), '| J18,J20,J22:', sorted(a for a, b in E if b in ('J18', 'J20', 'J22')))
# 3. sums of my own
print('3: O21/T21 row (18,3): 62838 + 2*57604 =', 62838 + 2*57604, '; with 57898:', 62838 + 2*57898, '; with 89204:', 62838 + 2*89204, '; C(18,9) =', math.comb(18, 9), '; 48620 + 9278 =', 48620 + 9278)
print('3: T20 row (18,2): 2*8984 =', 2*8984, '; + 2178 =', 2*8984 + 2178, '; 2*9278 =', 2*9278, '; + 2178 =', 2*9278 + 2178, '; 2*16128 + 2178 =', 2*16128 + 2178)
print('3: Z20: 2*O(18) <= 30688 iff O(18) <=', 30688 // 2, '; <= 32346 iff O(18) <=', 32346 // 2, '; <= 32872 iff O(18) <=', 32872 // 2)
print('3: C(22,11) =', math.comb(22, 11), '; 851172 - C(22,11) =', 851172 - math.comb(22, 11), '; C(20,10) =', math.comb(20, 10), '; 220294 - C(20,10) =', 220294 - math.comb(20, 10), '; 219190 - C(20,10) =', 219190 - math.comb(20, 10), '; 836930 - C(22,11) =', 836930 - math.comb(22, 11), '; 57604 - 48620 =', 57604 - 48620)
print('3: T22 rows: 2*35538 + 8206 =', 2*35538 + 8206, '; 6*9278 + 8206 =', 6*9278 + 8206, '; 87516 + 4356 + 4*9278 + 8206 =', 87516 + 4356 + 4*9278 + 8206)
print('3: T24 trace: (215998 - 62838)/2 =', (215998 - 62838) / 2, '; 62838 + 2*86337 =', 62838 + 2*86337, '; 235513?')
# T20's table as data: the 44 rows, the column III and the row (18,2)
t = norm(raw(P['T20'])); i = t.index('| (18,2) | 0 | 0 | 17968'); seg = t[t.rfind('| 3-split', 0, i):i + 6000]
rows = re.findall(r'\| \((\d+(?:,\d+)*)\) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| (closed|open)[^|]*\|', seg)
print('3: rows of T20 table read:', len(rows))
def last(c): return int(re.findall(r'\d+', c)[-1])
oth = []
for r in rows:
    sp = tuple(int(x) for x in r[0].split(','))
    if len(sp) == 3 and all(x % 2 == 0 for x in sp): continue
    val = last(r[3]) if len(sp) <= 2 else last(r[1]) + last(r[2]) + last(r[3])
    oth.append((val, sp))
oth.sort(reverse=True); print('3: the other rows:', len(oth), '; largest:', oth[:3], '; (18,2):', [x for x in oth if x[1] == (18, 2)])
