"""agent3, 17 Dec 2026.  HOME ONLY.  Makes floor_sift.py from floor_look.py (the tenth addendum's floor program), whose
build of the programme, start and first choice of columns stay word for word; what is new is its end: in place of ONE
solve of the programme with the kept columns, ROUNDS of it: after each solve (interior point, no crossover) every column
of the whole programme is priced with the round's duals; the columns outside that price in (a negative reduced cost)
are added, the most negative first, at most ADD a round; if more than MAXCOLS would be kept, the kept columns with the
largest reduced cost go.  Each round's value is a floor by itself (shares that use only some columns are still
shares), in a solver's floating point; the round's duals, held against ALL columns, give numbers whose worth is a
ceiling.  The state (the kept columns) is saved after every round, so that a later call goes on.
usage: make_floor_sift.py   (refuses to overwrite)"""
import io, os
L = '/home/agent3/crosses/density/edge/long/'; OUT = L + 'floor_sift.py'; assert not os.path.exists(OUT)
s = io.open(L + 'floor_look.py', encoding='utf-8').read()
head_old = s[:s.index('import sys, os, time')]; mark = 'from scipy.sparse import hstack\n'; assert s.count(mark) == 1 and s.count('import sys, os, time') == 1
head_new = '''"""agent3, 17 Dec 2026.  HOME ONLY.  A FLOOR BY ROUNDS (made by make_floor_sift.py from floor_look.py, whose build, start
and first choice of columns are kept word for word).  The programme of shares with only SOME columns has a value that
is at most the whole programme's.  Round after round: the kept programme is solved (interior point, no crossover);
every column of the whole programme is priced with the round's duals; those outside that price in are added, the most
negative reduced cost first, at most ADD a round; above MAXCOLS the kept columns with the largest reduced cost go.
Each round's value less a seventh of the cells is a FLOOR for what numbers of this kind and depth can give, in a
solver's floating point; the round's duals with ALL columns are numbers whose worth is a ceiling.
usage: floor_sift.py D N M1,M2,M3 OUT SEED.pickle MU RHOC RHOB MAXCOLS ADD ROUNDS TLIMIT   (state: OUT.state.npz)"""
'''
tail_new = '''from scipy.sparse import hstack
ADD = int(sys.argv[10]); ROUNDS = int(sys.argv[11]); TLIMIT = float(sys.argv[12]); statep = outp + '.state.npz'; TOLV = 1e-6
Afl = A.astype(np.float64).tocsc(); AfT = Afl[:, :nc].T.tocsr()
if os.path.exists(statep):
    st0 = np.load(statep); S = st0['S']; rnd0 = int(st0['round']); best = float(st0['best']); bestceil = float(st0['bestceil'])
    print('going on from the state after round %d: %d columns kept; the best floor so far %.6f, the least worth so far %.6f' % (rnd0, len(S), best, bestceil), flush=True)
else:
    S = keepc.copy(); rnd0 = 0; best = -np.inf; bestceil = c0 + 7 * MU * max(z0, 0.0)
last = 0.0; done = rnd0
for rnd in range(rnd0 + 1, rnd0 + ROUNDS + 1):
    if time.time() - t0 + 1.3 * last > TLIMIT:
        print('no time for another round inside the limit of %g s: stopped after round %d' % (TLIMIT, rnd - 1), flush=True); break
    S = np.sort(S); AA = hstack([Afl[:, S], Afl[:, [ncol - 1]]]).tocsc(); AA.sort_indices(); ncl = AA.shape[1]
    cc = np.concatenate([cvec.astype(np.float64)[S], [float(cvec[ncol - 1])]]); ub = np.full(ncl, hs.kHighsInf); ub[len(S)] = MU
    h = hs._Highs(); h.setOptionValue('output_flag', True); h.setOptionValue('log_to_console', False); h.setOptionValue('log_file', outp + '.r%d.highs.log' % rnd); h.setOptionValue('solver', 'ipm'); h.setOptionValue('run_crossover', 'off')
    lp = hs.HighsLp(); lp.num_col_ = ncl; lp.num_row_ = nrow; lp.col_cost_ = cc; lp.col_lower_ = np.zeros(ncl); lp.col_upper_ = ub; lp.row_lower_ = bvec.astype(np.float64); lp.row_upper_ = bvec.astype(np.float64)
    lp.a_matrix_.format_ = hs.MatrixFormat.kColwise; lp.a_matrix_.start_ = AA.indptr.astype(np.int32); lp.a_matrix_.index_ = AA.indices.astype(np.int32); lp.a_matrix_.value_ = AA.data.astype(np.float64)
    h.passModel(lp); t1 = time.time(); h.run(); stt = h.getModelStatus(); last = time.time() - t1
    print('round %d: %d columns, %d entries; the solver ended with the status %s after %.0f s (%d iterations)' % (rnd, ncl, AA.nnz, str(stt).split('.')[-1], last, h.getInfo().ipm_iteration_count), flush=True)
    assert stt == hs.HighsModelStatus.kOptimal, ('no floor in this round: the solver did not end with an optimal status', stt)
    sol = h.getSolution(); x = np.array(sol.col_value); pi = np.array(sol.row_dual); obj = -h.getInfo().objective_function_value; res = float(np.abs(AA @ x - bvec).max()); floor = (obj - tgt) / 216; best = max(best, floor)
    # which sign the solver gives its duals: the kept columns must price out at nought or above
    dA = cf - AfT @ pi; dB = cf + AfT @ pi; sgn = 1.0 if dA[S].min() >= dB[S].min() else -1.0; d = dA if sgn > 0 else dB; pi = sgn * pi
    u = pi[link]; cA, zA, TA = hard(u); cB, zB, TB = hard(-u); wA = cA + 7 * MU * max(zA, 0.0); wB = cB + 7 * MU * max(zB, 0.0); worth, cw, zw = (wA, cA, zA) if wA <= wB else (wB, cB, zB); bestceil = min(bestceil, worth)
    inS = np.zeros(nc, dtype=bool); inS[S] = True; out = np.nonzero(~inS & (d < -TOLV))[0]; order = out[np.argsort(d[out])][:ADD]
    cap = MAXCOLS - len(order); kept = S if len(S) <= cap else S[np.argsort(d[S])[:cap]]
    print('round %d: A FLOOR (floating point): %.6f centres over a seventh (the best so far %.6f); the shares\\' largest row error %.2e, the most negative share %.2e, the bounded column %.4f; the kept columns\\' least reduced cost %.3e (the duals\\' sign %+d)' % (rnd, floor, best, res, float(x.min()), float(x[len(S)]), float(d[S].min()), int(sgn)), flush=True)
    print('round %d: the round\\'s duals with ALL columns: the cube\\'s ceiling %.6f centres over a seventh, the beams\\' excess %.3e centres a layer: worth %.6f (the least worth so far %.6f); columns outside with a negative reduced cost: %d (the most negative %.4g, times 216); added %d, dropped %d; %d columns kept for the next round; %.0f s in all' % (rnd, cw, zw, worth, bestceil, len(out), float(d[out].min()) if len(out) else 0.0, len(order), len(S) - len(kept), len(kept) + len(order), time.time() - t0), flush=True)
    S = np.concatenate([kept, order]); np.savez(statep, S=S, round=rnd, best=best, bestceil=bestceil); done = rnd
    if len(out) == 0:
        print('no column outside prices in: the floor of round %d is the whole programme\\'s value, by the solver' % rnd, flush=True); break
print('THE BEST FLOOR (floating point) after round %d: %.6f centres over a seventh; the least worth of numbers met: %.6f; the least constant of this kind and depth lies between them' % (done, best, bestceil), flush=True)
'''
i = s.index('import sys, os, time'); j = s.index(mark); body = s[i:j]
old_argv = "MAXCOLS = int(sys.argv[9]); TAUS = [1.0]"; assert body.count(old_argv) == 1
old_assert = "and not os.path.exists(outp + '.pickle') and"; assert body.count(old_assert) == 1; body = body.replace(old_assert, "and")
t = head_new + body + tail_new; compile(t, 'floor_sift.py', 'exec')
io.open(OUT, 'w', encoding='utf-8').write(t)
import difflib
a, b = s.split('\n'), t.split('\n'); sm = difflib.SequenceMatcher(None, a, b, autojunk=False); same = sum(bl.size for bl in sm.get_matching_blocks())
print('written floor_sift.py: %d lines (floor_look.py: %d); %d lines the same, in order; the build (from the imports to the choice of the first columns) differs in 1 line, which no longer refuses an existing OUT.pickle (this program writes none)' % (len(b), len(a), same))
