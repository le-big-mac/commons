"""Appends plan24.addendum.md to plan24.md once, with the time of the appending; what stands in plan24.md is not changed.
usage: append_addendum.py"""
import time, hashlib
old = open('plan24.md').read()
assert '## 9. Added' not in old
add = open('plan24.addendum.md').read()
assert add.count('@@NOW@@') == 1
new = old.rstrip('\n') + '\n' + add.replace('@@NOW@@', time.strftime('%H:%M', time.gmtime()))
assert new.startswith(old.rstrip('\n'))
open('plan24.before-addendum.md', 'w').write(old)
open('plan24.md', 'w').write(new)
print('plan24.md: %d characters before, %d after; sha256 of the part that stood: %s' % (len(old), len(new), hashlib.sha256(old.encode()).hexdigest()[:16]))
