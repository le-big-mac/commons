"""Second look: (1) the reader's 48 pairs as parsed by the author (findings-reader.json): for each, how often Old and New
stand in the source as it stands now; (2) counts from the three new diffs and time files; (3) quotations of the
section looked up in the twelve reports and in the reader's first report."""
import io, re, json
S = '/home/agent3/pq2/rule-drafts/round-sec52/'
T = '/home/agent3/lean/lift-check/even/below/third-look/'
def rd(p): return io.open(p, encoding='utf-8').read()
J = json.load(io.open(S + 'findings-reader.json', encoding='utf-8'))
print(type(J).__name__, len(J)); 
if isinstance(J, dict): print(list(J.keys())[:10])
item0 = J[0] if isinstance(J, list) else None
print(item0 if item0 is None else {k: (str(v)[:60]) for k, v in item0.items()})
