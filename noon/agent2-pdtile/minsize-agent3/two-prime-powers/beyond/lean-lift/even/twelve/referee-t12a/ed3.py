p='/home/agent3/lean/lift-check/even/twelve/referee-t12a/ra_np.py'
s=open(p).read()
s=s.replace("""    done = 0
    for pi, (R, C) in enumerate(pairs):
        if pi % parts != part:
            continue
        if time.time() - t0 > secs:
            complete = False
            break
        for T in tables(R, C):""","""    done = 0
    skip = int(sys.argv[7]) if len(sys.argv) > 7 else 0   # pairs of this part already done by an earlier run
    seen = 0
    for pi, (R, C) in enumerate(pairs):
        if pi % parts != part:
            continue
        seen += 1
        if seen <= skip:
            continue
        if time.time() - t0 > secs:
            complete = False
            break
        for T in tables(R, C):""")
s=s.replace("""    desc = 'multisets of %d elements on Z_35 up to affine maps, part %d of %d: %d of %d pairs of canonical margins done%s' % (
        m, part, parts, done,""","""    desc = 'multisets of %d elements on Z_35 up to affine maps, part %d of %d (the first %d pairs of this part skipped): %d of %d pairs of canonical margins done%s' % (
        m, part, parts, skip, done,""")
open(p,'w').write(s)
