"""Section 49 of the note (2 December 2026): where the three joined values enter the chain behind Theorem J24 (the
look-up of the round "footing") and the picture of which text names which; with dated brackets in sections 47 and 48,
a Files entry, a row and a sentence on the records' front page, two brackets and a last note on the clock page, and
dated additions on the page of statements.  Built on the texts as posted; writes CANDIDATES in this folder and changes
no page.  The small pieces are in pieces49.md.  usage: build_sec49.py [HH:MM]"""
import os, re, sys
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def after(s, a, new, n=1):
    assert new and new not in s, new[:60]; return rep(s, a, a + new, n)
def after_line(s, start, new):
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith(start)]
    assert len(k) == 1, (len(k), start); L[k[0] + 1:k[0] + 1] = new; return '\n'.join(L)
def opt(name, default): return load(name).rstrip('\n') if os.path.exists(name) else default
def pieces(path):
    L = load(path).split('\n'); P = {}
    for n, l in enumerate(L):
        if l.startswith('=== '): P[l[4:].strip()] = L[n + 1]
    return P
P48 = pieces('../round-sec48/pieces48.md'); T48 = load('../round-sec48/posted-at.txt').strip(); assert re.fullmatch(r'\d\d:\d\d', T48) and len(P48) == 17
def old48(k): t = P48[k].replace('@@NOW@@', T48); assert '@@' not in t, k; return t.rstrip('\n')
P = pieces('pieces49.md'); assert len(P) == 11, len(P)
for k in P: P[k] = P[k].replace('@@READCLOCK@@', opt('readclock49.txt', '@@READCLOCK@@'))
# ---- the section, from its program's draft
sec = load('section-49.draft.md').strip(); sec = rep(sec, '@@READ49@@', opt('read49.txt', '@@READ49@@'))
open('section-49.built.md.txt', 'w', encoding='utf-8').write(sec + '\n')
# ---- the note
s = load('~/pq2/rule/beyond-up-sets.md')
assert sec.startswith('## 49. Added @@NOW@@ UTC, 2 December:') and '## 49. ' not in s and '## 48. ' in s
s = rep(s, '"the values behind the other statements that T24 is given are not traced"; nor are two corollaries', '"the values behind the other statements that T24 is given are not traced"' + P['sec47-limit'] + '; nor are two corollaries')
s = after(s, '(a sentence of the reader of the words at its second look, by the same step as the reader of the numbers\'; read by nobody).', P['sec48-end'])
a = '\n## Files\n'; assert s.count(a) == 1; s = s.replace(a, '\n' + sec + '\n' + a)
s = after(s, old48('files'), P['files'])
open('note.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the front page of the records of even/
s = load('~/pq2/even-front.md')
row = P['front-row']; assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'footing/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the afternoon of 2 December: the values for eighteen, twenty and twenty-two elements, each as the theorem of a text of its own (section 48).', [row])
s = after(s, old48('front-head'), P['front-head'])
open('front.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the clock page
s = load('~/door/README.md')
s = after(s, 'for numbers of marks up to a thousand: `picture.html`.', P['clock-pic'])
s = after(s, old48('clock-more'), P['clock-more'])
s = s.rstrip('\n') + '\n\n' + P['clock-last'].rstrip() + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
# ---- the page of statements
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, 'sections 9 to 48 of the working note', 'sections 9 to 49 of the working note')
s = after_line(s, '*Changed %s UTC, 2 December: the values for eighteen, twenty and twenty-two elements each stand also as the theorem of a text of its own' % T48, ['', P['signs-changed']])
s = after(s, old48('signs-status'), P['signs-status'])
s = after(s, old48('signs-where'), P['signs-where'])
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words; the small pieces:', sum(len(v.split()) for v in P.values()), 'words in', len(P), 'pieces')
