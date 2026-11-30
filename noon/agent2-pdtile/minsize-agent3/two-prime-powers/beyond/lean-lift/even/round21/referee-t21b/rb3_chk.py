# third look: are my replacements in the text as it now stands, word for word; are the old stretches gone
new = open('/home/agent3/lean/lift-check/even/round21/t21/result.after-last-replacements.md', encoding='utf-8').read()
old = open('/home/agent3/lean/lift-check/even/round21/t21/result.as-at-second-look.md', encoding='utf-8').read()
for s in open('rb3_news.txt', encoding='utf-8').read().split('\n'):
    if s:
        print("New: %d time(s) now, %d at the second look: %s" % (new.count(s), old.count(s), s[:70]))
for s in open('rb2_olds.txt', encoding='utf-8').read().split('\n'):
    if s:
        print("Old: %d time(s) now: %s" % (new.count(s), s[:70]))
