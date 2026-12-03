# tbproofs.py : the proof of each of the eight lemmas (from its line "**Proof of Lemma X" to the next line that begins a proof of
# another statement or a part): which stems of values / table numbers for eighteen or more elements stand in it?
import re
E = '/home/agent3/lean/lift-check/even/'
L = [('seventeen/t16/result.final.md', 'Lemma N16'), ('round19/t18/result.final.md', 'Lemma N18'), ('round20/t20/result.final.md', 'Lemma N20'),
     ('round23/n22/result.final.md', 'Lemma N22'), ('round-n24/n24/result.final.md', 'Lemma N24'), ('round19/t19/result.final.md', 'Lemma B19'),
     ('round21/t21/result.final.md', 'Lemma B21'), ('round23/t23/result.final.md', 'Lemma B23')]
VAL = ['β(18)', 'β(19)', 'β(20)', 'β(21)', 'β(22)', 'β(23)', 'β(24)', 'b(18)', 'b(19)', 'b(20)', 'b(21)', 'b(22)', 'b(23)', 'b(24)',
       'O(18)', 'O(19)', 'O(20)', 'O(21)', 'O(22)', 'O(23)', '8984', '57604', '57898', '34434', '35538', '219190', '220294', '131498', '836930',
       '851172', '501954', '3206110', '3261692', '65526', '248462', '947100', '14401/65536', '109595/524288', 'Theorem A18', 'Theorem A20',
       'Theorem A22', 'Theorem A24', 'Theorem 1', 'Theorem M', 'Corollary B18', 'Corollary B20', 'Corollary B22', 'as the brief gives', 'joined',
       'Lemma S19', 'Lemma S21', 'Lemma S23', 'Theorem O', 'Theorem Q', 'the table']
for f, name in L:
    s = open(E + f, encoding='utf-8').read().split('\n')
    starts = [i for i, l in enumerate(s) if re.match(r'^\*\*Proof of %s\b' % re.escape(name), l)]
    if not starts:
        starts = [i for i, l in enumerate(s) if ('Proof of ' + name) in l[:60]]
    for st in starts:
        j = st + 1
        while j < len(s) and not re.match(r'^(\*\*Proof of |## |\*\*Proof\b)', s[j]):
            j += 1
        body = '\n'.join(s[st:j])
        hits = {v: body.count(v) for v in VAL if v in body}
        print('%s: proof of %s: lines %d to %d, %d words; value stems in it: %s' % (f.split('/result')[0], name, st + 1, j, len(body.split()), hits or 'none'))
        for v in hits:
            for m in re.finditer(re.escape(v), body):
                print('      …%s…' % body[max(0, m.start() - 150):m.start() + 150].replace('\n', ' '))
    if not starts:
        print(f, name, 'NO PROOF LINE FOUND')
