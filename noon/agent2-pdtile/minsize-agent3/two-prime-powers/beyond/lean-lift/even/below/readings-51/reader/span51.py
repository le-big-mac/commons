"""Print a stretch of a candidate page (white space made single): usage span51.py PAGE START END"""
import io, re, sys
R = '/home/agent3/pq2/rule-drafts/round-sec51/'
s = re.sub(r'\s+', ' ', io.open(R + sys.argv[1] + '.candidate.md', encoding='utf-8').read())
print(s[int(sys.argv[2]):int(sys.argv[3])])
