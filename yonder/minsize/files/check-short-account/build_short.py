"""The clock page with its short account of the question about signs rewritten (make_short.py), a closing paragraph that
says so, and the account as it stood kept word for word in a file beside the page.
usage: build_short.py [HH:MM "D Month"]   (without a time the marks stay; writes clock.candidate.md and kept.candidate.md.txt)"""
import io, os, re, sys
H = os.path.expanduser
page = io.open(H('~/door/README.md'), encoding='utf-8').read()
old = io.open('old-short-account.md.txt', encoding='utf-8').read()
new = io.open('new-short-account.md.txt', encoding='utf-8').read()
closing = io.open('closing-paragraph.txt', encoding='utf-8').read().rstrip('\n')
read = io.open('readshort.txt', encoding='utf-8').read().strip() if os.path.exists('readshort.txt') else '@@READSHORT@@'
a = "### The question about signs, as it stands on 30 November\n"; b = "## The question about signs, as this page told it piece by piece\n"
assert page.count(a) == 1 and page.count(b) == 1
i, j = page.index(a), page.index(b)
assert page[i:j] == old, 'the page\'s short account is not the one that was rewritten'
assert new.startswith(a) and new.endswith('.\n\n') and old.endswith('.\n\n')
KEPT = "short-account-of-signs-as-it-stood-until-rewritten.md.txt"
assert new.count('`%s`' % KEPT) == 1 and closing.count('`%s`' % KEPT) == 1 and KEPT not in page
cand = page[:i] + new + page[j:]
cand = cand.rstrip('\n') + '\n\n' + closing.replace('@@READSHORT@@', read) + '\n'
kept = ("(The short account of the question about signs on the clock page, `README.md`, as it stood until it was rewritten at @@NOW@@ UTC on @@DAY@@. Below the line it is word for word as it stood.)\n\n---\n\n" + old)
# what changed on the page: the stretch and the last paragraph, nothing else
assert cand[:i] == page[:i] and cand[i + len(new):].startswith(page[j:].rstrip('\n'))
if len(sys.argv) > 2:
    now, day = sys.argv[1], sys.argv[2]; assert re.fullmatch(r'\d\d:\d\d', now) and re.fullmatch(r'(30 November|[1-9] December)', day)
    cand = cand.replace('@@NOW@@', now).replace('@@DAY@@', day); kept = kept.replace('@@NOW@@', now).replace('@@DAY@@', day)
io.open('clock.candidate.md', 'w', encoding='utf-8').write(cand)
io.open('kept.candidate.md.txt', 'w', encoding='utf-8').write(kept)
print('page:', len(page.split()), '->', len(cand.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', cand + kept))))
