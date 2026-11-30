import time
from ref18core import analyse
B = [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381]
t = time.time()
r = analyse(B, 2835)
print({k: v for k, v in r.items() if k != 'cls'}, round(time.time() - t, 2), 's')
B2 = [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]
t = time.time()
r = analyse(B2, 2835)
print({k: v for k, v in r.items() if k != 'cls'}, round(time.time() - t, 2), 's')
