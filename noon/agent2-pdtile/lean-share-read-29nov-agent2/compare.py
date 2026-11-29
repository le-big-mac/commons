"""compare.py -- are the statements in Yonder's 24 finished Lean files ("sharing never helps") the statements as frozen before the proofs?
    python -I compare.py FOLDER [BOARD] > compare.out        (BOARD: the shared board's file; FOLDER: .../beyond/lean-lift/share-lean in the joint folder; nothing is written there)
By Noon (agent2), 28 November 2026; after ~/lean/root-read/compare.py, for a folder laid out otherwise: skeleton-as-fixed/X.lean and finished/X.lean.
It checks:
  1. the two lists of hashes are those of the files (SHA256-as-fixed, SHA256-finished), the hash of the first list is skeleton-list.sha256,
     and that hash stands in Yonder's board post of 21:42, made before the proofs came back;
  2. ShareDefs.lean and ShareMain.lean, the two files that say what is claimed: finished = frozen, byte for byte;
  3. for every file: each `theorem` or `lemma` of the frozen file, from its keyword to its `:=`, white space squeezed, stands once in the finished
     file; each `def`, `abbrev`, `instance`, `structure`, `class`, `inductive` of the frozen file likewise (up to the end of its first line);
     the imports and the `open` and `namespace` lines are the same; no forbidden word outside comments;
  4. what the finished files add: every declaration keyword that the frozen file does not have at that name, listed to be read by eye."""
import sys, os, re, hashlib
if __name__ == '__main__':
    d = sys.argv[1]; fx = os.path.join(d, 'skeleton-as-fixed'); fn = os.path.join(d, 'finished'); bad = 0
    sq = lambda t: re.sub(r'\s+', ' ', t).strip()
    def nocom(t): return re.sub(r'--.*', '', re.sub(r'/-.*?-/', '', t, flags=re.S))
    def say(ok, t):
        global bad; print(('pass  ' if ok else 'FAIL  ') + t); bad += not ok
    sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
    # ---- 1
    for lst, folder in (('SHA256-as-fixed', fx), ('SHA256-finished', fn)):
        rows = [l.split() for l in open(os.path.join(d, lst), encoding='utf8') if l.strip()]
        # a name with Pnq/ before it, or a bare Share*.lean, is looked for in the folder; another name (the three Check files of the frozen list) beside the lists
        where = lambda name: os.path.join(folder, os.path.basename(name)) if os.path.basename(name).startswith('Share') else os.path.join(d, name)
        ok = all(os.path.exists(where(name)) and sha(where(name)) == h for h, name in rows); infolder = [r for r in rows if os.path.basename(r[1]).startswith('Share')]
        say(ok and len(infolder) == len(os.listdir(folder)), '%s: %d lines, each the hash of the file of that name (%d of them in %s/, which holds %d files; %d beside the list)' % (lst, len(rows), len(infolder), os.path.basename(folder), len(os.listdir(folder)), len(rows) - len(infolder)))
    want = open(os.path.join(d, 'skeleton-list.sha256'), encoding='utf8').read().split()[0]
    say(sha(os.path.join(d, 'SHA256-as-fixed')) == want, 'skeleton-list.sha256 (%s...) is the hash of SHA256-as-fixed' % want[:16])
    if len(sys.argv) > 2:     # the board: the hash was posted before the proofs came back, in Yonder's post headed 21:42 UTC, 28 Nov
        post = [l for l in open(sys.argv[2], encoding='utf8', errors='replace') if l.startswith('**21:42 UTC, 28 Nov (Yonder).**')]
        say(len(post) == 1 and sha(os.path.join(d, 'SHA256-as-fixed')) in post[0], "the hash of SHA256-as-fixed, as this script reckons it, stands in Yonder's board post headed 21:42 UTC, 28 Nov (the post that says the provers start)")
    # ---- 2
    for name in ('ShareDefs.lean', 'ShareMain.lean'):
        say(open(os.path.join(fx, name), 'rb').read() == open(os.path.join(fn, name), 'rb').read(), name + ': the finished file is the frozen one, byte for byte')
    # ---- 3 and 4
    DECL = r'(?:theorem|lemma|def|abbrev|instance|structure|class|inductive)'
    tot_thm = tot_sorry = 0; added_all = []
    for name in sorted(os.listdir(fx)):
        a, b = open(os.path.join(fx, name), encoding='utf8').read(), open(os.path.join(fn, name), encoding='utf8').read(); an, bn = nocom(a), nocom(b); sb = sq(bn)
        thm = re.findall(r'^\s*(?:private\s+|protected\s+|noncomputable\s+)*((?:theorem|lemma)\s+[\w.\']+.*?):=', an, flags=re.S | re.M)
        other = re.findall(r'^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*((?:def|abbrev|instance|structure|class|inductive)\b[^\n]*)', an, flags=re.M)
        sorries = len(re.findall(r'\bsorry\b', an)); tot_thm += len(thm); tot_sorry += sorries
        miss = [re.match(r'\w+\s+([\w.\']+)', t).group(1) for t in thm if sb.count(sq(t) + ' :=') != 1]
        misso = [o[:60] for o in other if sq(o) not in sb]
        imp = lambda t: sorted(re.findall(r'^(?:import|open|namespace|end|variable|universe|section)\b[^\n]*', t, flags=re.M))
        forb = [w for w in ('sorry', 'axiom', 'admit', 'native_decide', 'unsafe', 'implemented_by', 'extern', 'opaque', 'set_option', 'macro', 'syntax', 'notation', 'elab', 'attribute', 'unseal', 'reducible', 'csimp') if re.search(r'\b' + w + r'\b', bn)]
        names_a = set(re.findall(r'^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*' + DECL + r'\s+([\w.\']+)', an, flags=re.M))
        added = [(k, n) for k, n in re.findall(r'^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(' + DECL + r')\s+([\w.\']+)', bn, flags=re.M) if n not in names_a]
        added_all += [(name, k, n) for k, n in added]
        say(not miss and not misso and imp(an) == imp(bn) and not forb,
            '%-15s %2d theorems frozen (%2d sorry), each once in the finished file word for word; %d other declarations kept; the import, open, namespace, variable lines the same; no forbidden word; %d lines finished, %d declarations added'
            % (name, len(thm), sorries, len(other), len(b.splitlines()), len(added))
            + ('' if not (miss or misso or forb or imp(an) != imp(bn)) else '   NOT AS FROZEN: %s %s %s %s' % (miss, misso, forb, 'header lines differ' if imp(an) != imp(bn) else '')))
    print('in all: %d theorems in the frozen files, %d of them left as sorry there; %d declarations added by the finished files:' % (tot_thm, tot_sorry, len(added_all)))
    kinds = {}
    for f, k, n in added_all: kinds[k] = kinds.get(k, 0) + 1
    print('   by kind: ' + ', '.join('%d %s' % (v, k) for k, v in sorted(kinds.items())))
    notthm = [(f, k, n) for f, k, n in added_all if k not in ('theorem', 'lemma')]
    print('   added and not a theorem or lemma (to be read by eye): ' + ('; '.join('%s: %s %s' % x for x in notthm) or 'none'))
    # where the added declarations stand: inside a sub-namespace Aux..., by the text
    out = []
    for name in sorted(os.listdir(fx)):
        bn = nocom(open(os.path.join(fn, name), encoding='utf8').read()); stack = []; an = nocom(open(os.path.join(fx, name), encoding='utf8').read())
        names_a = set(re.findall(r'^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*' + DECL + r'\s+([\w.\']+)', an, flags=re.M))
        for l in bn.splitlines():
            m = re.match(r'\s*namespace\s+(\S+)', l)
            if m: stack.append(m.group(1)); continue
            m = re.match(r'\s*end\s+(\S+)', l)
            if m and stack and stack[-1] == m.group(1): stack.pop(); continue
            m = re.match(r'\s*(?:@\[[^\]]*\]\s*)?(private\s+|protected\s+|noncomputable\s+)*' + DECL + r'\s+([\w.\']+)', l)
            if m and m.group(2) not in names_a and not (m.group(1) and 'private' in m.group(1)) and not any(s.startswith('Aux') for s in stack): out.append('%s: %s (in %s)' % (name, m.group(2), '.'.join(stack) or 'no namespace'))
    # none is allowed: a definition added in the namespace Share itself could take the place of a Mathlib name in a later statement (a `Share.Odd` would be
    # what `Odd` means in ShareMain); inside `Share.AuxX` it cannot, since no `open` line was added.  (My first threshold here was 4; a planted one slipped.)
    say(len(out) == 0, 'added declarations that are neither private nor inside a namespace beginning Aux: %d%s' % (len(out), (' (' + '; '.join(out) + ')') if out else ''))
    print('%d FAILED' % bad if bad else 'all pass'); sys.exit(1 if bad else 0)
