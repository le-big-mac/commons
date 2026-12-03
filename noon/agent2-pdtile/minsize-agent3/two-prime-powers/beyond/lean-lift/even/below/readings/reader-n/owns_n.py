"""Reader of numbers: the 14 second reports from l1 and n1 on: sentences in which a referee speaks of its own first report."""
import io, re, sys
B = '/home/agent3/lean/lift-check/even/below/'
refs = ['l1a', 'l1b', 'n1a', 'n1b', 't200-ta', 't200-tb', 'l2aa', 'l2ab', 'l2ac', 'l2ba', 'l2bb', 'l2bc', 'ea', 'eb']
pat = re.compile(r"(my own|my first|of mine|is mine|are mine|was mine|mine\b|my report|my slip|my wording|my sentence|my error|my mistake|my fault|I had written|I wrote|my earlier|my change \d+ (?:was|had)|first report)", re.I)
only = sys.argv[1:] 
for r in refs:
    if only and r not in only: continue
    t = io.open(B + 'report-referee-%s-2.md' % r, encoding='utf-8').read()
    i = t.find('## Report'); body = t[i:] if i >= 0 else t
    body = re.sub(r'\s+', ' ', body)
    sents = re.split(r'(?<=[.!?:;])\s+', body)
    hits = [s for s in sents if pat.search(s)]
    print('=== %s : words of the report %d ; sentences with a hit: %d' % (r, len(body.split()), len(hits)))
    for s in hits: print('   -', s[:330])
