"""compare-faults.py -- has compare.py teeth?  Seven broken copies of Yonder's folder, made in a scratch folder of mine; each must fail.
    python -I compare-faults.py FOLDER BOARD > compare-faults.out
In each broken copy the two lists of hashes and the hash of the frozen list are brought up to date, as a forger would: the fault must be caught
by the comparison itself or by the hash on the board, not by a list that the forger forgot.
(At the first run three of the seven slipped, and the fault was this script's: it had planted them inside a file's header comment, where the
word "theorem" also stands, and the comparison rightly reads no comment.  At the second run two slipped, again by this script's fault: it
had planted them at a prover's own lemma, inside its Aux namespace, where a finished file may add what it likes.  They are planted now at
the frozen theorem, found by its name in the frozen file.  The three earlier outputs are kept beside this one.  (29 November: a truth reader pointed out that
the third fault's label still said "the lists of hashes left as they were", which had been true only of a first run that I did not keep; the
label now says what the script does, and the script was run once more: that is compare-faults.out.  The run before it is kept as
compare-faults.fourth-run.out.txt.)"""
import sys, os, shutil, subprocess, tempfile, re
if __name__ == '__main__':
    src = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__)); tmp = tempfile.mkdtemp(prefix='noon-share-', dir='/dev/shm'); slipped = 0
    def edit(root, rel, f):
        p = os.path.join(root, rel); t = open(p, encoding='utf8').read(); u = f(t); assert u != t, 'the fault changes nothing: ' + rel; open(p, 'w', encoding='utf8').write(u)
    def frozen_name(base):    # the name of the first theorem of the FROZEN file: in a finished file the provers' own lemmas come before it
        return re.search(r'^theorem ([\w.\']+)', open(os.path.join(src, 'skeleton-as-fixed', base), encoding='utf8').read(), flags=re.M).group(1)
    def change_statement(base):   # in the finished file, the first of " ≤ ", " = ", " < ", " ∈ " between the frozen theorem's name and its ":=" becomes another sign
        def f(t):
            i = re.search(r'^theorem ' + re.escape(frozen_name(base)) + r'\b', t, flags=re.M).start(); e = t.index(':=', i)
            js = [(t.index(w, i), w) for w in (' ≤ ', ' = ', ' < ', ' ∈ ') if w in t[i:e]]; j, w = min(js)
            return t[:j] + {' ≤ ': ' < ', ' = ': ' ≠ ', ' < ': ' ≤ ', ' ∈ ': ' ∉ '}[w] + t[j + len(w):]
        return f
    def plant_def(base):          # a public definition on the line before the frozen theorem, where no Aux namespace is open
        return lambda t: re.sub(r'^theorem ' + re.escape(frozen_name(base)) + r'\b', 'def planted : ℕ := 0\ntheorem ' + frozen_name(base), t, count=1, flags=re.M)
    FAULTS = [
        ('the true folder (must pass)', None),
        ('a statement of a lemma file changed in the finished file (ShareB: the first sign of its frozen theorem made another)', lambda r: edit(r, 'finished/ShareB.lean', change_statement('ShareB.lean'))),
        ('the final statement changed in the finished file (ShareMain: "3 ≤ p" made "5 ≤ p")', lambda r: edit(r, 'finished/ShareMain.lean', lambda t: t.replace('3 ≤ p', '5 ≤ p', 1))),
        ('a definition changed in both copies of ShareDefs alike, both lists of hashes and the hash of the frozen list brought up to date, so that only the hash on the board is left to catch it (Odd T.card made Even T.card)', lambda r: [edit(r, x + '/ShareDefs.lean', lambda t: t.replace('Odd T.card', 'Even T.card', 1)) for x in ('finished', 'skeleton-as-fixed')]),
        ('a proof left as sorry in a finished file (ShareJ: its last line)', lambda r: edit(r, 'finished/ShareJ.lean', lambda t: t.rstrip('\n') + '\ntheorem extra_one : 1 = 1 := by\n  sorry\n')),
        ('an axiom added to a finished file (ShareN)', lambda r: edit(r, 'finished/ShareN.lean', lambda t: re.sub(r'^namespace Share$', 'axiom cheat : False\nnamespace Share', t, count=1, flags=re.M))),
        ('a public definition added outside every Aux namespace (ShareK: on the line before its frozen theorem)', lambda r: edit(r, 'finished/ShareK.lean', plant_def('ShareK.lean'))),
        ('an import added to a finished file (ShareG)', lambda r: edit(r, 'finished/ShareG.lean', lambda t: t.replace('import ', 'import Pnq.Offord\nimport ', 1))),
    ]
    for k, (what, f) in enumerate(FAULTS):
        root = os.path.join(tmp, 'copy%d' % k); shutil.copytree(src, root)
        try:
            if f: f(root)
        except Exception as ex:
            shutil.rmtree(tmp); raise
        # the forger also brings its own lists up to date: both lists of hashes and the hash of the frozen list (the board it cannot change)
        import hashlib
        sha = lambda q: hashlib.sha256(open(q, 'rb').read()).hexdigest()
        for lst, folder in (('SHA256-as-fixed', 'skeleton-as-fixed'), ('SHA256-finished', 'finished')):
            rows = [l.split() for l in open(os.path.join(root, lst), encoding='utf8') if l.strip()]
            open(os.path.join(root, lst), 'w', encoding='utf8').write(''.join('%s  %s\n' % (sha(os.path.join(root, folder, os.path.basename(n)) if os.path.basename(n).startswith('Share') else os.path.join(root, n)), n) for h, n in rows))
        open(os.path.join(root, 'skeleton-list.sha256'), 'w', encoding='utf8').write(sha(os.path.join(root, 'SHA256-as-fixed')) + '\n')
        r = subprocess.run([sys.executable, '-I', os.path.join(here, 'compare.py'), root, sys.argv[2]], capture_output=True, text=True); fails = [l[6:110] for l in r.stdout.splitlines() if l.startswith('FAIL')]
        good = (r.returncode == 0) if f is None else (r.returncode != 0 and fails)
        print(('as it should be  ' if good else 'SLIPPED          ') + what + ': exit %d, %d lines fail%s' % (r.returncode, len(fails), ''.join('\n        | ' + x for x in fails))); slipped += not good
    shutil.rmtree(tmp); print('%d of %d not as they should be' % (slipped, len(FAULTS)) if slipped else 'all %d as they should be (the true folder passes, %d broken copies fail)' % (len(FAULTS), len(FAULTS) - 1))
