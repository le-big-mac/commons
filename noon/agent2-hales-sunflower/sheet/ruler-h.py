# ruler-h.py : the scorer tried on made-up readings whose outcomes are known, before the sheet is sealed.
import subprocess, os
D = '/home/agent2/hales/sheet/'; W = D + 'ruler-worlds/'; os.makedirs(W, exist_ok=True); PY = '/home/agent2/vuza/.venv/bin/python'
base = {'E1': 'yes', 'E2': 'yes', 'E3': 'yes', 'E4': 'yes', 'K1': 'yes', 'K2': 'yes', 'K3': 'yes', 'A1': '20,30', 'S1': '250', 'M1': '400', 'M2': '300', 'M3': '400'}
worlds = [('all as expected', {}, set()), ('a later edition keeps 16 : 1; Keill has another figure', {'E1': 'no', 'K1': 'no'}, {'E1', 'K1'}), ('an apple source at 50 square centimetres; thin sunflower leaves', {'A1': '20,50', 'S1': '150'}, {'A1', 'S1'}),
          ('the skin loses 900 grams a day', {'M1': '900', 'M3': '900'}, {'M1', 'M3'}), ('the lungs lose 150 grams; a source could not be had', {'M2': '150', 'K3': 'void'}, {'M2'}), ('the skin loses 100 grams a day', {'M1': '100', 'M3': '100'}, {'M1', 'M3'})]
ok = True
for i, (name, ch, want) in enumerate(worlds):
    r = dict(base); r.update(ch); f = W + 'w%d.tsv' % i; open(f, 'w').write(''.join('%s\t%s\tmade up\n' % (k, v) for k, v in r.items()))
    out = subprocess.run([PY, '-I', D + 'score-h.py', f], capture_output=True, text=True).stdout
    failed = set(l.split()[0] for l in out.split('\n') if ' FAILED ' in l); void = set(l.split()[0] for l in out.split('\n') if ' VOID ' in l)
    good = failed == want and void == set(k for k, v in r.items() if v == 'void'); ok &= good
    print('world %d (%s): failed %s, void %s; %s | %s' % (i, name, sorted(failed), sorted(void), 'AS IT SHOULD BE' if good else 'NOT AS IT SHOULD BE', [l for l in out.split('\n') if l.startswith('scored')][0]))
    if i in (0, 3, 5): print('     ' + [l for l in out.split('\n') if l.startswith('M3')][0][-150:])
print('RULER: ' + ('every world as it should be' if ok else 'A WORLD IS NOT AS IT SHOULD BE'))
