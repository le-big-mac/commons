#!/usr/bin/env python3
"""Hold every typed triangle of Picard's lists to itself: no modern figure enters here.
usage: selfcheck.py TYPED-FOLDER   (files pNN.txt in the typists' form: PAGE, HEAD, ANGLE, SIDE, TEXT lines)

A BLOCK is what stands under one heading that names a triangle ("I. TRIANGLE ABC.", "Au triangle AOB.",
"Mais au triangle AOD.", "Enfin au triangle MYL.", "AU TRIANGLE XYL."); a heading "AUTREMENT POUR ..." or
"Pour ..." opens no block. In each block:
  - an angle "CAB" is the angle at its middle letter;
  - the sides printed before the first "Donc" of the block are GIVEN; that one and those after it are CONCLUDED;
    an angle printed after the first "Donc" is a concluded angle; the triangle's points are those of its heading,
    and a side or angle naming any other point is listed as OUTSIDE;
  - "rectangle en X" in the heading gives a right angle at X.
Checks:
  SUM   three angles printed: their sum less 180 degrees, in seconds.
  SINE  two or three angles and a given side: each concluded side by the rule of sines, printed less reckoned, in pieds
        (6 pieds to the toise); with two angles the third is taken as what is left of 180.
  COS   one angle between two given sides: the concluded side opposite by the rule of cosines.
  ANG   an angle printed as concluded in a block with two sides and one angle is not handled here (listed).
  SAME  a side printed in more than one place: every pair of its values that differ, listed (he says himself where he
        changes one).
Blocks that fit none of the forms are listed as NOT HELD with what they contain."""
import os, re, sys, math, html, glob


def read(folder):
    blocks = []; cur = None; page = None; texts = []
    for f in sorted(glob.glob(os.path.join(folder, 'p*.txt'))):
        for ln, raw in enumerate(open(f, encoding='utf-8'), 1):
            line = html.unescape(raw.rstrip('\n')).strip()
            if not line: continue
            parts = [x.strip() for x in line.split('|')]
            kind = parts[0]
            if kind == 'PAGE': page = parts[1]; continue
            if kind == 'HEAD':
                h = parts[1]
                m = re.search(r'triangle\s+([A-Z\[\]a-z? ]+?)(?:[.,]|\s+rectangle|$)', h, re.I)
                if m and not re.match(r'\s*(Pour|AUTREMENT|ENCORE)', h, re.I):
                    cur = dict(page=page, head=h, name=m.group(1).strip(), angles=[], sides=[], src=os.path.basename(f), line=ln)
                    r = re.search(r'rectangle en\s+(\S+?)[.,]?$', h)
                    if r: cur['right'] = r.group(1)
                    blocks.append(cur)
                continue
            if kind == 'TEXT': texts.append((page, parts[1])); continue
            if kind == 'ANGLE':
                if cur is None: raise SystemExit('angle before any block: %s %d' % (f, ln))
                cur['angles'].append((parts[1], parts[2], parts[3], parts[4], ln)); continue
            if kind == 'SIDE':
                if cur is None: raise SystemExit('side before any block: %s %d' % (f, ln))
                cur['sides'].append((parts[1], parts[2], parts[3], parts[4], parts[5] if len(parts) > 5 else '-', ln)); continue
            raise SystemExit('unknown line kind %r in %s line %d' % (kind, f, ln))
    return blocks, texts


TOK = re.compile(r'\[[a-z?]+\]|[A-Z]')


def letters(s): return TOK.findall(s)


def num(x):
    if x in ('-', ''): return 0.0
    if '?' in x: return None
    return float(x)


def angle_deg(a):
    d, m, s = num(a[1]), num(a[2]), num(a[3])
    if None in (d, m, s): return None
    return d + m / 60 + s / 3600


def side_pieds(s):
    t, p = num(s[2]), num(s[3])
    if None in (t, p): return None
    return t * 6 + p


def fmt(p): return '%d T %g p' % (int(p // 6), round(p - 6 * (p // 6), 1))


def main():
    folder = sys.argv[1]
    blocks, texts = read(folder)
    print('blocks', len(blocks), ' angle lines', sum(len(b['angles']) for b in blocks), ' side lines', sum(len(b['sides']) for b in blocks), ' text lines', len(texts))
    allsides = {}
    nsum = nsine = ncos = 0; bad = []
    for b in blocks:
        tag = 'p.%s %s' % (b['page'], b['head'])
        ang = {}; b['later'] = []
        first_donc = min([s[5] for s in b['sides'] if s[0].startswith('Donc')] or [10 ** 9])
        for a in b['angles']:
            L = letters(a[0]); v = angle_deg(a)
            if len(L) != 3: print('   ODD ANGLE NAME', tag, a); continue
            if a[4] > first_donc: b['later'].append((v, a[0], L)); continue
            ang[L[1]] = (v, a[0], frozenset((L[0], L[2])))
        if 'right' in b:
            L = letters(b['right'])
            if L: ang.setdefault(L[0], (90.0, 'right', None))
        given = []; concl = []; seen_donc = False
        for s in b['sides']:
            nm = s[1].split(' ou ')[0]
            L = letters(nm); v = side_pieds(s)
            if len(L) != 2: print('   ODD SIDE NAME', tag, s); continue
            if s[0].startswith('Donc'): seen_donc = True
            key = frozenset(L); allsides.setdefault(key, []).append((v, b['page'], b['head'], s[0], s[1]))
            (concl if seen_donc else given).append((key, v, s))
        verts = set(letters(b['name']))
        print('\n%s   [points %s]' % (tag, ' '.join(sorted(verts))))
        for k, v in list(ang.items()):
            if k not in verts or (v[2] is not None and not v[2] <= verts):
                print('   OUTSIDE the triangle: angle', v[1], '%.4f' % v[0] if v[0] is not None else '?'); del ang[k]
        for lst in (given, concl):
            for it in list(lst):
                if not it[0] <= verts: print('   OUTSIDE the triangle: side', it[2][0], it[2][1], fmt(it[1]) if it[1] is not None else '?'); lst.remove(it)
        later = [a for a in b['later'] if a[0] is not None]
        if any(v[0] is None for v in ang.values()) or any(v is None for _, v, _ in given + concl):
            print('   HAS AN UNREAD FIGURE: not held'); bad.append((tag, 'unread')); continue
        if len(verts) != 3:
            print('   NOT HELD: %d points' % len(verts), b['angles'], b['sides']); bad.append((tag, 'points')); continue
        printed3 = [k for k, v in ang.items() if v[1] != 'right']
        if len(ang) == 3:
            d = (sum(v[0] for v in ang.values()) - 180) * 3600; nsum += 1
            print('   SUM   %+.0f"' % d + ('' if abs(d) < 0.5 else '   <-- not 180'))
            if abs(d) >= 0.5: bad.append((tag, 'SUM %+.0f"' % d))
        if len(ang) == 1 and len(given) == 3 and not concl:
            print('   (three sides before any "Donc": the last, %s, is taken as concluded)' % given[-1][2][1]); concl = [given.pop()]
        if len(ang) >= 2 and given:
            A = {k: v[0] for k, v in ang.items()}
            if len(A) == 2:
                third = (verts - set(A)).pop(); A[third] = 180 - sum(A.values())
            gk, gv, gs = given[0]
            opp = lambda key: (verts - key).pop()
            for (k, v, s) in concl + given[1:]:
                calc = gv * math.sin(math.radians(A[opp(k)])) / math.sin(math.radians(A[opp(gk)])); nsine += 1
                d = v - calc; flag = '' if abs(d) <= max(3.0, calc * 3e-5) else '   <-- off'
                print('   SINE  %s %s printed %s, reckoned %s: %+.1f pieds%s' % (s[0], s[1], fmt(v), fmt(calc), d, flag))
                if flag: bad.append((tag, 'SINE %s %+.1f pieds' % (s[1], d)))
        elif len(ang) == 1 and len(given) == 2:
            (v0, (a0, nm, arms)), = ang.items()
            ks = [k for k, _, _ in given]
            if all(v0 in k for k in ks) and concl:
                p, q = given[0][1], given[1][1]
                calc = math.sqrt(p * p + q * q - 2 * p * q * math.cos(math.radians(a0))); ncos += 1
                for (k, v, s) in concl:
                    if v0 in k: print('   NOT HELD: concluded side', s[1], 'touches the angle'); bad.append((tag, 'form')); continue
                    d = v - calc; flag = '' if abs(d) <= max(3.0, calc * 3e-5) else '   <-- off'
                    print('   COS   %s %s printed %s, reckoned %s: %+.1f pieds%s' % (s[0], s[1], fmt(v), fmt(calc), d, flag))
                    if flag: bad.append((tag, 'COS %s %+.1f pieds' % (s[1], d)))
                # the two other angles, for whoever wants them
                g = math.degrees(math.asin(min(1, q * math.sin(math.radians(a0)) / calc))); e = math.degrees(math.asin(min(1, p * math.sin(math.radians(a0)) / calc)))
                print('         the angles opposite the given sides come to %.4f and %.4f degrees' % (e, g))
                for (lv, lnm, LL) in later:
                    if set(LL) <= verts:
                        oppk = frozenset(verts - {LL[1]}); osd = [gv2 for gk2, gv2, _ in given if gk2 == oppk]
                        if osd:
                            calc_a = math.degrees(math.asin(min(1, osd[0] * math.sin(math.radians(a0)) / calc)))
                            print('   ANG   %s printed %.4f, reckoned %.4f: %+.0f"' % (lnm, lv, calc_a, (lv - calc_a) * 3600))
                    else: print('         (angle %s %.4f, printed after the conclusion, is not of this triangle)' % (lnm, lv))
            else:
                print('   NOT HELD: one angle, two sides, not between them', b['angles'], b['sides']); bad.append((tag, 'form'))
        else:
            print('   NOT HELD: %d angles, %d given, %d concluded' % (len(ang), len(given), len(concl)), b['angles'], b['sides']); bad.append((tag, 'form'))
    print('\nSAME SIDE IN SEVERAL PLACES (only those whose values differ)')
    for key, L in sorted(allsides.items(), key=lambda x: ''.join(sorted(x[0]))):
        vals = sorted(set(v for v, *_ in L if v is not None))
        if len(vals) > 1:
            print('  ', ''.join(sorted(key)), ' | '.join('%s (p.%s %s%s)' % (fmt(v), pg, (w + ' ') if w != '-' else '', hd[:28]) for v, pg, hd, w, nm in L))
    print('\nsides named: %d; with one value throughout: %d' % (len(allsides), sum(1 for L in allsides.values() if len(set(v for v, *_ in L)) == 1)))
    print('checks made: SUM %d, SINE %d, COS %d; flagged: %d' % (nsum, nsine, ncos, len(bad)))
    for t, w in bad: print('   FLAG', t, '|', w)


if __name__ == '__main__':
    main()
