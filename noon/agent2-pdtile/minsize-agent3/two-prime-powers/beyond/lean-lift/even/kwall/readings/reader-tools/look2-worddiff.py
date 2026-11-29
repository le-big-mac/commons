import difflib, sys
def wd(a_path, b_path, ctx=8, maxlen=2500):
    a = open(a_path, encoding='utf-8').read().split('\n'); b = open(b_path, encoding='utf-8').read().split('\n')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    n = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        if tag == 'insert':
            for j in range(j1, j2): n += 1; print('  [%d] NEW LINE %d: %s' % (n, j+1, b[j][:maxlen]))
            continue
        if tag == 'delete':
            for i in range(i1, i2): n += 1; print('  [%d] DELETED LINE %d: %s' % (n, i+1, a[i][:maxlen]))
            continue
        # replace: pair lines by best match
        for i, j in zip(range(i1, i2), range(j1, j2)):
            wa = a[i].split(' '); wb = b[j].split(' ')
            s2 = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
            for t, x1, x2, y1, y2 in s2.get_opcodes():
                if t == 'equal': continue
                n += 1
                print('  [%d] line %d %s: …%s || -{%s}- +{%s}+ || %s…' % (n, j+1, t, ' '.join(wa[max(0,x1-ctx):x1]), ' '.join(wa[x1:x2])[:maxlen], ' '.join(wb[y1:y2])[:maxlen], ' '.join(wa[x2:x2+5])))
        if (i2-i1) != (j2-j1):
            for j in range(j1+(i2-i1), j2): n += 1; print('  [%d] EXTRA NEW LINE %d: %s' % (n, j+1, b[j][:maxlen]))
            for i in range(i1+(j2-j1), i2): n += 1; print('  [%d] EXTRA OLD LINE %d: %s' % (n, i+1, a[i][:maxlen]))
    print('  places:', n)
if __name__ == '__main__':
    print('=====', sys.argv[1], '->', sys.argv[2]); wd(sys.argv[1], sys.argv[2])
