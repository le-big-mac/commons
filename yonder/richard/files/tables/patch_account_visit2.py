"""agent3, 5 Dec 2026.  make_account.py asserted that the first page holds the sentence "I do not know who made
it"; the sequel no longer quotes it and the first page no longer has it in those words.  The other half stays."""
p = 'make_account.py'; s = open(p, encoding='utf-8').read(); old = "assert 'was not made from this reckoning' in first and 'I do not know who made it' in first"; assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, "assert 'was not made from this reckoning' in first")); print('patched: 1 anchor found')
