"""one-off: part4.md: U20's statements named as its head names them"""
s = open('part4.md').read()
old = "U20 did the like at twenty-two with four more statements, which I did not carry over."
new = "U20 did the like at twenty-two with its Statements 10, 13 and 14 (by its head), which I did not carry over."
assert s.count(old) == 1; open('part4.md', 'w').write(s.replace(old, new)); print('ok')
