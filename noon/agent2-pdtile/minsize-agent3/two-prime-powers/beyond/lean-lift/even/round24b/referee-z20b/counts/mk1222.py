# mk1222.py -- a start for sixteen elements with 3-split (12,2,2): 3 K12 + two pairs, K12 the class of twelve with |Z| = 144
# met by walk-c12-945-1 (on Z_945), on Z_2835
K12 = [28, 63, 73, 182, 182, 357, 357, 432, 435, 483, 627, 840]
C = [3 * b for b in K12] + [1, 1, 2, 2]
open('start1222-2835.txt', 'w').write(repr((2835, C)) + '\n'); print(C)
