"""H24, after the second looks: what the new run for Statement 3 (e), (e') met, computed from its output files; asserted here."""
import re, sys
n = wth = live = allh = n14 = np14 = tot = 0; files = sys.argv[1:]
for f in files:
    seen = 0
    for line in open(f):
        m = re.match(r'family (\S+) on Z_(\d+), seed (\d+): (\d+) multisets checked, no assertion failed;', line)
        if m: tot += int(m.group(4)); seen += 1
        m = re.match(r"   case E\+, Statement 3 \(e\) and \(e'\): (\d+) multisets, (\d+) of them with a signing outside F_0 at a divisor with a higher exponent of 5; the largest number of such signings at divisors with a LIVE higher level of 5: (\d+) ; at all higher exponents of 5: (\d+) ; of the structure \(2\^5\) with a class of fourteen: (\d+) multisets, the largest \|N'\| (\d+)", line)
        if m:
            seen += 1; n += int(m.group(1)); wth += int(m.group(2)); live = max(live, int(m.group(3))); allh = max(allh, int(m.group(4))); n14 += int(m.group(5)); np14 = max(np14, int(m.group(6)))
    assert seen == 2, (f, seen)
assert live <= 1024 and allh <= 1088 and np14 <= 10012 and wth > 0 and n14 > 0
print('**In the %d runs (computed by `summary4.py` from the output files above):** %d multisets, %d of them of case E⁺, no assertion failed; %d of case E⁺ have a signing outside F_0 at a divisor with a higher exponent of 5. The largest number of such signings at divisors with a live higher level of 5: %d (Statement 3 (e′) allows 1024 for (2,2,2,2,2) with a class of fourteen)%s; at all higher exponents of 5: %d (Statement 3 (e) allows 1088 there)%s. Of the structure (2,2,2,2,2) with a class of fourteen: %d multisets, the largest |N′| %d (Statement 3 (e′) allows 10012).' % (len(files), tot, n, wth, live, ', which is met' if live == 1024 else '', allh, ', which is met' if allh == 1088 else '', n14, np14))
