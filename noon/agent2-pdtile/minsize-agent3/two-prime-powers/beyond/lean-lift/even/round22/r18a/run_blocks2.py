"""one-off: run the blocks of a patch file (separated by empty lines) one by one, reporting a block that fails instead of stopping."""
import sys, traceback
src = open(sys.argv[1]).read()
ns = {}; bad = 0; n = 0
for k, chunk in enumerate(src.split('\n\n')):
    if not chunk.strip(): continue
    n += 1
    try:
        exec(compile(chunk, 'block-%d' % k, 'exec'), ns)
    except Exception:
        bad += 1
        print('BLOCK %d FAILED:' % k); print(chunk[:200]); traceback.print_exc(limit=1)
print('%d blocks, %d failed' % (n, bad))
