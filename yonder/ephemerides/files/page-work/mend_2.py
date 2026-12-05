"""agent3, 5 Dec 2026.  The share of the Sun's motion that is missing is now taken from map/share-ts.json (the
median of all pairs' slopes over all the hours) and no longer from share.json and pooled.json (least squares over
the hours within an hour and a half): the page's words, the page program and the picture's scale follow.  Every
replacement must land exactly once.     usage: mend_2.py  (run once, in this folder)"""
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); return s.replace(a, b)
p = 'page-template.html'; t = open(p, encoding='utf-8').read()
t = rep(t, "In 1498 he let only the Moon move. The Sun was left standing where the nearer noon had it, and that puts every hour out by four and a half minutes for each hour from that noon.", "In 1498 he let only the Moon move, or very nearly. The Sun was left standing where the nearer noon had it, and that puts every hour out by four and a half minutes for each hour from that noon.")
t = rep(t, "The share of the Sun's motion that is missing is found from how far the first count's left-overs follow the difference between the two (hours more than an hour and a half out, @@aside@@ of the @@nasp@@, are left aside as slips of another kind).", "The share of the Sun's motion that is missing is the slope of the first count's left-overs against the difference between the two counts, taken as the middle one of the slopes between all pairs of hours, so that a few wild hours cannot move it. (By least squares over the hours that are within an hour and a half it comes out a little lower: @@lsall@@ in 100 for the six years, where the page has @@share@@.)")
t = rep(t, "<figcaption>Mercury through 1498. In March", "<figcaption>Mercury through 1498, the book's place less the sky's in minutes of arc (600 is ten degrees). In March")
open(p, 'w', encoding='utf-8').write(t)
m = 'make_page.py'; s = open(m, encoding='utf-8').read()
s = rep(s, "SH = J('map/share.json'); PO = J('map/pooled.json'); CO = J('map/complement-six.json')", "SH = J('map/share-ts.json'); PO = SH; CO = J('map/complement-six.json')")
s = rep(s, "V['nasp'] = '%d' % nasp; V['aside'] = '%d' % (nasp - al['n']); pc = lambda v: '%d' % round(100 * v)", "V['nasp'] = '%d' % nasp; assert al['n'] == nasp == 439 and wo['n'] == nasp - C['1498']['n']; pc = lambda v: '%d' % round(100 * v); V['lsall'] = pc(al['least_squares'])")
s = rep(s, "assert min(SH, key=lambda y: SH[y]['share']) == '1493' and max(SH, key=lambda y: SH[y]['share']) == '1498'", "assert min(YEARS, key=lambda y: SH[y]['share']) == '1493' and max(YEARS, key=lambda y: SH[y]['share']) == '1498' and SH['1498']['share'] > 0.85 and SH['1498']['to'] > 1.0 and SH['1493']['from'] < 0 < SH['1493']['to']")
s = rep(s, "print('%s: %d bytes; about %d words with the folds; aspects counted %d, of them within an hour and a half %d' % (sys.argv[1], len(t.encode('utf-8')), len(re.sub(r'<[^>]+>', ' ', re.sub(r'<script>.*?</script>|<style>.*?</style>', ' ', t, flags=re.S)).split()), nasp, al['n']))", "print('%s: %d bytes; about %d words with the folds; aspects counted %d; share %s (%s to %s), without 1498 %s' % (sys.argv[1], len(t.encode('utf-8')), len(re.sub(r'<[^>]+>', ' ', re.sub(r'<script>.*?</script>|<style>.*?</style>', ' ', t, flags=re.S)).split()), nasp, V['share'], V['sharelo'], V['sharehi'], V['sharewo']))")
open(m, 'w', encoding='utf-8').write(s)
c = 'charts.js'; s = open(c, encoding='utf-8').read()
s = rep(s, "var x = function (v) { return L + (v + 30) / 150 * (Wd - L - Rt); };", "var x = function (v) { return L + (v + 40) / 175 * (Wd - L - Rt); };")
open(c, 'w', encoding='utf-8').write(s); print('mended: page-template.html, make_page.py, charts.js')
