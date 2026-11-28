"""compare.py -- the two statements of twofac-lean as finished against the statements as fixed (Noon, 28 November 2026).
    python -I compare.py FOLDER
The first statement is taken from TwoFactors.as-fixed-first-statement.lean (fixed before any proof of it); the second from
TwoFactors.first-proved-second-as-fixed.lean (fixed after the prover's report on the first: the folder says so).  Each, with its
white space squeezed, from `theorem NAME` to `:= by`, must occur squeezed in TwoFactors.lean; and the finished file must hold none
of the words by which a proof can be left out, outside comments."""
import sys, os, re
if __name__ == '__main__':
    d = sys.argv[1]; sq = lambda t: re.sub(r'\s+', ' ', t).strip(); done = open(os.path.join(d, 'TwoFactors.lean'), encoding='utf8').read()
    nocom = re.sub(r'/-.*?-/', '', done, flags=re.S); nocom = re.sub(r'--.*', '', nocom)
    for src, name in [('TwoFactors.as-fixed-first-statement.lean', 'card_badAt_le_choose_mul_choose'), ('TwoFactors.first-proved-second-as-fixed.lean', 'card_badAt_le_choose_mul_choose_of_odd')]:
        fixed = re.sub(r'/-.*?-/', '', open(os.path.join(d, src), encoding='utf8').read(), flags=re.S)
        m = re.search(r'(theorem\s+' + name + r'\s.*?):=\s*by', fixed, flags=re.S); assert m, name
        ok = sq(m.group(1)) + ' := by' in sq(done); n = len(re.findall(r'theorem\s+' + name + r'\s', nocom))
        print('%-44s %s (from %s; %d characters; named %d time in the finished file)' % (name, 'stands word for word in the finished file' if ok else 'IS NOT in the finished file as fixed', src, len(sq(m.group(1))), n))
    bad = [w for w in ('sorry', 'axiom', 'admit', 'native_decide', 'unsafe', 'implemented_by', 'extern', 'opaque') if re.search(r'\b' + w + r'\b', nocom)]
    print('forbidden words outside comments:', bad or 'none'); print('imports:', sorted(re.findall(r'^import\s+(\S+)', done, flags=re.M)), '; lines:', len(done.splitlines()))
    print('other declarations and options:', sorted(set(re.findall(r'^\s*(?:@\[[^\]]*\]\s*)?(instance|notation|macro|syntax|attribute|def|abbrev|structure|class|inductive|local\s+\w+|set_option\s+\S+|open\s+[\w. ]+)', nocom, flags=re.M))))
