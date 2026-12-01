s = open('rf_tests.py').read()
old = """            assert got <= 947056, ('above 947056 without (v) to (vii)', got, sets, B, n)
            worst_other = max(worst_other, got)
            stats['not (iv)-(viii)'] += 1"""
new = """            t11 = set(sets[11]); t13 = set(sets[13])
            v_ok = (s3 | s5 | s7) <= t11
            vi_ok = (s3 | s5) <= t13
            if v_ok and vi_ok:
                # only (vii) fails: 947100 - 6
                assert got <= 947094, ('above 947094 with (v), (vi), without (vii)', got, sets, B, n)
                worst_17 = max(worst_17, got)
                stats['only (vii) fails'] = stats.get('only (vii) fails', 0) + 1
            else:
                assert got <= 947056, ('above 947056 without (v) or (vi)', got, sets, B, n)
                worst_other = max(worst_other, got)
                stats['not (iv)-(viii)'] += 1"""
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "    worst_other = 0\n    worst_loose = 0\n"
assert s.count(old2) == 1
s = s.replace(old2, "    worst_other = 0\n    worst_loose = 0\n    worst_17 = 0\n")
old3 = "largest count with (iv) and without one of (v), (vi), (vii): %d (ASSERTED at most 947056, the text bound for a system of the kind where 11 or 13 is not at its top; see note); largest count not pairwise disjoint: %d (ASSERTED at most 943702); with (iv) to (viii): the formula (ASSERTED); seconds %.0f'\n          % (seed, count, stats, worst_other, worst_loose, time.time() - t0))"
assert s.count(old3) == 1
s = s.replace(old3, "largest count with (iv) and without (v) or (vi): %d (ASSERTED at most 947056); largest with (iv), (v), (vi) and without (vii): %d (ASSERTED at most 947094); largest count not pairwise disjoint: %d (ASSERTED at most 943702); with (iv) to (viii): the formula (ASSERTED); seconds %.0f'\n          % (seed, count, stats, worst_other, worst_17, worst_loose, time.time() - t0))")
open('rf_tests.py', 'w').write(s)
