# asserts, over the lines of my deep counts, the clauses of statements 6 to 9 and 11 that can be read off them
import ast, sys, collections
n = 0; kinds = collections.Counter(); s14A = 0; lA_cases = 0; p7pos = 0; p7neg = 0; x7c = 0; x7b = 0; x7a = 0; uneq = 0
def cls7(x, l): return x % 7 ** l
for fn in sys.argv[1:]:
    for line in open(fn):
        if not line.startswith('{'): continue
        o = ast.literal_eval(line); n += 1
        lab = o['label']
        # frame and Lemma W+
        assert o['cover_ok'] and o['T'] == 335920 and o['union'] == o['out'] <= o['T'] + o['S'] + o['W'] + o['Np'], lab
        assert o['W'] <= 4 * o['XW'] and o['W_opp'] and o['X_in_Z'] and o['XW'] <= o['Z'] <= 32872, lab
        assert o['Np'] <= 30928, lab
        # eta on S
        for a in ('A', 'Ap'):
            assert o[a + '_eta_in_Np'] and o[a + '_eta_more'] == 0 and o[a + '_twice_in_Exc'], lab
            assert o['S'] == o[a + '_eta_values'] + o[a + '_eta_twice'] <= o[a + '_Np'] + o[a + '_Exc'], lab
            # Lemma S14 (first part), whenever A is one full group (6,6,4,4,2) at 5
            if o[a + '_list5'] == [[6, 6, 4, 4, 2]] and o[a + '_n14'] > 0:
                assert o[a + '_live7'] is not None and o[a + '_s14_notmult7'] == 0, lab
                s14A += 1
        five = o['list5'] == [[6, 6, 4, 4, 4]]
        alpha = five and ('case' not in lab)   # my builds: every multiset without 'case' in its label keeps P and P' in one class of four modulo 5
        kinds['alpha' if alpha else 'other case'] += 1
        assert o['out'] <= 501954, lab
        if alpha:
            assert o['S'] <= 7714 and o['Z'] <= 31850, lab
            if o['out'] == 501954: assert o['XW'] == 31848 and o['S'] == 7714 and o['Np'] == 30928 and o['W'] == 127392, lab
            if o['XW'] > 31848:
                assert o['splitC'] == [8, 6, 6] and o['live7C'] is not None and o['X_out_E_III'] > 72, lab
                assert o['out'] <= 501922, lab
                l7 = o['list7'][0] if len(o['list7']) == 1 else None
                if l7 == [4, 4, 4, 4, 4, 2, 2]:
                    assert o['out'] <= 501450 and o['S'] <= 7202 and o['S7'] == 0 and o['A_eta_s14'] == 0 and o['Ap_eta_s14'] == 0 and o['A_list7'] == [[4, 4, 4, 4, 2, 2, 2]], lab
                    x7c += 1
                elif l7 in ([6, 4, 4, 4, 2, 2, 2], [6, 6, 4, 2, 2, 2, 2], [8, 4, 4, 2, 2, 2, 2]):
                    assert o['out'] <= 501834, lab; x7b += 1
                else: x7a += 1
        else:
            assert o['out'] < 501922, lab
print(n, 'deep counts;', dict(kinds), '; Lemma S14 first part asserted on', s14A, 'multisets A or A-prime; X7 (c):', x7c, ' X7 (b):', x7b, ' X7 (a):', x7a)
print('RESULT: every assertion held')
