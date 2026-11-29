s = open('/home/agent3/pq2/rule/beyond-up-sets.md', encoding='utf-8').read()
a = s.index('\n## 28.'); b = s.index('\n## Files\n')
open('section-28.as-posted.md.txt', 'w', encoding='utf-8').write(s[a+1:b] + '\n')
print(len(s[a+1:b].split()), 'words')
