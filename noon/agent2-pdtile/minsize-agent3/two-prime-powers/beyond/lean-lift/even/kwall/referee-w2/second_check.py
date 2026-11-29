# Second look: (a) passages given as the referee's words in the head paragraph and in the item of section 3 against the
# report; (b) every entry of section 9: old wording in the text as returned, new wording in the text as it stands.
import re, sys
base = '/home/agent3/lean/lift-check/even/kwall/'
new = open(base + 'w2/result.md').read()
old = open(base + 'w2/result.as-returned.md').read()
rep = open(base + 'report-referee-w2.md').read()
strip = lambda s: s.replace('**', '').replace('*', '')
reps = strip(rep)
body, sec9 = new.split('\n## 9. Changes after the referee\'s report\n')
lines = new.split('\n')
head = lines[2]
item = '\n'.join(l for l in lines if l.startswith('- **By the referee') or l.startswith('    - *'))
print('head paragraph: %d characters; item of section 3: %d characters' % (len(head), len(item)))


def quotes(text):
    # maximal passages between straight double quotes, greedy over nested quotes: try every pair of quote positions
    pos = [i for i, ch in enumerate(text) if ch == '"']
    found, i = [], 0
    while i < len(pos) - 1:
        hit = None
        for j in range(len(pos) - 1, i, -1):
            cand = text[pos[i] + 1:pos[j]]
            if len(cand) > 12 and strip(cand) in reps:
                hit = j
                break
        if hit is None:
            found.append((False, text[pos[i] + 1:pos[i + 1]]))
            i += 1
        else:
            found.append((True, text[pos[i] + 1:pos[hit]]))
            i = hit + 1
    return found


for name, text in (('head', head), ('section 3 item', item)):
    q = quotes(text)
    ok = [c for f, c in q if f]
    bad = [c for f, c in q if not f]
    print(name, ': passages found in the report:', len(ok), ' pieces between quotes not found as such:', len(bad))
    for c in bad:
        print('    NOT FOUND AS SUCH:', repr(c[:160]))

# (b) section 9
entries = sec9.split('\n- *Place:*')[1:]
print('section 9: entries with a place:', len(entries))
nbad = 0
for k, e in enumerate(entries, 1):
    # cut at the next heading of a change
    e = re.split(r'\n\*\*(Required|Offered|Beyond|The|Not|Added)', e)[0]
    if '*Old:* "' not in e or '" *New:* "' not in e:
        print('  entry', k, 'has no old/new pair:', repr(e[:200]))
        nbad += 1
        continue
    place = e.split('*Old:*')[0].strip()
    o = e.split('*Old:* "', 1)[1].split('" *New:* "', 1)[0]
    n = e.split('" *New:* "', 1)[1]
    n = n[:n.rfind('"')]
    in_old, in_new = old.count(o), body.count(n)
    still_old = body.count(o)
    flag = '' if (in_old >= 1 and in_new >= 1) else '   <-- LOOK'
    if flag:
        nbad += 1
    print('  %2d. %-70s old in returned: %d; new in present: %d; old still in present body: %d%s' % (k, place[:70], in_old, in_new, still_old, flag))
    if flag:
        print('       old:', repr(o[:150]), '\n       new:', repr(n[:150]), '... tail:', repr(n[-80:]))
print('entries to look at:', nbad)
for w in ('arbitrary', 'every even n_2', 'n_2 be even', 'is false for', '14 single', '0.019892', '0.018709', '0.020862'):
    print('occurrences of %r in the present body (before section 9): %d' % (w, body.count(w)))
