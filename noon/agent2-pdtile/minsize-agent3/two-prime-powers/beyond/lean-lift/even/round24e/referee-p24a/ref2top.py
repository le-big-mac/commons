# Referee, second look: the largest pair of twelve and ten of my run, recounted alone, with its parts.
import ref2p1210 as r
r.one([153, 153, 177, 177, 228, 228, 240, 240, 276, 276, 339, 339], [0, 0, 130, 130, 135, 135, 245, 245, 270, 270], 405, 'my climb, Z_405', True)
r.one([6, 6, 108, 108, 177, 177, 228, 228, 240, 240, 249, 249], [0, 0, 85, 85, 110, 110, 135, 135, 270, 270], 405, 'my climb, Z_405, the pair of the summary line', True)
r.one([129, 129, 258, 258, 321, 321, 330, 330, 369, 369, 492, 492], [260, 260, 270, 270, 280, 280, 405, 405, 540, 540], 1215, 'my climb, Z_1215', True)
for k, st in r.stats.items():
    print(k, st['best'], st['arg'][6:])
print('ref2top.py: no assertion failed')
