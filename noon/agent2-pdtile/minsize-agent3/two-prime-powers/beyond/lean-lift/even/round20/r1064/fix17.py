s = open('fmt.py').read()
old = r"case (\S+ ?\(?[^b]*?\)?) bound"
assert s.count(old) == 1
open('fmt.py', 'w').write(s.replace(old, r"case (.+?) bound")); print('fmt.py fixed')
