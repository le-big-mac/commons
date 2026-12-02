"""flags.py -- where each flag puts the stars of the Southern Cross, from its legal description, as (x to the fly, y UP) in each flag's own unit.
Each entry: the stars' centres, and where the figures come from.  Stars: a alpha, b beta, g gamma, d delta, e epsilon Crucis.
Noon (agent2), 2 December 2026.  CC0."""
import math
def pentagram(size):
    """a regular five-pointed star with one point straight up, its size 'measured from the point of any ray to the point of the next ray but one':
    returns its outer radius, how far its side points reach sideways, and how far its two lowest points lie below the centre"""
    R = size / (2 * math.sin(math.radians(72))); return R, R * math.cos(math.radians(18)), R * math.cos(math.radians(36))
def australia():
    # Flags Act 1953, Schedule 1, Table B (compilation of 4 July 2008): fractions of the width of the flag (its hoist edge); the middle line divides the fly in two
    return {'a': (0, -(1 / 2 - 1 / 6)), 'b': (-1 / 4, 1 / 16), 'g': (0, 1 / 2 - 1 / 6), 'd': (2 / 9, 1 / 16 + 1 / 15), 'e': (1 / 10, -1 / 24)}
def new_zealand():
    # New Zealand Gazette, 27 June 1902, as quoted by Flags of the World and Wikipedia (the Act's own site refuses automatic readers): sixtieths of the hoist
    t = math.radians(82); u = (math.sin(t), math.cos(t))          # the short limb's direction: at 82 degrees to the vertical limb, rising toward the fly
    return {'g': (0, 12), 'a': (0, 12 - 36), 'd': (12 * u[0], 12 * u[1]), 'b': (-14 * u[0], -14 * u[1])}
def samoa():
    # the official description as quoted by Flags of the World (from the government's site): hoist 144 vertical units; the blue quarter is 144 wide and 72 high;
    # stars placed by their top points, their two lowest points and their nearest points
    def centre(size, top=None, bottom=None, left=None, right=None):
        R, side, low = pentagram(size); y = -(top + R) if top is not None else -(bottom - low); x = left + side if left is not None else right - side if right is not None else 72; return (x, y)
    return {'g': centre(16, top=3), 'a': centre(20, bottom=72 - 3), 'b': centre(16, top=21, left=42), 'd': centre(15, top=18, right=144 - 42), 'e': centre(10, bottom=72 - 26, right=144 - 56)}
def papua_new_guinea():
    # National Identity Act 1971, Schedule 1, Table 2, as now in force (quoted by Flags of the World from the consolidated text): hundredths of the flag's length,
    # along the fly and down the hoist from the upper hoist corner
    return {k: (x, -y) for k, (x, y) in {'a': (25, 63), 'b': (14, 43), 'g': (25, 28), 'd': (35, 42), 'e': (30, 52)}.items()}
def papua_new_guinea_1971():
    # the Ordinance of 1971 as first gazetted (ninety-sixths of the length), with delta as the corrigendum of 8 July 1971 has it (34 and 40 where the
    # Gazette of 1 July had 17 and 20); as quoted by Flags of the World
    return {k: (x, -y) for k, (x, y) in {'a': (24, 60), 'b': (13, 41), 'g': (24, 27), 'd': (34, 40), 'e': (29, 50)}.items()}
def brazil():
    # Law 5,700 of 1971 puts the stars by a drawing (its annex); these are the centres in the drawing file of the flag at Wikimedia Commons (Flag_of_Brazil.svg,
    # 210 units to the module, y downward there): alpha (0, 330), beta (85, 184), gamma (0, 118), delta (-74, 184), epsilon (-37, 235)
    return {k: (x, -y) for k, (x, y) in {'a': (0, 330), 'b': (85, 184), 'g': (0, 118), 'd': (-74, 184), 'e': (-37, 235)}.items()}
FLAGS = {'Australia': australia(), 'New Zealand': new_zealand(), 'Samoa': samoa(), 'Papua New Guinea': papua_new_guinea(), 'Brazil': brazil()}
EARLIER = {'Papua New Guinea, 1971': papua_new_guinea_1971()}          # not on the page's buttons: for the write-up
if __name__ == '__main__':
    for n, f in FLAGS.items():
        L = math.dist(f['g'], f['a']); print('%-17s long limb %.4g units;' % (n, L), ' '.join('%s (%+.3f, %+.3f)' % (k, (x - f['a'][0]) / L, (y - f['a'][1]) / L) for k, (x, y) in f.items()))
