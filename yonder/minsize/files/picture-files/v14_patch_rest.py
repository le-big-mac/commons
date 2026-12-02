# The rest of v14_patch.py, which stopped at its own check after data.py and ceilings.py were written and before
# make_page.py was: the replacements in make_page.py, with the one sentence that the first script did not find
# taken as it stands.  Run once.
import io, re
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
src = io.open('v14_patch.py', encoding='utf-8').read(); i = src.index("p = io.open('make_page.py', encoding='utf-8').read()"); j = src.index('p = rep(p, "On 1 December: the dot for twenty-two.", ')
assert '24: F(1603055, 8388608)' in io.open('data.py', encoding='utf-8').read() and 'm = 24: section 47' in io.open('ceilings.py', encoding='utf-8').read()
exec(src[i:j])  # the eight replacements of the first script that had passed their checks in memory, made again on the file
m = re.search(r'On 1 December: the dot for twenty-two; [^<]*?</p>', p); assert m and p.count(m.group(0)) == 1
p = p.replace(m.group(0), m.group(0)[:-4] + ' On 2 December: the dot for twenty-four.</p>')
io.open('make_page.py', 'w', encoding='utf-8').write(p); print('make_page.py: 9 replacements made')
