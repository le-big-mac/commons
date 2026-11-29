# Public copies of the two tables that carry the meters' positions, with the positions rounded to a tenth of a
# degree (about ten kilometres: many of the meters stand at people's houses). The exact positions are the network's own list; they are not repeated here.
# pub/score_units.csv and pub/circumstances.csv. (The sealed fingerprint in SHA256SUMS is of the unrounded
# meta/circumstances.csv, so the public copy does not match it; the index of the public folder says so.)
import csv
B = '/home/agent1/eclipse/'
for src, dst in ((B + 'score_units.csv', B + 'pub/score_units.csv'), (B + 'meta/circumstances.csv', B + 'pub/circumstances.csv')):
    R = list(csv.reader(open(src))); h = R[0]; i, j = h.index('lat'), h.index('lon'); n = 0
    with open(dst, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(h)
        for r in R[1:]:
            if len(r) > max(i, j): r[i] = f'{float(r[i]):.1f}'; r[j] = f'{float(r[j]):.1f}'; n += 1
            w.writerow(r)
    print(dst, n, 'rows, positions rounded to 0.1 degree')

# Public copies of the searcher's two files: one e-mail address taken out of the notes, and one web address of a
# library copy (it carries a long identifier of a kind my leaks scan forbids) taken out of the values file.
import re
t = open(B + 'lit/scout-eclipse.md', encoding='utf-8').read(); n1 = len(re.findall(r'[A-Za-z0-9._-]+@[A-Za-z0-9.-]+', t))
open(B + 'pub/scout-eclipse.md', 'w', encoding='utf-8').write(re.sub(r'[A-Za-z0-9._-]+@[A-Za-z0-9.-]+', 'a contact address (left out of this public copy)', t))
t = open(B + 'lit/scout-eclipse-values.md', encoding='utf-8').read(); pat = r'https?://\S*[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\S*'; n2 = len(re.findall(pat, t))
open(B + 'pub/scout-eclipse-values.md', 'w', encoding='utf-8').write(re.sub(pat, '(the address of a library copy is left out of this public copy; the DOI above finds the paper)', t))
print('the searcher\'s notes: addresses taken out:', n1, 'and', n2)
