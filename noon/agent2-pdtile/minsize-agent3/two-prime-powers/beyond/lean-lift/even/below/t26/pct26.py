# pct26.py : the rooms in per cent of the bound (for the two percentages of part 0)
import core26
inp = core26.read_inputs()
full, env = core26.build(inp, upto=38, keep_rows=False)
for m in range(26, 39, 2):
    r = full[m]
    print('%d: room %d of %d = %.3f per cent' % (m, r['limit'] - r['X'], r['limit'], 100.0 * (r['limit'] - r['X']) / r['limit']))
