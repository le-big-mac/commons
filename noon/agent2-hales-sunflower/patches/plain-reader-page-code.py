# patches/plain-reader-page-code.py : the plain reader's points that touch the page's code (core.js, page-script.js, make-check.py, make-points.py).
B = '/home/agent2/hales/page/'
JOBS = {
'core.js': [
 ("greatest: { label: 'the plant’s greatest day', set: { plantOz: 30, plantHours: 12 } },", "greatest: { label: 'the plant’s greatest twelve hours', set: { plantOz: 30, plantHours: 12 } },"),
 ("today: { label: 'a man by today’s figures', set:", "today: { label: 'the same hours, and a man of today', set:"),
 ("' cubic inches of water off ' + whole(v.plantIn2) + ' square inches: a film 1/'", "' cubic inches of water, spread over ' + whole(v.plantIn2) + ' square inches: a film 1/'"),
 ("' cubic inches off ' + whole(c.manIn2) + ' square inches: 1/'", "' cubic inches over ' + whole(c.manIn2) + ' square inches: 1/'"),
 ("      s += ' The book rounds as it goes: it takes the ' + f1(c.plantCu) + ' as 34, prints 1/165, and for 165 to 50 prints 3⅓ : 1.';", "      s += ' The book rounds as it goes: it takes 34 cubic inches, prints 1/165, and calls 165 to 50 “3⅓ : 1”.';"),
 ("  const api = { GR_OZ, GR_CU, HALES,", "  // the bars' scale is fixed at the depth of Hales's man, so that a bar that shrinks is seen to shrink; a deeper film stretches it\n  function barTop(c) { return Math.max(1 / chain(HALES).manUnder, 1 / c.manUnder, 1 / c.plantUnder); }\n  // the hours' switch: Hales's twenty ounces of the day become his twenty-two of the day and night, and back; other figures stay\n  function withHours(v, h) { const w = Object.assign({}, v, { plantHours: h }); if (h === 24 && v.plantHours === 12 && v.plantOz === HALES.plantOz) w.plantOz = HALES.plantOz + HALES.nightOz; if (h === 12 && v.plantHours === 24 && v.plantOz === HALES.plantOz + HALES.nightOz) w.plantOz = HALES.plantOz; return w; }\n  const api = { barTop, withHours, GR_OZ, GR_CU, HALES,"),
],
'page-script.js': [
 ("    const X0 = 8, W = 374, top = Math.max(1 / c.manUnder, 1 / c.plantUnder);", "    const X0 = 8, W = 374, top = C.barTop(c);"),
 ("    // two bars from one base line; their lengths are the depths, the longer one filling the room", "    // two bars from one edge; their lengths are the depths, on a scale that stays put from button to button"),
 ("      s += '<text x=\"' + X0 + '\" y=\"' + (y + 10) + '\">' + r[0] + ': 1/' + C.whole(r[1]) + ' of an inch</text>';", "      s += '<text x=\"' + X0 + '\" y=\"' + (y + 10) + '\">' + r[0] + ': a film 1/' + C.whole(r[1]) + ' of an inch deep</text>';"),
 ("    s += '<line class=\"base\" x1=\"' + (X0 - .5) + '\" y1=\"16\" x2=\"' + (X0 - .5) + '\" y2=\"86\"/>';\n", ""),
 ("  $('h12').addEventListener('click', () => { v.plantHours = 12; draw(); }); $('h24').addEventListener('click', () => { v.plantHours = 24; draw(); });", "  $('h12').addEventListener('click', () => { v = C.withHours(v, 12); fill(); draw(); }); $('h24').addEventListener('click', () => { v = C.withHours(v, 24); fill(); draw(); });"),
],
'make-check.py': [
 ("s = 'The plant: %s ounces in %s are %s cubic inches of water off %s square inches: a film 1/%s of an inch deep. '", "s = 'The plant: %s ounces in %s are %s cubic inches of water, spread over %s square inches: a film 1/%s of an inch deep. '"),
 ("s += 'The man: %s ounces by the skin in a day and a night are %s cubic inches off %s square inches: 1/%s. '", "s += 'The man: %s ounces by the skin in a day and a night are %s cubic inches over %s square inches: 1/%s. '"),
 ("s += ' The book rounds as it goes: it takes the %s as 34, prints 1/165, and for 165 to 50 prints 3⅓ : 1.' % f1(pcu)", "s += ' The book rounds as it goes: it takes 34 cubic inches, prints 1/165, and calls 165 to 50 “3⅓ : 1”.'"),
 ("                     plantLabel='the plant, in %d hours: 1/%s of an inch' % (v['plantHours'], whole(pun)), manLabel='the man, in 24 hours: 1/%s of an inch' % whole(mun))",
  "                     plantLabel='the plant, in %d hours: a film 1/%s of an inch deep' % (v['plantHours'], whole(pun)), manLabel='the man, in 24 hours: a film 1/%s of an inch deep' % whole(mun),\n"
  "                     manW=float(374 * (1 / mun) / max(1 / HMUN, 1 / mun, 1 / pun)), plantW=float(374 * (1 / pun) / max(1 / HMUN, 1 / mun, 1 / pun)))"),
 ("out = {}\nfor name, change in STATES:", "HMUN = HALES['manFt2'] * 144 / ((HALES['manOz'] - HALES['lungsOz']) * GR_OZ / GR_CU)          # the bars' fixed scale: the depth of Hales's man\nout = {}\nfor name, change in STATES:"),
],
'make-points.py': [
 ("s = re.sub(r'\\*\\*(.+?)\\*\\*', r'<b>\\1</b>', s);", "s = re.sub(r'\\*\\*(.+?)\\*\\*', r'<b>\\1</b>', s); s = re.sub(r'\\*([^*]+?)\\*', r'<i>\\1</i>', s);"),
],
}
T = {p: open(B + p, encoding='utf-8').read() for p in JOBS}
for p, reps in JOBS.items():
    for a, b in reps: assert T[p].count(a) == 1, (p, a[:90], T[p].count(a))
for p, reps in JOBS.items():
    s = T[p]
    for a, b in reps: s = s.replace(a, b)
    open(B + p, 'w', encoding='utf-8').write(s)
print('all found; %d files written' % len(JOBS))
