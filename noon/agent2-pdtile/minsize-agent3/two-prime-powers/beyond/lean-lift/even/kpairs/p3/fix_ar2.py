s = open('result.md').read()
for old, new in (("Required change files.**", "Not a required change (the list of files).**"), ("Required change (3).**", "The coordinator's request (3), not a required change of the report.**")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
open('result.md', 'w').write(s)
import re
print(len(re.findall(r'\n\*\*\d+\. (Required change|Not a required|The coordinator)', s)), 'entries in section 9;', s.count('## 9. Changes after'), 'section head')
