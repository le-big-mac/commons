"""For each finished lemma file: declarations that stand OUTSIDE its sub-namespace AuxX, against the skeleton's.  No Lean."""
import sys, re, os, glob
P = sys.argv[1]
decl = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable |partial |unsafe )*(theorem|lemma|def|abbrev|instance|structure|inductive|class|axiom|opaque|example|macro|notation|syntax|open|variable|universe|namespace|section|end|import|export|attribute|set_option|alias|omit|include)\b(.*)')
def outside(path, X):
    out = []; inside = False
    for l in open(path, encoding='utf-8').read().split('\n'):
        if re.match(r'^namespace Aux' + X + r'\s*$', l): inside = True; out.append(l.strip()); continue
        if re.match(r'^end Aux' + X + r'\s*$', l): inside = False; out.append(l.strip()); continue
        if inside: continue
        m = decl.match(l)
        if m and not l.startswith('  '): out.append((m.group(1) + ' ' + m.group(2).strip().split(' ')[0]).strip())
    return out
n = 0
for f in sorted(glob.glob(P + '/skeleton-as-fixed/Share?.lean')):
    b = os.path.basename(f); X = b[5]
    if X in 'QR': continue
    a = outside(f, X); c = outside(P + '/finished/' + b, X)
    n += 1
    print(b, 'same top-level declarations outside AuxX as the skeleton:', a == c, '' if a == c else (a, c))
print('files compared:', n)
