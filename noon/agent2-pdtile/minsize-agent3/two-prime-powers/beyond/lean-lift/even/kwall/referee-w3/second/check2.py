# Second look. (A) every row of my own table at kappa-bar = 0.226173267 and at the program's 0.226173266014;
# (B) the numbers of the remarks on the optional points; (C) quotations against their sources; (D) section 9, old and new wording.
import sys, re
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kwall/referee-w3/main')
from fractions import Fraction as Fr
import mytable as T
K = '/home/agent3/lean/lift-check/even/kwall/'
E = '/home/agent3/lean/lift-check/even/'
k_, out, nR, nrows, big, res = T.solve(X=T.XB, xif=T.xi, Ubig=T.U1)
print("(A) rows:", len(res), " exact kappa* = max over rows of min(own fixed point of R, P) = 0.%015d... at row %s" % (k_*10**15, res[0][1]))
for name, kb in (("0.226173266", Fr(226173266, 10**9)), ("0.226173266014", Fr(226173266014, 10**12)), ("0.226173267", Fr(226173267, 10**9))):
    fl = [z[1] for z in res if min(z[2]+z[3]+z[4]*kb+z[5]*(1+kb), z[8]) > kb]
    nRs = sum(1 for z in res if z[2]+z[3]+z[4]*kb+z[5]*(1+kb) < z[8])
    print("    at kappa = %s: rows that do not pass: %d %s ; rows where R is the smaller: %d" % (name, len(fl), fl[:3], nRs))
print("    largest slope c1c2 + g over all rows: %.6f" % float(max(z[4]+z[5] for z in res)))
kb = Fr(226173267, 10**9); z = [z for z in res if z[1] == (10, 10)][0]
print("    row (10,10): R(0.226173267) - 0.226173267 = %.3e ; P = %.6f" % (float(z[2]+z[3]+z[4]*kb+z[5]*(1+kb) - kb), float(z[8])))
# six-place columns at kappa* exact, at the program's value and at kappa-bar: any printed digit differs?
kp = Fr(226173266014, 10**12); nd = 0
for z in res:
    a = [float(z[2]+z[3]+z[4]*kk+z[5]*(1+kk)) for kk in (k_, kp, kb)]
    if len({"%.6f" % v for v in a}) > 1: nd += 1
print("    rows whose R column differs in the six places shown between kappa*, the program's value and kappa-bar:", nd)
print("(B) one allowance (P = Phi + 0.0811091 where U = U_1):")
d = T.U1 + T.U2 - Fr(811091, 10**7); print("    U_1 + U_2 - 0.0811091 = %s = %.7f" % (d, float(d)))
for lab in ((6, 14), (10, 14), (10, 10), (8, 14), (6, 10), (2, 10)):
    z = [z for z in res if z[1] == lab][0]; Rk = z[2]+z[3]+z[4]*k_+z[5]*(1+k_)
    print("    %-9s P %.6f -> %.6f ; R(kappa*) %.6f ; by route %s before, %s after" % (lab, float(z[8]), float(z[8]-d), float(Rk), 'R' if Rk < z[8] else 'P', 'R' if Rk < z[8]-d else 'P'))
print("    rows where R(kappa*) is the smaller, with P lowered by that amount for layers above four:", sum(1 for z in res if z[2]+z[3]+z[4]*k_+z[5]*(1+k_) < z[8] - (d if z[3] == T.U1 else 0)))
print("    0.025008374 + 0.013891468 + 0.0000573171 =", Fr('0.025008374') + Fr('0.013891468') + Fr('0.0000573171') == Fr('0.0389571591'), "; U_2 = %.9f" % float(T.U2))
# ---------- (C) quotations
def norm(s):
    s = s.replace('**', '').replace('`', '')
    s = re.sub(r'\n\s*[-|]\s+', ' ', s); s = re.sub(r'\s*\|\s*', ' ', s)
    return re.sub(r'\s+', ' ', s)
new = open(K + 'w3/result.md').read(); old = open(K + 'w3/result.as-returned.md').read()
rep = norm(open(K + 'report-referee-w3.md').read())
L = new.split('\n')
def quotes(s): return re.findall(r'"([^"]{12,})"', s)
head = L[2]; item = '\n'.join(L[200:210])
for name, block in (("head paragraph", head), ("item of section 3", item)):
    qs = quotes(block); miss = [q for q in qs if norm(q).strip() not in rep]
    print("(C) %s: quotations of 12 characters or more: %d ; not found word for word in my first report: %d" % (name, len(qs), len(miss)))
    for q in miss: print("      NOT FOUND: " + q[:160])
e2 = open(E + 'keven/e2/result.final.md').read(); two = open(E + 'kconst/two/result.md').read()
cred = L[226] + '\n' + L[231] + '\n' + L[232]
for q in quotes(L[231]):
    print("    E2 quotation %-60s in E2's final text: %d time(s)" % (q[:58] + '..', e2.count(q)))
for q in quotes(L[226]):
    print("    second-text quotation %-50s in kconst/two: %d time(s)" % (q[:48] + '..', two.count(q)))
for q in quotes(L[232]):
    print("    in the item 'Mine': %-62s in E2: %d, in my report: %d" % (q[:60] + '..', e2.count(q), int(norm(q) in rep)))
# ---------- (D) section 9
i9 = next(i for i, l in enumerate(L) if l.startswith('## 9.'))
sec = '\n'.join(L[i9:]); ents = re.split(r'\n\*\*(\d+)\. ', sec)
print("(D) entries in section 9:", (len(ents)-1)//2)
for j in range(1, len(ents), 2):
    num, body = ents[j], ents[j+1]
    body = body.split('\n\n**Remarks on')[0].rstrip('\n')
    m = re.search(r'\*Old:\* "(.*?)" \*New:\* "(.*)', body, re.S)
    if not m: print("    entry %s: no quoted old/new pair (%s)" % (num, body[:60].replace('\n', ' '))); continue
    o, n = m.group(1), m.group(2)
    if '" (the new paragraph' in n: n = n.split('" (the new paragraph')[0]
    else: n = n.rstrip(); n = n[:-1] if n.endswith('"') else n
    print("    entry %2s: old wording in the text as returned: %d time(s) ; new wording in the text as it stands (outside section 9): %d time(s)" % (num, old.count(o), '\n'.join(L[:i9]).count(n)))
for s, src, nm in (('**Not tested.**', old, 'returned'), ("**Not tested by MY programs** (for the referee's reach and limits see the item before)**.**", '\n'.join(L[:i9]), 'as it stands')):
    print("    entry 18, %-40s in the text %s: %d time(s)" % (s[:38] + '..', nm, src.count(s)))
for s, f in (("new=max(KE2,r); new=Fr(int(new*10**12)+1,10**12)", K + 'w3/table2.py'), ("checked: max over all rows of min(R(kappa*),P) = 0.226173266 <= kappa* = 0.226173266", K + 'w3/final-B-RP-240-full.out')):
    print("    section 9 on 2.1: %-50s in %s: %d time(s)" % (s[:48] + '..', f.split('/')[-1], open(f).read().count(s)))
