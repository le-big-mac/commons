"""R14b: puts the parts of the text together; the outputs of the programs are copied in by this program (no number typed).
@@name@@ : the file's lines, each cut at 1100 characters (program outputs); a key s1..s7: the last three lines of that search's output.
%%name%% : the file as it is (text)."""
import re, os
def cut(line, w=1100): return line if len(line) <= w else line[:w] + ' …'
def whole(name): return '\n'.join(cut(l.rstrip('\n')) for l in open(name)).rstrip('\n') if os.path.exists(name) else '(no such output: %s)' % name
def last(name, k=3): return '\n'.join(cut(l.rstrip('\n'), 700) for l in open(name).readlines()[-k:]) if os.path.exists(name) else '(no such output: %s)' % name
S = {'s1': 's1-81-5-7.out', 's2': 's2-243-25-7.out', 's3': 's3-notK-81-5-7.out', 's4': 's4-notK-81-5-7.out', 's5': 's5-notK-243-5-7.out', 's6': 's6-not5-81-5-7.out', 's7': 's7-pairs9-81-5-7-11.out'}
text = ''
for part in ('part0.md', 'part1.md', 'part2.md', 'part3.md', 'part4.md'):
    text += open(part).read().rstrip('\n') + '\n\n'
text = re.sub(r'%%([^%]+)%%', lambda m: open(m.group(1)).read().rstrip('\n'), text)
def brief(name):
    L = [l.rstrip('\n') for l in open(name)]
    keep = L[:2] + [l for l in L[2:] if ('bad outside F_0 = ' in l) or (' X_N = ' in l) or ('S_0 outside' in l) or ("N'(B) > 512" in l) or ('S*(C) not empty' in l)]
    return '\n'.join(cut(l) for l in keep)
def brief4(name):
    L = [l.rstrip('\n') for l in open(name)]
    pats = ('bad outside F_0 = ', 'bad outside F_0 under', ' X_N = ', 'S_0 outside', "N'(B) > 512", 'S*(C) not empty', ' U(C) = ', ' V(C) = ', 'V(C) meets', " N'(B) = ", "S_2 + N' = ")
    keep = L[:3] + [l for l in L[4:] if l.startswith('largest met') and any(q in l for q in pats)]
    return '\n'.join(cut(l) for l in keep)
def named(name):
    L = [l.rstrip('\n') for l in open(name)]
    return '\n'.join(cut(l) for l in L if l.startswith('Z_') or l.startswith('seed '))
def times():
    import time, glob
    t0 = min(os.path.getmtime(f) for f in glob.glob('*.py')); f = lambda t: time.strftime('%H:%M UTC', time.gmtime(t))
    return 'Written, searched and tested between %s (the time stamp of my first file) and %s on %s (by command, when this text was put together).' % (f(t0), f(time.time()), time.strftime('%d %B %Y', time.gmtime()))
def maxneither():
    import glob
    vals = []
    for f in glob.glob('test-*.out'):
        for l in open(f):
            m = re.match(r"largest met: neither bad outside F_0 = (\d+)", l)
            if m: vals.append((int(m.group(1)), f))
    v, f = max(vals)
    return '%d outside sum 0, that is %d bad signings (the largest of the lines "neither bad outside F_0" of my test outputs; it stands in `%s`)' % (v, v + 48620, f)
def rep(m):
    key = m.group(1)
    if key == 'maxneither': return maxneither()
    if key == 'times': return times()
    if key.startswith('tail3:'): return last(key[6:], 3)
    if key.startswith('brief4:'): return brief4(key[7:])
    if key.startswith('named:'): return named(key[6:])
    if key.startswith('brief:'): return brief(key[6:])
    if key in S:
        L3 = last(S[key]).split('\n'); return S[key] + ':\n' + L3[0] + '\n' + L3[2]
    return whole(key)
text = re.sub(r'@@([^@\n]+)@@', rep, text)
open('result.md', 'w').write(text)
print(len(text), 'characters;', text.count('\n'), 'lines; placeholders left:', len(re.findall(r'@@|%%', text)))
# the sums of the statements, by command
assert 6006 + 2416 + 272 + 544 == 9238 and 6006 + 2384 + 272 + 544 == 9206 and 6006 + 2280 + 680 == 8966 and 6006 + 2280 + 272 + 426 == 8984
assert 6006 + 2416 + 272 + 288 == 8982 and 48620 + 8982 == 57602 and 8974 + 136 == 9110 and 4 * 572 + 680 == 2968 == 4 * 580 + 648 and 6006 + 2968 == 8974 and 48620 + 8974 == 57594
assert 2 * 3003 == 6006 and 4 * 604 == 2416 and 4 * 596 == 2384 and 4 * 570 == 2280 and 8984 - 6006 == 2978 and 102 + 544 == 646 and 136 + 512 == 648 and 92 + 8 + 2 == 102
import math
assert math.comb(14, 8) == 3003 and 2 * math.comb(10, 6) == 420 and math.comb(18, 9) == 48620
print('the sums of the statements hold (asserted)')
