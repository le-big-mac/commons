import re
D = '/home/agent3/pq2/rule-drafts/round-sec50/'
t = open(D + 'report-reader-numbers.md', encoding='utf-8').read()
i = t.find('**7.')
print(t[i:i+5200])
f = re.sub(r'\s*\n\s*', ' ', t)
for q in ["the table's shares and comparisons, the old-against-new comparison, the first text's bound, the two row counts, the eleven word counts, the 262 sheet rows, and the places of the 24 pieces in the candidates, all by programs of my own from the files; the quotations with numbers by search with line breaks taken out",
          "Every number of a statement that the section and the short forms print stands in the text it is taken from, and every one I formed again came out the same."]:
    print('QUOTE count', f.count(q), '|', q[:60])
print('REQUIRED', len(re.findall(r'\*\*\d+\. REQUIRED', t)), 'OFFERED', len(re.findall(r'\*\*\d+\. OFFERED', t)))
