s = open('assemble.py').read()
i = s.index("\ntext = ''\n")
assert 'whole25b' in s[:i], 'apply fix_asm3.py first'
tail = '''
def wline(f):
    m = re.search(r'seed \\d+: (\\d+) multisets, (\\d+) cuts, no assertion failed', read(f)); assert m, f
    assert os.path.getsize(f[:-4] + '.err') == 0, f
    return '%s multisets in %s cuts' % (m.group(1), m.group(2))

named = read('named.out')
assert named.count('|Pi| = ') == 6 and 'no assertion failed' in named
for tag, val in (('(a)', 10988), ('(b)', 10896), ('(c)', 10896), ('(d)', 10960), ('(e)', 11008), ('(k)', 10896)):
    assert re.search(r'^%s.*\\|Pi\\| = %d;' % (re.escape(tag), val), named, flags=re.M), (tag, val)
assert 'EQUAL' in read('second.out') and read('second.out').count('EQUAL') == 4
assert 'are equal for the' in read('cross.out')
values = dict(METLIST=', '.join(str(x) for x in sorted(set(metlist), reverse=True)), TOTALPAIRS=total_pairs, MAXPIRANDOM=maxpi_random,
              ROWCOUNT=rowcount, MAXSP=maxsp, KNOWNWT=knownwt, KNOWNPI=knownpi, SPEC11=spec11, START=start, END=end, TOTALWITHN=total_withN,
              WHOLE25B=whole25b, SPLIT25B=split25b, NFAM=len(heads), W12=wline('weights-twelve.out'), W12B=wline('weights-twelve-built.out'),
              W16=wline('weights-sixteen.out'))
assert maxpi_random == 10960 and maxsp == 7200 and len(heads) == 9, (maxpi_random, maxsp, len(heads))


def fill(t):
    t = t.replace('@@REMARKL@@', read('parts/remarkL.md').rstrip('\\n'))
    for k, v in values.items(): t = t.replace('@@%s@@' % k, str(v))
    left = re.findall(r'@@[A-Z0-9:._-]+@@', t)
    assert not left, left
    return t


text = ''
for part in ('part0.md', 'part1.md', 'part2.md'):
    text += read('parts/' + part).rstrip('\\n') + '\\n\\n'
text += p3.rstrip('\\n') + '\\n\\n'
for part in ('part4.md', 'part5.md', 'part6.md', 'part7.md'):
    text += read('parts/' + part).rstrip('\\n') + '\\n\\n'
text = fill(text)
open('result.md', 'w').write(text)
short = ''
for part in ('part0.md', 'part1.md', 'short2.md', 'short3.tpl', 'part4.md', 'part5.md', 'part6.md', 'part7.md'):
    short += read('parts/' + part).rstrip('\\n') + '\\n\\n'
short = fill(short)
open('final-message.md', 'w').write(short)
print('result.md written: %d characters, %d lines; final-message.md (parts 2 and 3 shortened): %d characters; pairs of classes in the tables: %d; case numbers met by the families: %s; written at %s' % (
    len(text), text.count('\\n'), len(short), total_pairs, values['METLIST'], end))
'''
open('assemble.py', 'w').write(s[:i] + tail)
