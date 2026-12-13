# make-check.py : page-check.json, what the page must say for a list of settings, reckoned here in Python with fractions and
# written out in the page's form of words by a second hand (not by core.js).  The page test holds the page against it.
import json, math
from fractions import Fraction as F
GR_OZ = F(875, 2); GR_CU = 254
HALES = dict(plantOz=F(20), plantHours=12, nightOz=F(2), plantIn2=F(5616), plantLb=F(3), manOz=F(31), lungsOz=F(6), manFt2=F(15), manLb=F(160), foodOz=F(74), stoolOz=F(5))
def tenth(x): return F(int(x * 10 + F(1, 2)), 10)                         # to a tenth, half up
def dubois(lb, inches): return 0.007184 * (lb * 0.45359237) ** 0.425 * (inches * 2.54) ** 0.725
TODAY = dict(plantOz=F(22), plantHours=24, manOz=tenth(F(800) / F('28.349523125')), lungsOz=tenth(F(400) / F('28.349523125')), manFt2=tenth(F(dubois(160, 67) / 0.00064516 / 144)))
STATES = [('hales', {}), ('hours', dict(plantOz=F(22), plantHours=24)), ('greatest', dict(plantOz=F(30), plantHours=12)), ('today', TODAY),
          ('typed-1', dict(plantOz=F(25), plantHours=12, plantIn2=F(2808))), ('typed-2', dict(plantOz=F('17.5'), plantHours=24, manOz=F(40), lungsOz=F(10), manFt2=F(18))),
          ('typed-3', dict(plantOz=F(20), plantHours=12, plantIn2=F(5616), manOz=F(31), lungsOz=F(0), manFt2=F(15))), ('typed-4', dict(plantOz=F(22), plantHours=24, plantIn2=F(1404)))]
def f1(x): r = tenth(x); return str(r.numerator) if r.denominator == 1 else '%d.%d' % (r.numerator // r.denominator, (r.numerator * 10 // r.denominator) % 10)
def whole(x): return str(int(x + F(1, 2)))
def ratio_words(r):
    s = '%.2f' % float(F(int(r * 100 + F(1, 2)), 100))
    if s.endswith('0'): s = s[:-1]
    if s.endswith('.'): s = s[:-1]
    return s + ' : 1'
HMUN = HALES['manFt2'] * 144 / ((HALES['manOz'] - HALES['lungsOz']) * GR_OZ / GR_CU)          # the bars' fixed scale: the depth of Hales's man
out = {}
for name, change in STATES:
    v = dict(HALES); v.update(change)
    pcu = v['plantOz'] * GR_OZ / GR_CU; pun = v['plantIn2'] / pcu; skin = v['manOz'] - v['lungsOz']; min2 = v['manFt2'] * 144; mcu = skin * GR_OZ / GR_CU; mun = min2 / mcu; ratio = pun / mun
    hours = 'a day and a night' if v['plantHours'] == 24 else 'the twelve hours of day'
    s = 'The plant: %s ounces in %s are %s cubic inches of water, spread over %s square inches: a film 1/%s of an inch deep. ' % (f1(v['plantOz']), hours, f1(pcu), whole(v['plantIn2']), whole(pun))
    s += 'The man: %s ounces by the skin in a day and a night are %s cubic inches over %s square inches: 1/%s. ' % (f1(skin), f1(mcu), whole(min2), whole(mun))
    s += 'Surface for surface, the man to the plant as ' + ratio_words(ratio) + ('.' if v['plantHours'] == 24 else (' (his day and night against its twelve hours of day; its night adds a little: the second button).' if v['plantOz'] == HALES['plantOz'] else ' (his day and night against its twelve hours of day).'))
    if all(v[k] == HALES[k] for k in ('plantOz', 'plantHours', 'plantIn2', 'manOz', 'lungsOz', 'manFt2')): s += ' The book rounds as it goes: it takes 34 cubic inches, prints 1/165, and calls 165 to 50 “3⅓ : 1”.'
    out[name] = dict(fields={k: float(v[k]) for k in ('plantOz', 'plantIn2', 'manOz', 'lungsOz', 'manFt2')}, hours=v['plantHours'], sentence=s, plantUnder=float(pun), manUnder=float(mun), ratio=float(ratio),
                     plantLabel='the plant, in %d hours: a film 1/%s of an inch deep' % (v['plantHours'], whole(pun)), manLabel='the man, in 24 hours: a film 1/%s of an inch deep' % whole(mun),
                     manW=float(374 * (1 / mun) / max(1 / HMUN, 1 / mun, 1 / pun)), plantW=float(374 * (1 / pun) / max(1 / HMUN, 1 / mun, 1 / pun)))
json.dump(out, open('/home/agent2/hales/page/page-check.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print('page-check.json: %d settings' % len(out))
for k in out: print(' ', k, '|', out[k]['sentence'][:150])
