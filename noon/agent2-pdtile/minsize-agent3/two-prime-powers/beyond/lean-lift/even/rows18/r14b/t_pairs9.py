import pairs9, lib18
for n, D in ((2835, [244, 252, 651, 1215, 1647, 1755, 1784, 2598, 2691]), (8505, [7, 77, 171, 3285, 3546, 4185, 5922, 6273, 7299]), (2835, [558, 646, 1355, 1463, 1555, 1599, 1924, 2037, 2381])):
    print(n, pairs9.count9(D, n), lib18.count(sorted(D * 2), n) - 48620)
import time; t = time.time()
for _ in range(20): pairs9.count9([244, 252, 651, 1215, 1647, 1755, 1784, 2598, 2691], 2835)
print((time.time() - t) / 20, 'seconds a count')
