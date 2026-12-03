# last_r.py after reading the text in place: three clauses made exact
s = open('last_r.py', encoding='utf-8').read()
old = "assert '@@' not in d\n"
assert s.count(old) == 1
new = r'''rep('"both said that the Rules for an even number of elements stand in no text as statements for every number", which neither had said;',
    '"both said that the Rules for an even number of elements stand in no text as statements for every number", which referee rb had not said, and referee ra only of the texts that it had read;')
rep("referee rb's evaluation, its own and read by nobody, formed again by `dpairs_r.py` with the same result)",
    "referee rb's evaluation, by its first report its own and unread, formed again by `dpairs_r.py` with the same result)")
rep('the last clause is changed after its second look, its change 3, in its words: as at the second looks "with that slack"',
    'the last clause is changed after its second look, its change 3, in its words but for the bracket: as at the second looks "with that slack"')
assert '@@' not in d
'''
s = s.replace(old, new)
old2 = "`last_r.py` (builds this text from `result.as-at-second-look.md`;"
assert s.count(old2) == 1
s = s.replace(old2, "`last_r.py` (with `fix_last.py`, `fix_last2.py`, which changed it before its first run and after my reading of the text in place; it builds this text from `result.as-at-second-look.md`;")
old3 = "*Not taken:* a clause on what referee rb's counts reached"
assert s.count(old3) == 1
s = s.replace(old3, "*Sentences outside the numbered changes that I altered:* in part 0 item 1, \"its own and read by nobody\" of referee rb's evaluation of the row (12,12,12) now reads \"by its first report its own and unread\"; the heading of the first revision's tests in part 4 no longer says \"read by nobody\"; the paragraph \"Less sure\" tells the state after the second looks; part 0's list of what the first revision added is headed otherwise. *Not taken:* a clause on what referee rb's counts reached")
open('last_r.py', 'w', encoding='utf-8').write(s)
print('ok')
