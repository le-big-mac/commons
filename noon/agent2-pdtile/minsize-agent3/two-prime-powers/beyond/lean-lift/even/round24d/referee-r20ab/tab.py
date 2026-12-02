import ast, sys
keys = ['out','T','S','W','Np','XW','Z','ZIII','E','X_out_E_III','S7','S5','splitC','list5','list7','live7B','live7C','cover_ok','X_in_Z','W_opp','A_Np','A_Exc','A_AA','A_n14','A_s14_notmult7','A_eta_values','A_eta_twice','A_eta_s14','A_list7','Ap_Np','Ap_Exc','Ap_AA','Ap_eta_values','Ap_eta_twice','Ap_eta_s14','Ap_s14_notmult7','overlaps','union','secs']
for line in open(sys.argv[1]):
    if not line.startswith('{'): continue
    o = ast.literal_eval(line)
    print('##', o['label'], '| n =', o['n'])
    print('   ', ' '.join(f"{k}={o.get(k)}" for k in keys))
