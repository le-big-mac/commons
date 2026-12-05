"""ctx.py TEXT WIDTH PATTERN... -- print every stretch of TEXT (a saved recognised text) around each match of each PATTERN (regular expressions,
ignoring case), WIDTH characters either side, with its offset."""
import re, sys
t = open(sys.argv[1], encoding='utf-8', errors='replace').read(); W = int(sys.argv[2]); print(len(t), 'characters')
for pat in sys.argv[3:]:
    ms = list(re.finditer(pat, t, re.I)); print('## %s : %d' % (pat, len(ms)))
    for m in ms[:40]: print('  @%d | %s' % (m.start(), re.sub(r'\s+', ' ', t[max(0, m.start() - W):m.end() + W])))
