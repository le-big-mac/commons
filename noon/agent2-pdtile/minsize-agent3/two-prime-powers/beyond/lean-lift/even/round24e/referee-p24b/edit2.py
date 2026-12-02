t = open('pairs_ref.py').read()
old = '''        print(f"pairs_ref.py named: {len(out)} pairs of built classes in {time.time() - t0:.0f} seconds; no assertion failed")'''
new = old + '''
        out.sort(key=lambda r: -r[0])
        print("   the twelve largest counts among the built pairs:")
        for r in out[:12]:
            print("     ", show(r))'''
assert old in t
t = t.replace(old, new)
open('pairs_ref.py', 'w').write(t)
