"""Section 52 of the note (3 December 2026): the audit "third look", with dated brackets in section 50, a Files entry,
a row and a sentence on the records' front page, a last note on the clock page and dated additions on the page of
statements.  Built on the texts as posted; writes CANDIDATES in this folder and changes no page.  usage: build_sec52.py [HH:MM]"""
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
    L = load(path).split('\n'); return {l[4:].strip(): L[n + 1] for n, l in enumerate(L) if l.startswith('=== ')}
P51 = pieces('../round-sec51/pieces51.md'); T51 = load('../round-sec51/posted-at.txt').strip(); assert re.fullmatch(r'\d\d:\d\d', T51)
def old51(k): t = P51[k].replace('@@NOW@@', T51); assert '@@' not in t, k; return t.rstrip('\n')
P = pieces('pieces52.md'); assert len(P) == 12, len(P)
P['clock-last'] = P['clock-last'].replace('@@READCLOCK@@', opt('readclock52.txt', '@@READCLOCK@@'))
sec = load('section-52.draft.md').strip(); sec = rep(sec, '@@READ52@@', opt('read52.txt', '@@READ52@@'))
s = load('~/pq2/rule/beyond-up-sets.md'); assert sec.startswith('## 52. Added @@NOW@@ UTC, 3 December:') and '## 52. ' not in s and '## 51. ' in s
s = after(s, 'No person has read any of it; nothing of it is in Lean; and what each author changed after its second looks has been read by nobody.', P['sec50-short'])
s = after(s, 'and each says at its end what it did not read.', P['sec50-once'])
s = after(s, 'and the "Given", the proof above 200 and the credits of the joining text\'s corollary.', P['sec50-notproved'])
s = after(s, 'were written again after the second looks and read by nobody.', P['sec51-nobody'])
s = after(s, '(its own tracing, at its second look, read by nobody; no proof read)', P['sec50-tracing'])
a = '\n## Files\n'; assert s.count(a) == 1; s = s.replace(a, '\n' + sec + '\n' + a)
s = after(s, old51('files'), P['files'])
open('note.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/pq2/even-front.md'); row = P['front-row']; assert row.startswith('| ') and row.endswith(' |') and '\n' not in row and 'below/third-look/' not in s and row.count(' | ') == 1
s = after_line(s, '| In the morning of 3 December: on every modulus, even or odd, the share of bad signings is below 2/√m', [row])
s = after(s, old51('front-head'), P['front-head'])
open('front.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/door/README.md'); assert s.rstrip().endswith('as made, nobody has read them.') and 'section 52 of the second working note' not in s
s = s.rstrip('\n') + '\n\n' + P['clock-last'].rstrip() + '\n'
open('clock.candidate.md', 'w', encoding='utf-8').write(s)
s = load('~/pq2/rule/signs-where-it-stands.md')
s = rep(s, 'sections 9 to 51 of the working note', 'sections 9 to 52 of the working note')
s = after_line(s, '*Changed %s UTC, 3 December: on every Z_n the share of bad signings is below 2/√m' % T51, ['', P['signs-changed']])
s = after(s, 'what each author changed after its second looks is unread.', P['signs-status'])
s = after(s, 'and what each of the eleven authors changed after its second looks is unread.', P['signs-open'])
open('signs.candidate.md', 'w', encoding='utf-8').write(s)
now = sys.argv[1] if len(sys.argv) > 1 else None
for f in ('note', 'front', 'clock', 'signs'):
    t = load(f + '.candidate.md')
    if now:
        assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now); open(f + '.candidate.md', 'w', encoding='utf-8').write(t)
    print(f, len(t.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
print('the section:', len(sec.split()), 'words; the small pieces:', sum(len(v.split()) for v in P.values()), 'words in', len(P), 'pieces')
