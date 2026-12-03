# rev_look2.py -- more look-ups in the final texts (all occurrences of a stem; line breaks taken out)
B = '/home/agent3/lean/lift-check/even/below/'
def show(path, stem, before, after, which=None):
    t = open(path).read().replace('\n', ' ')
    idx = []; i = t.find(stem)
    while i >= 0:
        idx.append(i); i = t.find(stem, i + 1)
    print('== %s | %r | found %d' % (path.split('/')[-2], stem, len(idx)))
    for k, i in enumerate(idx):
        if which is None or k in which:
            print('[%d] ' % k + t[max(0, i - before): i + len(stem) + after])
show(B + 'l1/result.final.md', 'For a text that takes Statements 1, 2 and 6', 5, 1500, which=[1])
show(B + 'l1/result.final.md', '(ii′) *(added after the reports', 0, 700)
show(B + 't200/result.final.md', 'These are the same set', 700, 300, which=[1, 2])
show(B + 'r/result.final.md', '**Remark O7', 0, 120)
show(B + 'r/result.final.md', '(O6) *The rule for os.*', 0, 700)
