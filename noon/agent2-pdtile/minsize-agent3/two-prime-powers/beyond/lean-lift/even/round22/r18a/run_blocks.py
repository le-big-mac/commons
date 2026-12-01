"""one-off: run the blocks of fixtext4.py (separated by empty lines) one by one, reporting a block that fails instead of
stopping, so that a failed replacement can be made by hand."""
import traceback
src = open('fixtext4.py').read()
ns = {}
for k, chunk in enumerate(src.split('\n\n')):
    if not chunk.strip(): continue
    try:
        exec(compile(chunk, 'fixtext4-block-%d' % k, 'exec'), ns)
    except Exception:
        print('BLOCK %d FAILED:' % k)
        print(chunk[:300])
        traceback.print_exc(limit=1)
