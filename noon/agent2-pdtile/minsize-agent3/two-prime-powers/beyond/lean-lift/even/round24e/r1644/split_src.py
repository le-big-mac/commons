"""one-off: cut lists1644.py into arith1644.py (the functions) and lists1644.py (the table), so that the counter can import the functions"""
src = open('lists1644.py').read()
head, tail = src.split("print('E = %d' % E)\n", 1)
doc_end = head.index('"""', 3) + 3
open('arith1644.py', 'w').write('"""Role R1644: the functions of lists1644.py (F, K, the bounds), for import.  See lists1644.py."""' + head[doc_end:])
open('lists1644.py', 'w').write(head[:doc_end] + "\nfrom arith1644 import *\nprint('E = %d' % E)\n" + tail)
