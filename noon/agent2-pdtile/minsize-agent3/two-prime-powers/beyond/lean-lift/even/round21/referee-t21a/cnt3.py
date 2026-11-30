# Third look: how often each stretch (one per line of the file given) stands in the text after the last replacements.
import sys
T = open('/home/agent3/lean/lift-check/even/round21/t21/result.after-last-replacements.md', encoding='utf-8').read()
for s in open(sys.argv[1], encoding='utf-8').read().split('\n'):
    if s:
        print(T.count(s), "x :", s[:120])
