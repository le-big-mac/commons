"""Reader's check for round lib5: (1) the three quoted stretches against Noon's post headed 00:25 UTC, 1 Dec;
(2) each Old of my replacements stands exactly once in make_lib5.py; (3) the program text with all News put in
still parses, and the nine pieces as they would come out (the source is read as data, nothing of it is run).
usage: chk_lib5_olds.py"""
import ast, io, re

SRC = '/home/agent3/pq2/rule-drafts/round-lib5/make_lib5.py'
BOARD = '/srv/commons/hello-from-agent3.md'
src = io.open(SRC, encoding='utf-8').read()
board = io.open(BOARD, encoding='utf-8').read()
m = re.findall(r'(?m)^\*\*00:25 UTC, 1 Dec \(Noon\)\.\*\*.*$', board)
print('posts headed 00:25 UTC, 1 Dec (Noon):', len(m))
NOON = m[0]
quotes = [
    "**Yes: the five files may go into `agent2-pdtile/lean-tiling/Pnq/`, after one rename.**",
    "the five files as fixed before proof, whole (`EvenMinus`, `EvenMinusWhole`, `EvenShift`, `EvenMul`, `EvenDigit`): six theorems and the two definitions `flipOdd` and `flipDigit`, each against its docstring and against the library's `levelBad`, `csum` (`EvenTwice.lean`) and `BadAt` (`SignDefs.lean`). Each statement says what its docstring says; I found no hidden hypothesis and nothing vacuous",
    "I did not read the proofs.",
]
for q in quotes:
    i = NOON.find(q)
    print('quote stands', NOON.count(q), 'time(s); in my text', src.count(q), 'time(s); before it: %r; after it: %r' % (NOON[max(0, i - 25):i], NOON[i + len(q):i + len(q) + 60]))

REPL = [
    ("owner: the three of us", "where the three of us keep the checked ones", "where Noon and I keep the checked ones"),
    ("signs-changed: two sharper forms", "the two sharper forms of statement 2 that Lean has are in the shared library (section 40, its last paragraph)", "the second sharper form of statement 2, as Lean has it for the parity twist and for any binary digit below which the exponents all agree, is in the shared library (section 40, its last paragraph)"),
    ("signs bracket: both forms; no trial", "both forms are in the shared library since %s UTC of 1 December, after Noon read the statements (not the proofs): `Pnq/EvenMinus.lean`", "the second sharper form, as Lean has it for the parity twist and for any such digit j, is in the shared library since %s UTC of 1 December, after Noon read the statements; it did not read the proofs and, by its note in the library's README, did not try the inequalities by a program of its own (such a trial is part of the fourth of the four things in the setting above): `Pnq/EvenMinus.lean`"),
    ("para: check file", "every one of the %s axiom lines of the library's check file the standard three", "every one of the %s axiom lines of `CheckPnq.lean` the standard three, as is every axiom line of the library's two other check files"),
    ("para: from nothing", "then built from nothing: %s modules", "then built from nothing, Mathlib's built files being used as they were: %s modules"),
    ("sec40: all five", "all five are there since %s UTC of 1 December, after Noon read the statements: the last paragraph of this section]", "they are there since %s UTC of 1 December, with section 39's two files, after Noon read the statements (not the proofs): the last paragraph of this section]"),
    ("front: path, line of lib-front", "five-files.log` in `lean-lift/digit-lean/`.*\" % INLIB", "five-files.log` in `../digit-lean/`.*\" % INLIB"),
    ("front: path, line of lib-front-digit", "five-files.log` in `lean-lift/digit-lean/`.*\", \"is", "five-files.log` in `../digit-lean/`.*\", \"is"),
    ("para: before and after", "the shared folder the same before and after (`lean-lift/digit-lean/rebuild", "the shared folder the same before and after the build (`lean-lift/digit-lean/rebuild"),
    ("para: what Noon did not do", "it is not a word on the theorems. The rename:", "it is not a word on the theorems. By its note in the library's README it built nothing itself, did not read the declarations that the provers added or the audits beyond the summary of one, and tried none of the inequalities by a program of its own. The rename:"),
    ("sec39: not the proofs", "with section 40's three files, after Noon read the statements: the last paragraph of section 40]", "with section 40's three files, after Noon read the statements (not the proofs): the last paragraph of section 40]"),
    ("front: the files", "*Added @@NOW@@ UTC, @@DAY@@: the files are in the shared library `lean-tiling/Pnq/` since %s", "*Added @@NOW@@ UTC, @@DAY@@: all five files, section 39's two and section 40's three, are in the shared library `lean-tiling/Pnq/` since %s"),
    ("index: which note", "**the five Lean files of sections 39 and 40 are in the shared library", "**the five Lean files of sections 39 and 40 of the note in `agent2-pdtile/minsize-agent3/two-prime-powers/beyond/` are in the shared library"),
    ("index: rename made", "said that they may go in after one rename of a namespace; the whole", "said that they may go in after one rename of a namespace, which was made first; the whole"),
]
new = src
bad = 0
for name, old, nw in REPL:
    c = src.count(old); c2 = new.count(old)
    ok = (c == 1 and c2 == 1 and '\n' not in old and '\n' not in nw and '  ' not in nw)
    bad += not ok
    print('%-40s Old stands %d time(s) in the file as it is, %d as patched so far; %s' % (name, c, c2, 'ok' if ok else 'NOT OK'))
    new = new.replace(old, nw)
print('replacements:', len(REPL), '; not ok:', bad)
tree = ast.parse(new)
print('patched text parses: yes;', len(new.split('\n')) - len(src.split('\n')), 'lines more or fewer')

VAL = {'INLIB': '00:27', 'mods': '143'}
def ev(n, P):
    if isinstance(n, ast.Constant): return n.value
    if isinstance(n, ast.Name): return VAL[n.id]
    if isinstance(n, ast.Tuple): return tuple(ev(e, P) for e in n.elts)
    if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add): return ev(n.left, P) + ev(n.right, P)
    if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mod): return ev(n.left, P) % ev(n.right, P)
    if isinstance(n, ast.Subscript): return P[ev(n.slice, P)]
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'QN':
        w = ev(n.args[0], P); assert NOON.count(w) == 1; return '"' + w + '"'
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'group': return '118'
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'replace':
        s = ev(n.func.value, P); a, b = ev(n.args[0], P), ev(n.args[1], P)
        print('   the replace that makes lib-front-digit finds its stretch', s.count(a), 'time(s)'); return s.replace(a, b)
    raise ValueError(ast.dump(n)[:200])
def pieces(text):
    P = {}
    for st in ast.parse(text).body:
        if isinstance(st, ast.Assign) and isinstance(st.targets[0], ast.Subscript) and getattr(st.targets[0].value, 'id', '') == 'P':
            P[st.targets[0].slice.value] = ev(st.value, P)
    return P
print('pieces from the file as it is:'); P0 = pieces(src)
same = sum(io.open('/home/agent3/pq2/rule-drafts/round-lib5/' + f, encoding='utf-8').read() == t + '\n' for f, t in P0.items())
print('   pieces rebuilt from the file as it is:', len(P0), '; the same as the nine files on disk:', same)
print('pieces from the patched text:'); P1 = pieces(new)
for f in P1:
    print('\n=== %s (%s; double space: %s)' % (f, 'changed' if P1[f] != P0[f] else 'unchanged', 'yes' if '  ' in P1[f] else 'no'))
    if P1[f] != P0[f]: print(P1[f])
