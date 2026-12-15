#!/usr/bin/env python3
"""The numbers of Cavendish's section "On the method of computing the density of the Earth from these experiments"
(Phil. Trans. 1798, pp. 509-519), each made again from the dimensions he prints. An after-look (14 Dec 2026), not on
the sealed sheet. Prints to out/theory.out and saves out/theory.json.

Read from the scan for this: pp. 512, 513, 514 (the arm) and 519; the rest from the reprint's machine reading, whose
figures agree with the scan where I held them (pp. 509-511, 515-518 not held to the scan figure by figure).
"""
import os, json, math

OUT = os.path.expanduser('~/cavendish/out/')
L = []; J = {}


def pr(s=''):
    print(s); L.append(s)


def row(key, what, printed, calc, places, note=''):
    """printed: his figure; calc: mine; agrees if it rounds or cuts to his at his places"""
    f = 10 ** places
    ok = abs(round(calc * f) - round(printed * f)) < 1e-9 or abs(math.floor(calc * f + 1e-9) - round(printed * f)) < 1e-9
    J[key] = dict(printed=printed, calc=calc, ok=bool(ok))
    pr('  %-58s he prints %-12s made again %-14s %s%s' % (what, ('%.*f' % (places, printed)) if places > 0 else ('%d' % printed), ('%.*f' % (places + 2, calc)) if places > 0 else ('%.1f' % calc),
                                                       'agrees' if ok else 'DIFFERS', ('  (' + note + ')') if note else ''))
    return ok


def main():
    pr('== 1. The force to draw the arm aside one division')
    half = 73.3 / 2; row('half', 'half of 73.3 in, the balls from the centre', 36.65, half, 2)
    row('766', '38.3 in x 20 divisions to the inch', 766, 38.3 * 20, 0)
    row('818', '766 x 39.14 / 36.65', 818, 766 * 39.14 / 36.65, 0)
    pr('== 2. The attraction of a weight on a ball against the Earth\'s')
    th = math.asin(8.85 / 36.65); row('9779', 'cube of the cosine of half the angle whose sine is 8.85/36.65', 0.9779, math.cos(th / 2) ** 3, 4)
    sph = math.pi / 6 * 1728 * 253.35          # a sphere of water a foot across, in grains, at 253.35 grains to the cubic inch (the 1900 editor's reading of his measure)
    row('1064', '2,439,000 grains in spherical feet of water (253.35 grains a cubic inch)', 10.64, 2439000 / sph, 2, 'NOT from a size he prints: 253.35 is the 1900 editor\'s reading, the figure that fits; this line cannot fail')
    c1 = 41800000 / (10.64 * 0.9779 * (6 / 8.85) ** 2)
    row('8739', '41,800,000 / (10.64 x .9779 x (6/8.85)^2), in thousands', 8739, c1 / 1000, 0, 'Hutton and the editor: 8,740,000')
    row('10683', 'the same over 818', 10683, c1 / 818, 0, 'Hutton and the editor: 10,685; his own 8,739,000 over 818 is %.1f' % (8739000 / 818.0))
    pr('== 3. The arm\'s share of the inertia')
    row('3320', '2400 x .33 / .238', 3320, 2400 * 0.33 / 0.238, 0, 'a third of one in a hundred')
    row('1848', '2400 x .184 / .238', 1848, 2400 * 0.184 / 0.238, 0, 'two fifths of one in a hundred')
    row('3490', '3320 + 170 (the wire)', 3490, 3320 + 170, 0)
    row('350', 'the fluent: (l/73.3) x (3490/3 - 1848/4), l = 36.65', 350, 0.5 * (3490 / 3 - 1848 / 4), 0)
    row('48', 'an end piece of 45 grains at 38 in: 45 x (38/36.65)^2', 48, 45 * (38 / 36.65) ** 2, 0)
    row('398', '350 + 48', 398, 350 + 48, 0)
    row('11660', '11,262 + 398', 11660, 11262 + 398, 0)
    row('10353', '11,660 / 11,262', 1.0353, 11660 / 11262.0, 4)
    pr('== 4. The attraction of a weight on the arm (his p. 514)')
    b, l = 8.85, 36.65; a2 = 8.85 ** 2 + 5.5 ** 2; a = math.sqrt(a2); s1 = math.sqrt(a2 + l * l)
    pr('  a = wd = root(8.85^2 + 5.5^2) = %.3f; a^2/l^2 = %.4f (he puts ,08, and 821 + 924 x ,08 = %.1f for his 895)' % (a, a2 / l ** 2, 821 + 924 * 0.08))
    row('1642', '3490 - 1848', 1642, 3490 - 1848, 0); row('821', '1642 x l/73.3', 821, 1642 * 0.5, 0); row('924', '1848 x l/73.3', 924, 1848 * 0.5, 0); row('103', '924 - 821', 103, 924 - 821, 0)
    row('895', '821 + 924 x ,08', 895, 821 + 924 * 0.08, 0)
    t1 = 895 * b ** 3 / (a2 * s1); t2 = -103 * b ** 3 / (l * l * s1); t3 = 103 * b ** 3 / (l * l * a); k4 = 924 * b ** 3 / l ** 3; arg = (l + s1) / a
    nat = t1 + t2 + t3 - k4 * math.log(arg); com = t1 + t2 + t3 - k4 * math.log10(arg)
    pr('  his fluent from 0 to 1, term by term: %.2f %+.3f %+.3f - %.3f x log(%.3f)' % (t1, t2, t3, k4, arg))
    row('128', '  with the natural (hyperbolic) logarithm', 128, nat, 0)
    pr('  with the common logarithm (base ten): %.2f   <-- the 1900 editor\'s note: "a recalculation seems to give 142.5 instead of 128"' % com)
    # the same by plain summing, with nothing taken from his closed form
    n = 200000; tot = 0.0
    for i in range(n):
        z = (i + 0.5) / n; tot += (821 + 924 * z) * (1 - z) * b ** 3 / (a2 + z * z * l * l) ** 1.5
    num = tot / n
    pr('  the same by summing 200,000 slices of his fluxion (821 + 924z)(1 - z) b^3 / (a^2 + z^2 l^2)^(3/2): %.2f' % num)
    J['arm'] = dict(natural=nat, common=com, summed=num, terms=[t1, t2, t3, k4, arg])
    row('47', 'the end piece of 45 grains at 38 in, by its lever: 45 x 38/36.65', 47, 45 * 38 / 36.65, 0)
    row('29', 'the end piece: 47 x b^3 / a^3', 29, 47 * b ** 3 / a ** 3, 0, 'the editor: 28, with "[approximately]" set in the text; the end piece taken at 38 in, 1.35 beyond d, gives %.1f' % (47 * b ** 3 / (a2 + 1.35 ** 2) ** 1.5))
    row('157', '128 + 29', 157, 128 + 29, 0)
    row('0139', '157 / 11,262', 0.0139, 157 / 11262.0, 4, 'the print has 157/11260; the reprint 11262; both give ,0139')
    pr('  with the editor\'s 142.5 and 28: %.4f; the factor 1.0199 would be %.4f, the divisor %.0f for 10,844: %.1f parts in 1000 (his note: "1 part in 1000")'
       % (170.5 / 11262, 0.9983 + 170.5 / 11262 + 0.0077, 10683 * 1.0353 / (0.9983 + 170.5 / 11262 + 0.0077), 1000 * (1 - 10683 * 1.0353 / (0.9983 + 170.5 / 11262 + 0.0077) / 10844.3)))
    pr('== 5. The farther ball, the copper rods, the whole')
    far = 8.85 ** 3 / (73.3 ** 2 + 8.85 ** 2) ** 1.5; row('0017', 'wb^3 : wB^3, wB = root(73.3^2 + 8.85^2)', 0.0017, far, 4, 'the print has "wd^3 : wD^3"; wb^3 : wB^3 is the 1900 editor\'s mending, and it is what gives ,0017')
    row('9983', '1 - ,0017', 0.9983, 1 - 0.0017, 4)
    db = math.sqrt(8.85 ** 2 + 8 ** 2); eb = math.sqrt(8.85 ** 2 + 54 ** 2)
    row('16300', 'rod, the part ad: 22,000 x wb/db (d 8 in above w), in hundreds', 163, 22000 * 8.85 / db / 100, 0)
    row('2500', 'rod, the part de: 41,000 x (ew/ed x wb/eb - dw/ed x wb/db), in hundreds', 25, 41000 * (54 / 46.0 * 8.85 / eb - 8 / 46.0 * 8.85 / db) / 100, 0)
    row('18800', '16,300 + 2,500, in hundreds', 188, 163 + 25, 0)
    row('00771', '18,800 / 2,439,000', 0.00771, 18800 / 2439000.0, 5)
    row('10199', '.9983 + .0139 + .0077', 1.0199, 0.9983 + 0.0139 + 0.0077, 4)
    row('10844', '10,683 x 1.0353 / 1.0199', 10844, 10683 * 1.0353 / 1.0199, 0, 'from 10,685: %.1f; Hutton 10,847, the editor 10,846' % (10685 * 1.0353 / 1.0199))
    row('234', 'the case (pp. 516-517): 10.6 spheric feet at 8.85 in as spheric inches at 1 in: 10.6 x 1728 / 8.85^2', 234, 10.6 * 1728 / 8.85 ** 2, 0)
    row('1170', 'a fifth of a spheric inch against 234: 1 in so many', 1170, 234 / 0.2, 0)
    row('185', '20 x 38.3 x 8.85 / 36.65', 185, 20 * 38.3 * 8.85 / 36.65, 0, 'with the misprinted 36,35: %.1f, Hutton\'s 186.5' % (20 * 38.3 * 8.85 / 36.35))
    ok = sum(1 for v in J.values() if isinstance(v, dict) and 'ok' in v and v['ok']); n = sum(1 for v in J.values() if isinstance(v, dict) and 'ok' in v)
    bad = [k for k, v in J.items() if isinstance(v, dict) and 'ok' in v and not v['ok']]
    pr('')
    pr('figures of the theory made again: %d; agree at his own places (rounded or cut): %d; differ: %s' % (n, ok, bad))
    pr('the four that differ are two small slips, each carried one step: 8,739,000 for %.0f (and so 10,683 for %.0f, which is right arithmetic on his 8,739,000); and 3320 for %.0f in the rod\'s weight to the inch at its middle (and so 1848, his 3320 less the end\'s %.1f, for %.0f)'
       % (c1, c1 / 818, 2400 * 0.33 / 0.238, 2400 * 0.146 / 0.238, 2400 * 0.184 / 0.238))
    pr('what hangs on the editor\'s 142.5: nothing in any density; his own mended divisor 10,846 is 10,685 x 1.0353 / 1.0199 and does not use it. Checked by my checker with its own program (check-self-72): 128.03 and 142.53; the fluent goes back to the fluxion only with the natural logarithm; no other reading of his letters that it tried gives 142.5.')
    J['n'] = n; J['agree'] = ok; J['differ'] = bad
    json.dump(J, open(OUT + 'theory.json', 'w'), indent=1)
    open(OUT + 'theory.out', 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
