s = open('edit_after_second_look.py', encoding='utf-8').read()
old = '"    - Whose sentence: " + whose + ".",'
new = '"    - Whose sentence: " + whose + ("" if whose.endswith((".", "\\"", ")")) else "."),'
assert s.count(old) == 1
open('edit_after_second_look.py', 'w', encoding='utf-8').write(s.replace(old, new)); print("fixed")
