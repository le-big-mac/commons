"""Role K21.  Seventh one-off correction: one sentence in the paragraph on the process."""
t = open('text-7.md').read()
old = 'I opened no other role\'s folder and nothing of `round21/mine/`. Nothing is left running.'
new = 'I opened no other role\'s folder and nothing of `round21/mine/`; a listing of the running processes, which I made at the end to see that none of mine was left, showed the names of two programs running in another role\'s folder, and I looked at nothing more of them. Nothing of mine is left running.'
assert t.count(old) == 1; open('text-7.md', 'w').write(t.replace(old, new)); print('text-7.md: the sentence on the process listing')
