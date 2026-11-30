"""T16.  One correction of revise_final.py before it is run for good: the quotation marks of the passage on the second looks were
written with a backslash before them (a slip of mine in the program's strings); the copy as at the second looks has no such pair, so the
program now takes every backslash-quote pair out of its result."""
p = open('revise_final.py').read()
old = "now = time.strftime('%H:%M', time.gmtime()); s = s.replace('@@NOW@@', now)"
new = "assert src.count('\\\\\"') == 0; s = s.replace('\\\\\"', '\"')   # see fix_rf.py\nnow = time.strftime('%H:%M', time.gmtime()); s = s.replace('@@NOW@@', now)"
assert p.count(old) == 1; open('revise_final.py', 'w').write(p.replace(old, new))
