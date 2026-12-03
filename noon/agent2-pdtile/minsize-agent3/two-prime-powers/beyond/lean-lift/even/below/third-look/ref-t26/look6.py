import re
ROOT = '/home/agent3/lean/lift-check/even/'
B = ROOT + 'below/'
def rd(p): return open(p, encoding='utf-8').read()
d = rd(B + 'third-look/changes-t26.sentences.diff').split('\n')
plus = [l for l in d if l.startswith('+') and not l.startswith('+++')]
minus = [l for l in d if l.startswith('-') and not l.startswith('---')]
print('diff: lines with "+": %d (words %d); with "-": %d' % (len(plus), sum(len(l[1:].split()) for l in plus), len(minus)))
new = rd(B + 't26/result.final.md'); title = new.split('\n')[0]
ta = re.sub(r'\s+', ' ', rd(B + 'report-referee-ta-2.md'))
pieces = ['given the Rules of R with its bound U, the numbers of J, ', 'the values for at most seventeen elements', "the lemma texts' numbers NP(r), NU(r) at divisors prime to 3 for at most twenty-four elements"]
for p in pieces: print('  piece in the final title: %s ; in referee ta\'s offered title: %s   %r' % (p in title, p in ta, p[:60]))
g = title[title.index('given'):title.index(': the table')]
left = g
for p in pieces: left = left.replace(p, ' § ')
print('  what is left of the title\'s "given" clause after the three pieces are taken out:', repr(left))
t19 = rd(ROOT + 'round19/t19/result.final.md').split('\n')
for i, l in enumerate(t19, 1):
    if re.match(r'\s*(?:- )?\*\*Lemma C18', l): print('T19 line %d: %s' % (i, l[:330]))
t18 = rd(ROOT + 'round19/t18/result.final.md').split('\n')
for i, l in enumerate(t18, 1):
    if re.match(r'\s*(?:- )?\*\*Lemma C18', l): print('T18 line %d: %s' % (i, l[:330]))
# part 7 sentence "Mine, unread" in both copies
old = rd(B + 't26/result.as-at-second-look.md')
s = 'Mine, unread: R\'s U in the place of NU'
print('"Mine, unread: R\'s U in the place of NU": final %d, second-look copy %d' % (new.count(s), old.count(s)))
# lengths
t21 = rd(ROOT + 'round21/t21/result.final.md').split('\n')
print('T21 line 18 length:', len(t21[17]), '; the first 700 characters end with:', repr(t21[17][660:700]))
