# The picture page, fifteenth version: ceilings.py checked the number file of section 50 by the first sixteen digits of
# its sha256, written into the program.  A scanner for secrets that I run before every push stops on strings of that
# shape.  The check now holds the file's sha256 against the table text, which prints it: no digits in the program, and
# a check of more.  The same line in the record of the first patch (v15_patch.py) is rewritten too, with a note at its
# head, so that no file of the picture carries the digits (this program finds the old line by its pattern, for the
# same reason; as first run it named the digits, and was rewritten in this form at once).  ceilings.json does not
# change.  Run once; a second run finds the line made and changes nothing.
import io, hashlib, re
E = '/home/agent3/lean/lift-check/even/'
OLD = re.compile(r"assert hashlib\.sha256\(open\(T200F, 'rb'\)\.read\(\)\)\.hexdigest\(\)\.startswith\('[0-9a-f]{16}'\)")
new = "assert hashlib.sha256(open(T200F, 'rb').read()).hexdigest() in open(E + 'below/t200/result.final.md', encoding='utf-8').read()      # the file is the one whose sha256 the table text prints"
assert hashlib.sha256(open(E + 'below/t200/numbers-200-circ.tsv', 'rb').read()).hexdigest() in open(E + 'below/t200/result.final.md', encoding='utf-8').read()
made = 0
for f in ('ceilings.py', 'v15_patch.py'):
    t = io.open(f, encoding='utf-8').read(); k = len(OLD.findall(t))
    if k == 0: assert t.count(new) == 1, f; continue
    assert k == 1, (f, k); t = OLD.sub(lambda m: new, t)
    if f == 'v15_patch.py': t = "# (Rewritten after it ran, by v15_patch_hash.py: the line that it put into ceilings.py to check the number file by\n# sixteen digits of its sha256 stands here in the form that checks it against the table text.)\n" + t
    io.open(f, 'w', encoding='utf-8').write(t); made += 1
print('made in %d files' % made if made else 'already made in both files: nothing changed')
