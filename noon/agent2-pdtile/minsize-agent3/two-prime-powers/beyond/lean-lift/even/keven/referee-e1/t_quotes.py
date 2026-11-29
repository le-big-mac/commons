# Second look: every passage in double quotes in the paragraphs that speak of the referee, against the saved report.
import re, sys
rep = open('report-referee-e1.md').read()
norm = lambda s: re.sub(r'\s+', ' ', s.replace('**', ''))
repn = norm(rep)
new = open('e1/result.md').read().split('\n')
old = set(open('e1/result.as-returned.md').read().split('\n'))
added = [ln for ln in new if ln not in old]
sec9 = new.index('## 9. Changes after the referee\'s report')
zone = [ln for ln in new[:sec9] if ln not in old and ('referee' in ln or ln.startswith('    - '))]
tot = hit = 0; misses = []
for ln in zone:
    for q in re.findall(r'"([^"]{12,})"', ln):
        tot += 1
        if norm(q).rstrip('.') in repn or norm(q) in repn: hit += 1
        else: misses.append(q)
print("lines examined:", len(zone), " quoted passages of 12 characters or more:", tot, " found word for word in the saved report:", hit)
for q in misses: print("  NOT FOUND:", q[:230])
