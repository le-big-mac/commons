# how often each candidate stretch stands in the revised text
text = open('/home/agent3/lean/lift-check/even/round21/t21/result.as-at-second-look.md', encoding='utf-8').read()
for s in open('rb2_olds.txt', encoding='utf-8').read().split('\n'):
    if s:
        print("%d time(s): %s" % (text.count(s), s))
