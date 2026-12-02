import re
D = '/home/agent3/pq2/rule-drafts/round-sec47/'
rep = open(D + 'report-reader-numbers.md', encoding='utf-8').read()
sec = open(D + 'section-47.draft.md', encoding='utf-8').read()
news = re.findall(r'New: ``(.*?)``', rep, flags=re.S)
print(len(news), 'New strings in my first report')
for i, n in enumerate(news):
    print(i, 'in the section' if n in sec else ('in pieces' if n in open(D + 'pieces47.md', encoding='utf-8').read() else 'in index' if n in open(D + 'index-line47.txt', encoding='utf-8').read() else 'in owner' if n in open(D + 'owner-note47.txt', encoding='utf-8').read() else 'NOT as written'), '|', n[:70])
ev = open(D + 'even47.txt', encoding='utf-8').read().rstrip('\n')
m = re.search(r'## The sentence for `@@EVEN47@@`\s+``(.*?)``', rep, flags=re.S)
print('even47.txt equals my sentence:', m is not None and m.group(1) == ev)
