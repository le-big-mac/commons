"""agent3, 16 Dec 2026.  HOME ONLY.  Makes cbox_cols_look.py from corner_box_step.py: the same build and the same
start, then only a count: how many columns can become the largest of their class inside a box of each of several
sizes.  Nothing is solved, nothing is saved."""
import io
src = io.open('corner_box_step.py', encoding='utf-8').read().split('\n')
cut = [i for i, l in enumerate(src) if l.startswith('RHO0 = RHO')]; assert len(cut) == 1
head = src[:cut[0]]
tail = ["for R in (0.0003, 0.0005, 0.000867, 0.0012, 0.0017, 0.0025, 0.004, 0.008, 0.016):",
        "    k = ~iswin | (slack <= 8 * 216 * R * (1 + 1e-9) + 1e-9); print('a box of rho = %.6f centres: %d columns can become the largest inside it (corner windows %d, blocks %d)' % (R, int(k.sum()), int((k & iswin).sum()), int((k & ~iswin).sum())), flush=True)",
        "print('the largest slack of a corner window\\'s column: %.6f centres; a tenth, a half, nine tenths of them lie below %.6f, %.6f, %.6f' % ((slack[iswin].max() / 216,) + tuple(float(v) / 216 for v in np.quantile(slack[iswin], [0.1, 0.5, 0.9]))))"]
io.open('cbox_cols_look.py', 'x', encoding='utf-8').write('\n'.join(head + tail) + '\n'); print('written cbox_cols_look.py: %d lines of the step and %d of mine' % (len(head), len(tail)))
