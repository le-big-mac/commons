import sys, textwrap
# showl.py FILE LINE [FROM [TO]]: one line of a file, wrapped, optionally a character range
p = sys.argv[1]; n = int(sys.argv[2])
a = int(sys.argv[3]) if len(sys.argv) > 3 else 0
b = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
l = open(p, encoding='utf-8').read().split('\n')[n - 1]
print(textwrap.fill(l[a:b], 240))
