"""Role R8: the last replacements in result.md after the referees' second looks.  Reads the blocks of last-replacements.txt
and last-uptodate.txt (#### name / <<<< / Old / ==== / New / >>>>), ASSERTS for each that Old stands exactly once in the text
at the moment it is applied, replaces it; brings the sentence on the times up to date; appends last-section.md."""
import re, datetime
t = open('result.md').read()
assert t == open('result.as-at-second-look.md').read(), 'result.md is not the text of the second looks'
def blocks(name):
    out = []; cur = None; mode = None
    for line in open(name).read().split('\n'):
        if line.startswith('#### '): cur = {'name': line[5:], 'old': [], 'new': []}; mode = None
        elif line == '<<<<': mode = 'old'
        elif line == '====': mode = 'new'
        elif line == '>>>>': out.append((cur['name'], '\n'.join(cur['old']), '\n'.join(cur['new']))); cur = None; mode = None
        elif mode: cur[mode].append(line)
    return out
done = []
for f in ('last-replacements.txt', 'last-uptodate.txt'):
    for name, old, new in blocks(f):
        n = t.count(old)
        assert n == 1, (f, name, n, old[:70])
        t = t.replace(old, new); done.append(name)
start = open('started-last-replacements.txt').read().strip()[11:16]
now = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M')
pat = r'(revised after the reports between \d\d:\d\d and \d\d:\d\d UTC of the same day) \(by command\)\.'
assert len(re.findall(pat, t)) == 1
t = re.sub(pat, r'\1; the last replacements after the second looks were made between %s and %s UTC (by command).' % (start, now), t)
q = open('pairsref2.out').read().split('\n')[0]
m = re.search(r"(n_X, n_Y, n_Z = .*?four equal signs on Z: \d+ of \d+)", q); assert m and q.startswith('Z_4725 ')
sec = open('last-section.md').read()
for k, v in (('XXXS', start), ('XXXN', now), ('XXXQ', m.group(1))):
    assert sec.count(k) == 1, k; sec = sec.replace(k, v)
t = t.rstrip('\n') + '\n' + sec
assert 'XXX' not in t
open('result.md', 'w').write(t)
print(len(done), 'replacements made, each Old found exactly once:'); print('; '.join(done)); print(len(t), 'characters')
