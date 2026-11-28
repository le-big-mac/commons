# Independent check of the table of Lean names (sec-concord.tex, fourth version):
# (1) which statement each note follows, and whether another statement-like environment stands between;
# (2) for every name in the table: is it declared in one of the files that its note names, inside the namespace it carries;
# (3) which \lean{...} tokens of the notes the table leaves out.
import re, os, glob
SRC = '/home/agent3/paper2/v4-as-sent/'
LIB = '/srv/commons/agent2-pdtile/lean-tiling/Pnq/'
ROOT = '/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/lean-lift/root-lean/'
lean = {}
for f in glob.glob(LIB + '*.lean') + glob.glob(ROOT + 'Root*.lean'):
    if f.endswith('.as-fixed.lean'): continue
    lean[os.path.basename(f)] = open(f, encoding='utf-8').read()
def decls(text):
    """yield (full namespace path, short name) for every theorem/lemma/def, tracking namespace ... end"""
    stack = []
    out = []
    for line in text.split('\n'):
        m = re.match(r'\s*namespace\s+([A-Za-z0-9_.\']+)', line)
        if m: stack.append(m.group(1)); continue
        m = re.match(r'\s*end\s+([A-Za-z0-9_.\']+)\s*$', line)
        if m and stack and stack[-1] == m.group(1): stack.pop(); continue
        m = re.match(r'\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(theorem|lemma|def|abbrev)\s+([A-Za-z0-9_.\']+)', line)
        if m: out.append(('.'.join(stack + [m.group(2)]), m.group(2).split('.')[-1], m.group(1)))
    return out
D = {fn: decls(t) for fn, t in lean.items()}
table = open(SRC + 'sec-concord.tex', encoding='utf-8').read()
rows_table = re.findall(r'^(\w+)~\\ref\{([^}]*)\} & (.*?) & (.*?)\\\\$', table, flags=re.M)
print('rows in the table:', len(rows_table))
STAT = r'\\begin\{(theorem|lemma|proposition|corollary|remark|definition)\}'
k = 0; bad_assign = 0; n_names = 0; n_in_named_file = 0; n_ns_ok = 0; problems = []; left_out = []
for f in ('sec-slices.tex', 'sec-one.tex', 'sec-odd.tex', 'sec-two.tex'):
    s = open(SRC + f, encoding='utf-8').read()
    for m in re.finditer(r'\{(?:\\raggedright)?\\leannote', s):
        i = m.start(); j = s.index('\\par}', i); note = s[i:j]
        kind, label, names_cell, files_cell = rows_table[k]; k += 1
        # where does the labelled statement of this row begin?
        p = s.rfind('\\label{' + label + '}', 0, i)
        between = s[p:i]
        others = re.findall(STAT, between)
        ends = re.findall(r'\\end\{(theorem|lemma|proposition|corollary|remark|definition|proof)\}', between)
        if p < 0 or others:
            bad_assign += 1; problems.append(('ASSIGN', f, label, others))
        toks = [t.replace('\\_', '_').replace('\\^{}', '^') for t in re.findall(r'\\lean\{((?:[^{}]|\\\{|\\\})*)\}', note)]
        files = [t.split('/')[-1] for t in toks if t.endswith('.lean')]
        tnames = [x.replace('\\_', '_') for x in re.findall(r'\\lean\{([^}]*)\}', names_cell)]
        for t in toks:
            if not t.endswith('.lean') and t not in tnames: left_out.append((label, t))
        for n in tnames:
            n_names += 1
            short = n.split('.')[-1]
            where = [(fn, full) for fn, ds in D.items() for (full, sh, kd) in ds if sh == short]
            in_named = [(fn, full) for fn, full in where if fn in files]
            if in_named: n_in_named_file += 1
            else: problems.append(('NOT IN A FILE NAMED IN ITS NOTE', label, n, sorted(set(fn for fn, _ in where)), files))
            # namespace: the dotted name must be a suffix of Pnq.<...>.name of some declaration
            if any(('.' + full).endswith('.' + n) for fn, full in where): n_ns_ok += 1
            else: problems.append(('NAMESPACE', label, n, sorted(set(full for _, full in where))))
        print('%-22s after: %-28s ends between: %s' % (label, ','.join(ends) or '-', note[:0]))
print('notes:', k, ' wrongly assigned:', bad_assign)
print('names in the table:', n_names, ' declared in a file named in its note:', n_in_named_file, ' with the namespace as written:', n_ns_ok)
for p in problems: print('  ', p)
print('tokens of the notes that the table leaves out:', len(left_out))
for x in left_out: print('  ', x)
