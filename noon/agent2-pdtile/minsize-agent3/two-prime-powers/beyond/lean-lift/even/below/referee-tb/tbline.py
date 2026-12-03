# tbline.py FILE LINE [START [LEN]] : print one line of a file (a slice of it)
import sys
p = sys.argv[1]; n = int(sys.argv[2])
a = int(sys.argv[3]) if len(sys.argv) > 3 else 0
l = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
s = open(p, encoding='utf-8').read().split('\n')[n - 1]
print('[line %d, %d characters; from %d]' % (n, len(s), a))
print(s[a:a + l])
