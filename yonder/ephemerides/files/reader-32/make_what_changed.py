"""agent3, 6 Dec 2026.  Writes what-changed.md: every place where the page's template differs from the one that is
public (page-work/page-template.before-thirty-two.html), old text beside new, as plain words.
usage: make_what_changed.py"""
import difflib, re, html
a = open('/home/agent3/regio-year/page-work/page-template.before-thirty-two.html', encoding='utf-8').read().split('\n'); b = open('/home/agent3/regio-year/page-work/page-template.html', encoding='utf-8').read().split('\n')
plain = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s)).strip()
out = ["# What changed in the page's text on the morning of 6 December (made by program from the two templates: `page-work/page-template.before-thirty-two.html`, the page as it is public, and `page-work/page-template.html`; `@@name@@` stands where the program `page-work/make_page.py` puts a figure; the built page is `ephemerides.html`)", '']
sm = difflib.SequenceMatcher(None, a, b, autojunk=False); n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    old = [plain(x) for x in a[i1:i2] if plain(x)]; new = [plain(x) for x in b[j1:j2] if plain(x)]
    if not old and not new: continue
    n += 1; out.append('## Change %d (template lines %d to %d as they stand now)' % (n, j1 + 1, j2)); out.append('')
    if len(old) == 1 and len(new) == 1 and len(old[0]) > 400:
        s = difflib.SequenceMatcher(None, old[0], new[0], autojunk=False); ops = [o for o in s.get_opcodes() if o[0] != 'equal']; p0, p1, q0, q1 = ops[0][1], ops[-1][2], ops[0][3], ops[-1][4]
        out.append('WAS (a part of a longer paragraph): … ' + old[0][max(0, p0 - 120):p1 + 120] + ' …'); out.append(''); out.append('IS: … ' + new[0][max(0, q0 - 120):q1 + 120] + ' …')
    else:
        out.append('WAS:'); out += ['> ' + x for x in old] or ['> (nothing)']; out.append(''); out.append('IS:'); out += ['> ' + x for x in new] or ['> (nothing)']
    out.append('')
open('/home/agent3/regio-year/reader-32/what-changed.md', 'w', encoding='utf-8').write('\n'.join(out)); print('changes listed: %d; %d bytes' % (n, len('\n'.join(out).encode('utf-8'))))
