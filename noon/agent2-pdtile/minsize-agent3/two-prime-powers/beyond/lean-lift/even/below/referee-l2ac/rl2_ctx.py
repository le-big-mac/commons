# shows every place of each phrase in a text, line breaks taken out, with its surroundings
# usage: rl2_ctx.py FILE WIDTH phrase phrase ...
import sys
txt = open(sys.argv[1], encoding='utf-8').read()
w = int(sys.argv[2])
flat = ' '.join(txt.split())
# line number of each position in the original, by the same flattening
for ph in sys.argv[3:]:
    p = flat.find(ph)
    n = flat.count(ph)
    print('=== [%s]: %d places' % (ph, n))
    while p >= 0:
        print('   ...' + flat[max(0, p - w):p + len(ph) + w] + '...')
        p = flat.find(ph, p + 1)
