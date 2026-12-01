# DIFF-F: every stretch of words of the text as returned that does not stand (in order) in the text as at the second look.
import difflib, re, time
t0 = time.time()
old = open('../o23/result.as-returned.md', encoding='utf-8').read()
new = open('../o23/result.as-at-second-look.md', encoding='utf-8').read()
a = re.findall(r'\S+', old); b = re.findall(r'\S+', new)
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
nrem = 0; nstretch = 0
for t, a1, a2, b1, b2 in sm.get_opcodes():
    if t in ('delete', 'replace'):
        nstretch += 1; nrem += a2 - a1
        print('[%s] old words %d-%d after "...%s":\n    OLD {%s}\n    NEW {%s}' % (
            t, a1, a2, ' '.join(a[max(0, a1 - 8):a1]), ' '.join(a[a1:a2])[:600], (' '.join(b[b1:b2])[:300] + (' ...(%d words)' % (b2 - b1) if b2 - b1 > 40 else ''))))
print('words: old %d, new %d; stretches of old words removed or replaced: %d, old words in them: %d; seconds %.0f' % (len(a), len(b), nstretch, nrem, time.time() - t0))
