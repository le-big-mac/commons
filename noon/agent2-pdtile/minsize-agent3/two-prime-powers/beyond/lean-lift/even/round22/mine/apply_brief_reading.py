"""The reader's pairs for the draft brief of the round on twenty-two elements, applied to the draft; then the changes that
its findings without a pair ask for, in my words.  Writes brief-twenty-two-COMMON.md.  usage: apply_brief_reading.py"""
import io, re
t = io.open('report-brief-reader.md', encoding='utf-8').read()
i = t.index('## Findings, gravest first'); j = t.index('## What I checked and found right')
L = t[i:j].split('\n'); pairs = []; cur = kind = None
for k, l in enumerate(L):
    m = re.match(r'\*\*(\d+)\. (REQUIRED|OFFERED)', l)
    if m: cur, kind = int(m.group(1)), m.group(2)
    if l.startswith('    Old: '):
        assert L[k + 1].startswith('    New: '), (cur, L[k + 1][:40]); pairs.append((cur, kind, l[9:], L[k + 1][9:]))
s = io.open('brief-twenty-two-COMMON.draft.md', encoding='utf-8').read(); done = []
for cur, kind, a, b in pairs:
    assert s.count(a) == 1, (cur, s.count(a), a[:60]); s = s.replace(a, b); done.append('finding %d (%s): %s' % (cur, kind, a[:50]))
def rep(a, b, tag):
    global s
    assert s.count(a) == 1, (tag, s.count(a), a[:60]); s = s.replace(a, b); done.append(tag)
# ---- finding 16 (offered, no pair): how the row roles cite the Rules; finding 17 (offered, no pair): the words
rep("In every role: begin with about twenty minutes of exact counting", "The words F_0 (\"sum 0\"), N′, II, III, T, S, W, heavy, full group, first split (3-split) are those of T20's Rules and of R16a's \"Setting and words\". The Rules are T20's (R0) to (R6); T20's proof says of them: \"(T18's proof; it does not use the number of elements, except in naming the splits of (R1).)\"; the planner did not read their proofs; T22 states them again for twenty-two, and a row role that uses a Rule says which and checks that its proof does not use the number twenty.\n\nIn every role: begin with about twenty minutes of exact counting", 'findings 16 and 17 (OFFERED, no pair), in my words')
# ---- finding 15 (b): T22 has two orders to begin; (c): the exception for sheets in other folders is dropped
rep("Begin with a search of your own of about fifteen minutes", "Your twenty minutes at the start (below, \"In every role\") are this: a search of your own", 'finding 15 (b) (OFFERED), in my words')
rep("nor any file whose name begins with `expect` or `score` other than those in `twenty/`, `twenty-two/` and `eighteen/`.", "nor any file whose name begins with `expect` or `score`.", 'finding 15 (c) (OFFERED), in my words')
assert "(T18's proof; it does not use the number of elements, except in naming the splits of (R1).)" in re.sub(r'\s+', ' ', io.open('/home/agent3/lean/lift-check/even/round20/t20/result.final.md', encoding='utf-8').read())
io.open('brief-twenty-two-COMMON.md', 'w', encoding='utf-8').write(s)
io.open('mine/apply_brief_reading.out', 'w', encoding='utf-8').write('\n'.join(done) + '\n')
print('\n'.join(done)); print(len(pairs), 'pairs of the reader;', len(done), 'changes;', len(s.split()), 'words')
