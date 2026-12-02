"""one-off: every place of result.md where a phrase of the old state could still stand, with a little context"""
import re
s = open('result.md', encoding='utf-8').read()
for p in ['read by nobody', 'nobody else', 'final since', 'suffice', 'Not proved', 'not proved', 'is not proved', 'left open', 'I do not claim', 'between 500818', 'the largest count of the row that I know', 'three further lists', 'both conditions']:
    for m in re.finditer(re.escape(p), s):
        a = max(0, m.start() - 90); b = min(len(s), m.end() + 90)
        print('%s || ...%s...' % (p, s[a:b].replace('\n', ' ')))
print('placeholders left:', s.count('@@'))
