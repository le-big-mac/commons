# tbproofs2.py : the proofs of the statements that the eight lemmas name (one level down, in the same texts and in R14a):
# which stems of values / table numbers for eighteen or more elements stand in them?
import re
E = '/home/agent3/lean/lift-check/even/'
L = [('seventeen/t16/result.final.md', ['Lemma R16', 'Statement N10⁺']),
     ('round19/t18/result.final.md', ['Lemma C18', 'Fact E', 'Tool 1', 'Tool 2', 'Lemma A13']),
     ('round20/t20/result.final.md', ['Lemma C20', 'Fact E14', 'Tool 2′', 'Lemma F7', 'Lemma A15']),
     ('round23/n22/result.final.md', ['Lemma C22', 'Lemma A22', 'Remark R16', 'Lemma S22', 'Lemma F22']),
     ('round-n24/n24/result.final.md', ['Lemma S24', 'Lemma F24', 'Lemma E24', 'Lemma O24', 'Lemma C24', 'Lemma A24', 'Proposition T24', 'Proposition P24']),
     ('round19/t19/result.final.md', ['Lemma L7', 'Lemma C18']),
     ('round21/t21/result.final.md', ['Tool A', 'Tool B', 'Rule R7', 'Lemma L21']),
     ('round23/t23/result.final.md', ['Rule R7′', 'Lemma L23']),
     ('rows18/r14a/result.final.md', ['Fact E16'])]
VAL = ['β(18)', 'β(19)', 'β(20)', 'β(21)', 'β(22)', 'β(23)', 'β(24)', 'b(18)', 'b(19)', 'b(20)', 'b(21)', 'b(22)', 'b(23)', 'b(24)',
       'O(18)', 'O(19)', 'O(20)', 'O(21)', 'O(22)', 'O(23)', '8984', '57604', '57898', '34434', '35538', '219190', '220294', '131498', '836930',
       '851172', '501954', '3206110', '3261692', '65526', '248462', '947100', '14401/65536', '109595/524288', 'Theorem A18', 'Theorem A20',
       'Theorem A22', 'Theorem A24', 'Corollary B18', 'Corollary B20', 'Corollary B22', 'as the brief gives', 'joined',
       'Lemma S19', 'Lemma S21', 'Lemma S23', 'Theorem O', 'Theorem Q']
found = 0; nohead = []
for f, names in L:
    s = open(E + f, encoding='utf-8').read().split('\n')
    for name in names:
        starts = [i for i, l in enumerate(s) if re.match(r'^\*\*Proof of %s(?![0-9A-Za-z′⁺])' % re.escape(name), l)]
        if not starts:
            nohead.append((f.split('/result')[0], name)); continue
        for st in starts:
            j = st + 1
            while j < len(s) and not re.match(r'^(\*\*Proof of |## |\*\*Proof\b)', s[j]):
                j += 1
            body = '\n'.join(s[st:j])
            hits = {v: body.count(v) for v in VAL if v in body}
            found += 1
            print('%-18s proof of %-16s lines %d to %d, %5d words; value stems: %s' % (f.split('/result')[0], name, st + 1, j, len(body.split()), hits or 'none'))
            for v in hits:
                m = re.search(re.escape(v), body)
                print('      …%s…' % body[max(0, m.start() - 160):m.start() + 160].replace('\n', ' '))
print('proofs searched:', found, '; no line "Proof of …" found for:', nohead)
