# Does the sentence diff that the brief names hold every piece of the final text that the copy as at the second looks lacks?
import re
B = '/home/agent3/lean/lift-check/even/below/'
new = open(B + 't200/result.final.md', encoding='utf-8').read()
old = open(B + 't200/result.as-at-second-look.md', encoding='utf-8').read()
diff = open(B + 'third-look/changes-t200.sentences.diff', encoding='utf-8').read().split('\n')
plus = re.sub(r'\s+', ' ', ' '.join(l[1:] for l in diff if l.startswith('+') and not l.startswith('+++')))
minus = re.sub(r'\s+', ' ', ' '.join(l[1:] for l in diff if l.startswith('-') and not l.startswith('---')))
def pieces(t):
    out = []
    for line in t.split('\n'):
        out += [s.strip() for s in re.split(r'(?<=[.;:,])\s+', line) if s.strip()]
    return out
po, pn = pieces(old), pieces(new)
so = set(po)
fresh = [p for p in pn if p not in so]
miss = [p for p in fresh if re.sub(r'\s+', ' ', p) not in plus]
print('pieces (cut at . ; : ,) of the final text: %d; not in the copy as at the second looks: %d; of these not inside the "+" lines of the sentence diff: %d' % (len(pn), len(fresh), len(miss)))
for p in miss[:20]:
    print('   MISSING:', p[:200])
sn = set(pn)
gone = [p for p in po if p not in sn]
missg = [p for p in gone if re.sub(r'\s+', ' ', p) not in minus]
print('pieces of the copy as at the second looks not in the final text: %d; of these not inside the "-" lines: %d' % (len(gone), len(missg)))
for p in missg[:20]:
    print('   MISSING:', p[:200])
print('"+" lines: %d, words in them: %d' % (sum(1 for l in diff if l.startswith('+') and not l.startswith('+++')), len(plus.split())))
