s = open('after_referee2.py').read()
old = '''rep("`after_referee.py` (it made the changes of §9 and wrote that section),", "`after_referee.py` (it made the changes of §9 and wrote that section), `after_referee2.py` (four corrections of wording in what the first had added),")'''
new = '''old = "`after_referee.py` (it made the changes of §9 and wrote that section),"
assert s.count(old) == 2          # in §8 and in its quotation in §9
s = s.replace(old, "`after_referee.py` (it made the changes of §9 and wrote that section), `after_referee2.py` (corrections of wording in what the first had added),")'''
assert s.count(old) == 1
open('after_referee2.py', 'w').write(s.replace(old, new).replace('"""Four corrections of wording', '"""Corrections of wording'))
