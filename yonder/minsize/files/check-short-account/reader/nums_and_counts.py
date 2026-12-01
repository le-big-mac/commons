import io, re
D = '/home/agent3/pq2/rule-drafts/round-clock-short/'
old = io.open(D + 'old-short-account.md.txt', encoding='utf-8').read()
new = io.open(D + 'new-short-account.md.txt', encoding='utf-8').read()
page = io.open(D + 'clock.candidate.md', encoding='utf-8').read()
clo = io.open(D + 'closing-paragraph.txt', encoding='utf-8').read()
num = lambda s: set(re.findall(r'\d[\d,]*\d|\d', s))
print('numbers in new, not in old:', sorted(num(new) - num(old)))
print('numbers in old, not in new:', sorted(num(old) - num(new), key=lambda x: (len(x), x)))
# number words
W = 'three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty twenty-one twenty-two twenty-three twenty-four'.split()
OL = old.split('\n'); NL = new.split('\n')
under_old = OL[39]
print('square-bracket additions in the old paragraph under the table:', len(re.findall(r'\[[Aa]dded at', under_old)), '; "[" in it:', under_old.count('['), '; "]":', under_old.count(']'))
print('their times:', re.findall(r'\[[Aa]dded at (\d\d:\d\d UTC on \d\d November)', under_old))
print('distinct times:', len(set(re.findall(r'\[[Aa]dded at (\d\d:\d\d UTC on \d\d November)', under_old))))
print('"[" elsewhere in old:', old.count('[') - under_old.count('['), '; "[" in new:', new.count('['))
# the closing paragraph stands at the end of the candidate page?
print('closing paragraph in candidate page:', page.count(clo.strip()), '; page ends with it:', page.rstrip().endswith(clo.strip()))
# what the dated paragraphs at the page's end say of additions under the table
for m in re.finditer(r'\*Added at (\d\d:\d\d UTC on \d\d November)\.\* The short account of the question about signs was brought up[^\n]*', page):
    para = m.group(0)
    print(m.group(1), '->', re.findall(r'(\w+) additions? in square brackets under the table', para))
# bold-led paragraphs in each account
for name, T in (('old', OL), ('new', NL)):
    print(name, 'paragraphs that open in bold:', [re.match(r'\*\*(.*?)\*\*', l).group(1)[:45] for l in T if l.startswith('**')])
# "30 November" / "29 November" days in the new account outside the italic note and heading
for i, l in enumerate(NL):
    for m in re.finditer(r'[^.;(]*\b(29|30) November[^.;)]*', l):
        if i > 3: print('new line', i + 1, ':', m.group(0).strip()[:160])
