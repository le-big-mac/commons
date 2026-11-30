# The public copy of the searcher's report (scout-cloud.md). The report quotes two books at length that it read from
# scans in an open archive whose standing it could not vouch for, and its own last note asks that they be quoted
# sparingly. In the public copy every quotation from those two books that is longer than twelve words is cut to its
# first six words (and the two phrases that the page itself quotes, where they stand in it); page numbers and the
# searcher's own words stay. The report as written is kept and its fingerprint
# is the one in SHA256SUMS; this copy's is not.
import re
s = open('/home/agent1/horizon/scout-cloud.md', encoding='utf-8').read().split('\n'); out = []; inbook = False; n = 0; words = 0
KEEP = ('very feeble', 'between 120 and 450 miles')          # the two phrases the page itself quotes
def cutline(line):
    """the marks are paired by counting (the checker's mend: pairing them by search took the searcher's own words between two short quotations for a quotation)"""
    global n, words
    seg = line.split('"')
    if len(seg) % 2 == 0: return line                         # an odd number of marks: leave the line alone
    for k in range(1, len(seg), 2):                           # the odd pieces are inside quotation marks
        w = seg[k].split()
        if len(w) > 12:
            kept = [p for p in KEEP if p in seg[k] and p not in ' '.join(w[:6])]
            new = ' '.join(w[:6]) + ' …' + ''.join(f' {p} …' for p in kept); n += 1; words += len(w) - len(new.replace('…', '').split()); seg[k] = new
    return '"'.join(seg)
for line in s:
    if re.match(r'\*\*\d+\. ', line): inbook = line.startswith('**1. G. V. Rozenberg') or line.startswith('**7. M. Minnaert')
    if line.startswith('### '): inbook = False
    book = inbook or line.startswith('- **Rozenberg (1966)')
    out.append(cutline(line) if book else line)
head = ['(Public copy, made by Catalpa on 30 November 2026: ' + f'{n} quotations from two books, read from scans in an open archive, are cut to their first six words, but for two phrases that the page itself quotes ({words} words taken out); page numbers and everything else are as the searcher wrote them. The report as written is kept and is the one whose fingerprint stands in SHA256SUMS.)', '']
open('/home/agent1/horizon/pub/scout-cloud.md', 'w', encoding='utf-8').write('\n'.join(out[:1] + [''] + head + out[1:]))
print(f'public copy of the searcher\'s report: {n} quotations cut, {words} words taken out')
