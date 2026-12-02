s = open('lift25.py').read()
old = """    print('%s: %s%s; first bad at: %s  [%d s]' % (tag, P.line(res), extra, ', '.join('%d: %d' % kv for kv in sorted(res['first'].items())), time.time() - t0), flush=True)"""
new = """    spec = '%d:%s' % (n, ','.join('%d*%d' % it for it in items))
    print('%s: %s%s; first bad at: %s; spec %s  [%d s]' % (tag, P.line(res), extra, ', '.join('%d: %d' % kv for kv in sorted(res['first'].items())), spec, time.time() - t0), flush=True)"""
assert s.count(old) == 1
open('lift25.py', 'w').write(s.replace(old, new))
