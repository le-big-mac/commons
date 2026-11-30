# look2diff.py -- second look: for every paragraph of the text as returned (parts 1 and 2), the paragraph of the revised text
# with the same opening, and what was REMOVED or REPLACED in it (token level); additions are only counted.
import difflib, re, sys
old = open('/home/agent3/lean/lift-check/even/round20/r16a/result.as-returned.md').read().split('\n')
new = open('/home/agent3/lean/lift-check/even/round20/r16a/result.as-at-second-look.md').read().split('\n')
def part(lines, a, b):
    i = next(k for k, l in enumerate(lines) if l.startswith(a)); j = next(k for k, l in enumerate(lines) if l.startswith(b))
    return [l for l in lines[i:j] if l.strip()]
po = part(old, '## 1. What is claimed', '## 3. The tests'); pn = part(new, '## 1. What is claimed', '## 3. The tests')
key = lambda l: l[:28]
newby = {}
for l in pn: newby.setdefault(key(l), []).append(l)
tok = lambda s: re.findall(r'\S+', s)
unchanged = 0; changed = []
for l in po:
    c = newby.get(key(l))
    if not c:
        changed.append((l[:60], 'NO PARAGRAPH WITH THIS OPENING IN THE REVISED TEXT', [])); continue
    m = c[0]
    if m == l: unchanged += 1; continue
    a, b = tok(l), tok(m)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    rem = []; added = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ('delete', 'replace'): rem.append((' '.join(a[i1:i2]), ' '.join(b[j1:j2])[:120]))
        if tag in ('insert', 'replace'): added += j2 - j1
    changed.append((l[:60], 'tokens added: %d' % added, rem))
print("paragraphs of parts 1 and 2 as returned:", len(po), "; word for word the same in the revised text:", unchanged, "; changed:", len(changed))
for head, note, rem in changed:
    print("-", head, "|", note, "| removed or replaced:", rem if rem else "nothing")
