# second look: rbcore.py = rbcount.py as it stands (after patch 4) with the last line "main()" put under a guard,
# so that its functions can be imported; nothing else is changed
s = open('rbcount.py').read().rstrip()
assert s.endswith('\nmain()')
s = s[:-len('main()')] + "if __name__ == '__main__':\n    main()\n"
open('rbcore.py', 'w').write(s)
print('rbcore.py written')
