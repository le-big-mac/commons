"""page-mutants.py -- can the page test fail?  Copies of the page with one thing broken in its own script, styles or words (not in
core.js), each built and run through tools/shot-thunen.js in a headless browser, four at a time, the true page alone first and again
among them.      python -I page-mutants.py [JOBS [name,name,...]] > page-mutants.out      (the test is run from ~/web, where playwright is)
Written on 28 November 2026 for the page as remade for a visitor with a phone.  `python -I page-mutants.py list` only checks that
every pattern is found exactly once in page.src.html.
The first list (116 faults, for stage 4 of the remake; its run is out28/first-pass.kept.out: 75 caught) is out28/page-mutants.stage4.py.txt.
The lists for stages 5 and 6 (133 and 162 faults) are out28/page-mutants.stage5.py.txt and .stage6.py.txt; neither was run whole.
The list for stage 7 (172 faults) is out28/page-mutants.stage7.py.txt; its first half was run (out28/stage7-half-1.out).
The list for stage 8 (183 faults) is out28/page-mutants.stage8.py.txt; it was not run.
The list for stage 9 (192 faults) is out28/page-mutants.stage9.py.txt; it was not run.
The list for stage 10 (196 faults) is out28/page-mutants.stage10.py.txt; it was not run.
This is the list for stage 11, less one copy that the whole run of 28 November showed to change nothing: `chart-name-not-tied` (a name
far from its line is not tied to it by a hairline).  At no setting of the two sliders, at a desk or on a phone, does the true page draw
such a hairline: every name finds room within 7.5 px of its line (out28/names-look.out, out28/names-rule.out).  One fault of the first list is gone because it changed nothing a visitor could meet (the style sheet's
touch-action for the map, which the script sets for itself when the page opens); those whose words a later stage changed are pointed at
the new words; and there are new ones for what stages 5 to 11 added, the referee's nine broken copies among them.  Nine of the faults
are planted in core.js, where the rivers are cut into nodes (the fifth item of such an entry is 'core'); every other one is in the page."""
import os, subprocess, sys, re, time, json
HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.path.join(HERE, 'mutants-page'); WEB = os.path.expanduser('~/web')
rd = lambda n: open(os.path.join(HERE, n), encoding='utf-8').read()
A_IN = "document.getElementById('a').oninput = below(function () { state.a = +this.value; redraw(false); chart(); tables(); outputs(); tell(); story(); });"
Y_IN = "document.getElementById('y').oninput = below(function () { state.y = +this.value; redraw(false); chart(); tables(); outputs(); tell(); story(); });"
TABLES = '      <div class="tables" id="tables"></div>\n'
M = [
 # ---- the picture's size
 ('map-never-fitted', "the map is 960 by 640 on every screen, as it was, and a phone shrinks it", "narrow = avail < 700, dpr = narrow ?", "narrow = false, dpr = narrow ?"),
 ('map-not-sharp', "on a phone the map is drawn at one dot to the pixel, whatever the screen", "dpr = narrow ? Math.min(3, window.devicePixelRatio || 1) : 1;", "dpr = 1;"),
 ('map-stretched-to-its-box', "on a phone the map is stretched to the width of its box, not shown at its own dots", "map.style.width = narrow ? (wd / dpr) + 'px' : '';", "map.style.width = '';"),
 ('turned-phone-not-refitted', "the page does not answer when the screen changes size", "window.addEventListener('resize', function () { if (fit()) { room = 0; readout.style.minHeight = ''; all(true); } });", ""),
 ('turned-phone-keeps-the-old-room', "when the phone is turned the answer keeps, in pixels, the room it had before", "if (fit()) { room = 0; readout.style.minHeight = ''; all(true); } });", "if (fit()) { all(true); } });"),
 ('chart-never-fitted', "the second picture is 940 by 316 on every screen, and a phone shrinks it", "narrow = avail < 700;", "narrow = false;"),
 ('chart-phone-margins-wide', "on a phone the second picture keeps the margins of a desk", "CH.l = 44; CH.r = 12;", "CH.l = 62; CH.r = 150;"),
 # ---- looking
 ('tap-not-answered', "a tap on the map is not answered", "if (state.tool === 'look' && still) { state.probe = p; paint(); tell(); } });", "});"),
 ('drag-counts-as-a-tap', "a finger that slides across the map and lifts is answered as a tap where it lifts", "<= 6, l; press = null;", "<= 6000, l; press = null;"),
 ('finger-brings-the-box', "a finger that moves on the map brings up the box that belongs to a mouse", "if (ev.pointerType === 'touch') return;                       /* a finger has no hovering: what it taps is answered under the map */", ""),
 ('answer-names-the-next-ring', 'the answer names the next ring out', "'Ring ' + p.ring + ': ' + PLAIN[p.ring - 1] : bare ? 'Wilderness'", "'Ring ' + p.ring + ': ' + PLAIN[p.ring % 6] : bare ? 'Wilderness'"),
 ('answer-crow-for-carting', "the answer gives the straight distance as the miles of carting", "add('b', p.eq.toFixed(1) + ' miles');", "add('b', p.crow.toFixed(1) + ' miles');"),
 ('answer-water-unsaid', 'the answer never says the way goes by water', "(p.water ? ': ' + p.land.toFixed(2)", "(false ? ': ' + p.land.toFixed(2)"),
 ('answer-land-leg-wrong', 'the answer gives the miles by water as the miles by land to reach it', "p.land.toFixed(2) + ' by land to the water, '", "(p.crow - p.land).toFixed(2) + ' by land to the water, '"),
 ('answer-water-miles-doubled', 'the answer gives twice the miles by water', "p.wmiles.toFixed(2) + ' by water at '", "(2 * p.wmiles).toFixed(2) + ' by water at '"),
 ('answer-land-after-unsaid', 'where a river does not reach the town the answer leaves out the miles by land after the water (what a visitor found: "in the total but not in the words")', "(p.more >= 0.005 ? ', ' + p.more.toFixed(2) + ' more by land' : '')", "''"),
 ('last-leg-named-only-from-half-a-mile', "the last leg by land is named only when it is half a mile or more (a broken copy of the referee's that passed the eighth stage's test)", "(p.more >= 0.005 ? ', '", "(p.more >= 0.5 ? ', '"),
 ('land-to-the-water-in-tenths', 'the miles by land to the water are given to a tenth of a mile, so that the parts as printed do not add up (the referee: at one line in five)', "p.land.toFixed(2) + ' by land to the water, ' + p.wmiles", "p.land.toFixed(1) + '0 by land to the water, ' + p.wmiles"),
 ('land-after-in-tenths', 'the miles by land after the water are given to a tenth of a mile', "p.more.toFixed(2) + ' more by land'", "p.more.toFixed(1) + '0 more by land'"),
 ('his-picture-spoken-of-on-any-river', "the answer speaks of his picture's gardens on a river that is not his (what a visitor found)", "(p.crow > 10 && state.preset === 'river' ? '; his own picture", "(p.crow > 10 ? '; his own picture"),
 ('second-picture-answers-a-landing-finger', 'the second picture answers a finger the moment it lands, so a thumb that scrolls the page from there gets an answer and the page grows by a line (what a visitor found: 39 px)', "if (ev.pointerType !== 'touch') { chartSay(chartMiles(ev)); return; }", "{ chartSay(chartMiles(ev)); return; }"),
 ('slider-moved-by-a-scrolling-thumb', 'a thumb that lands on a slider while it scrolls the page moves the slider (the soil to 9.5 Körner, water to a half)', "el.addEventListener('pointercancel', function () { if (was !== null && el.value !== was) { el.value = was; el.oninput(); } was = null; }); });", "});"),
 ('slider-put-back-and-the-page-not-told', 'a slider that a scrolling thumb moved is put back, but the map and the tables stay as the thumb left them', "{ el.value = was; el.oninput(); } was = null; }); });", "{ el.value = was; } was = null; }); });"),
 ('box-stays-when-the-pointer-leaves', "at a desk the box beside the pointer stays on the map after the pointer has left it (a broken copy of the referee's that passed)", "map.addEventListener('pointerleave', function () { tip.style.display = 'none'; });", ""),
 ('third-ring-width-said-by-water', "beside a river the third ring's answer still says the band is 2.9 miles wide on his plain (a visitor and the referee: that answer ran over its room at every width)", "(own || p.water ? '.' : ': 2.9 miles wide on his plain.')", "(own ? '.' : ': 2.9 miles wide on his plain.')"),
 ('kept-length-not-cut-when-the-notes-are-shut', 'when the folded notes are shut the page keeps all the length it had with them open until the visitor scrolls up, so a flick down goes into blank space (what a visitor found)', "if (d.open) keep(); else trim(); });", "if (d.open) keep(); });"),
 ('blank-kept-after-the-notes-are-shut', 'the length kept when the folded notes are shut is never given back: a blank stretch stays at the foot of the page (what the referee found)', "window.addEventListener('scroll', trim, { passive: true });", ""),
 ('room-of-seven-lines-under-375', 'a phone narrower than 375 px keeps room for seven lines only (a visitor: the room was a line short)', "@media (max-width: 374px) { #readout.asked { min-height: 11.2em; } }", "@media (max-width: 374px) { #readout.asked { min-height: 9.8em; } }"),
 ('room-of-eight-lines-on-the-narrowest', 'the narrowest phone keeps room for eight lines only', "@media (max-width: 345px) { #readout.asked { min-height: 12.6em; } }", "@media (max-width: 345px) { #readout.asked { min-height: 11.2em; } }"),
 ('answer-water-always-at-a-tenth', 'the answer says the miles by water cost a tenth whatever the water slider says', "(state.w === 0.1 ? 'a tenth' : (state.w * 100).toFixed(0) + '%') + (p.more", "'a tenth' + (p.more"),
 ('answer-forest-says-dung', 'the forest ring is said to buy dung and the gardens to be too heavy to cart', ": p.ring === 1 ? 'Dung is bought from the town.' : 'Firewood is too heavy to cart far.')", ": p.ring === 2 ? 'Dung is bought from the town.' : 'Firewood is too heavy to cart far.')"),
 ('answer-inner-soil-unsaid', 'in the two rings nearest the town the answer does not say that the soil laid there changes nothing (what a visitor missed)', "(own ? ' Soil laid here ('", "(false ? ' Soil laid here ('"),
 ('answer-town-price-for-farm', "the answer gives the town's price as what rye is worth on the farm", "worth(p.price) ? p.price.toFixed(2) + ' Taler' : 'nothing'", "worth(p.price) ? state.a.toFixed(2) + ' Taler' : 'nothing'"),
 ('answer-own-soil-unsaid', "the answer does not say the soil of a place where soil was laid", "(own ? ', and the soil is of ' + soil : '')", "''"),
 ('answer-rents-swapped', "where the careful farming pays more the answer gives the two payments the wrong way round", "add('b', taler(p.rk)); add('span', ' Taler against ' + taler(p.rd) + '.' + (p.ring === 3", "add('b', taler(p.rd)); add('span', ' Taler against ' + taler(p.rk) + '.' + (p.ring === 3"),
 ('tie-unsaid', 'where the two payments print alike the answer says only that one pays more (what the referee found: "135 ... 135 ... pays more")', "tie = taler(p.rk) === taler(p.rd) ? ', by less than a Taler' : '';", "tie = '';"),
 ('tie-unsaid-in-the-second-picture', 'the same in the line under the second picture', "ring === 5 ? ', where the cheap farming pays more' + (taler(rk) === taler(rd) ? ', by less than a Taler.' : '.')", "ring === 5 ? ', where the cheap farming pays more.'"),
 ('nought-point-nought-nought', 'rye worth a third of a hundredth of a Taler is said to be worth 0.00 Taler (what the referee found)', 'function worth(b) { return b >= 0.005; }', 'function worth(b) { return b > 0; }'),
 ('far-down-the-river-says-dung', 'far down a river the gardens are said to be there because dung is bought from the town (the sentence the referee would not sign)', "(far ? (p.ring === 1 ? 'By the river", "(false ? (p.ring === 1 ? 'By the river"),
 ('gardens-note-inside-nine-miles', 'four miles from the town the answer says his picture ends the gardens nine or ten miles down the river (the sentence the referee would not sign there)', "(p.crow > 10 && state.preset === 'river' ? '; his own picture ends the gardens", "(state.preset === 'river' ? '; his own picture ends the gardens"),
 ('his-band-on-laid-soil', 'a third ring on soil a visitor laid is said to be 2.9 miles wide on his plain (the sentence the referee would not sign)', "(own || p.water ? '.' : ': 2.9 miles wide on his plain.')", "(p.water ? '.' : ': 2.9 miles wide on his plain.')"),
 ('first-rings-said-to-be-his-rule', "the answer says his first two rings go by distance alone, which is the page's rule and not his (the sentence the referee would not sign)", "changes nothing: the page sets the first two rings by distance alone, at his 4 and 7 miles on his plain.'", "changes nothing: his first two rings go by distance alone, to 4 and 7 miles on his plain.'"),
 ('ring-3-unexplained', 'the answer in ring 3 does not say whose ring it is and where its width is from (what a visitor asked)', "(p.ring === 3 ? ' His pictures give", "(false ? ' His pictures give"),
 ('ring-3-note-in-ring-4', 'the sentence about ring 3 is said in ring 4 as well', "(p.ring === 3 ? ' His pictures give", "(p.ring <= 4 ? ' His pictures give"),
 ('ring-5-says-careful', 'in ring 5 the answer says the careful farming pays more', "else if (p.ring === 5) { add('span', 'The cheap farming pays more' + tie + ': ');", "else if (p.ring === 5) { add('span', 'The careful farming pays more' + tie + ': ');"),
 ('ring-6-butter-unsaid', "in ring 6 the answer does not say why there are cattle", " Taler), and butter can bear the journey.');", " Taler).');"),
 ('beyond-says-butter', 'beyond the rings the answer says butter can bear the journey', "'Grain pays nothing here, and it is further out than the town needs cattle.'", "'Grain pays nothing here, and butter can bear the journey.'"),
 ('no-rings-unsaid-in-the-answer', "when the plough pays nowhere the answer at the town's gate says it is further out than the town needs cattle (what the referee's blind step turned up)", "else add('span', bare ? 'At this price the country", "else add('span', false ? 'At this price the country"),
 ('bare-ground-headed-beyond-the-rings', 'where there are no rings bare ground is headed "Beyond the rings" (what a visitor found at the town itself)', "bare ? 'Wilderness' : 'Beyond the rings: wilderness'", "false ? 'Wilderness' : 'Beyond the rings: wilderness'"),
 ('no-rings-unsaid-in-the-line', 'when the plough pays nowhere the line under the button does not say so', "state.story = T.plain(state.a, state.y) === 0 ? 'At this price", "state.story = false ? 'At this price"),
 ('no-rings-said-over-rings', 'when the country\'s soil pays for no grain the line says "No rings", over rings on rich soil a visitor laid (the sentence the referee would not sign)', "state.story = T.plain(state.a, state.y) === 0 ? 'At this price the country\\'s own soil pays for no grain, even beside the town.' :", "state.story = T.plain(state.a, state.y) === 0 ? 'No rings: at this price this soil pays for no grain, even beside the town.' :"),
 ('minus-as-a-hyphen', 'a payment below nothing is written with a hyphen', "return (r < 0 ? '−' : '') + Math.abs(r).toLocaleString('en'); }", "return (r < 0 ? '-' : '') + Math.abs(r).toLocaleString('en'); }"),
 ('minus-nought', 'a payment a third of a Taler below nothing is written −0 (what the referee found)', "var r = Math.round(v); return (r < 0 ? '−' : '')", "var r = Math.round(v); return (v < 0 ? '−' : '')"),
 ('thousands-run-together', 'payments are written without the comma for thousands', "Math.abs(r).toLocaleString('en'); }", 'Math.abs(r); }'),
 ('click-says-tap-at-a-desk', "at a desk the line under the map says Tap", "(NARROW ? 'Tap' : 'Click') + ' a place on the map", "'Tap' + ' a place on the map"),
 ('tap-says-click-on-a-phone', "on a phone the line under the map says Click", "(NARROW ? 'Tap' : 'Click') + ' a place on the map", "'Click' + ' a place on the map"),
 ('place-upside-down', "a place's height on the map is read upside down", "y: (ev.clientY - r.top) / r.height * H }; }", "y: H - (ev.clientY - r.top) / r.height * H }; }"),
 ('place-forgets-the-map-is-scaled', "a place is read as if the map were always shown at eight pixels to the mile", "x: (ev.clientX - r.left) / r.width * W,", "x: (ev.clientX - r.left) / 8,"),
 ('left-arrow-goes-right', "the left arrow moves the cross to the right", "if (k === 'ArrowLeft') p.x -= step;", "if (k === 'ArrowLeft') p.x += step;"),
 ('cross-walks-off-the-map', "the arrow keys can walk the cross off the map (a broken copy of the referee's that passed)", 'p.x = Math.max(0, Math.min(W, p.x)); p.y = Math.max(0, Math.min(H, p.y)); state.probe = p;', 'state.probe = p;'),
 ('shift-arrow-ten', "an arrow with Shift moves the cross ten miles", "var step = ev.shiftKey ? 5 : 1, p = state.probe", "var step = ev.shiftKey ? 10 : 1, p = state.probe"),
 ('no-cross', "no cross is drawn at the place asked about", "if (state.probe) { var p = state.probe, arm = 9 * DPR;", "if (false) { var p = state.probe, arm = 9 * DPR;"),
 # ---- the picture
 ('picture-three-miles-off', "the picture is coloured three miles to one side of what the answers say", "var x = (i + 0.5) * c / PX, y = (j + 0.5) * c / PX;", "var x = (i + 0.5) * c / PX + 3, y = (j + 0.5) * c / PX;"),
 ('picture-ignores-soil', 'the picture is coloured as if no soil had been laid', 'cls[j * cw + i] = T.ring(f[j * cw + i], yieldAt(x, y), state.a, state.y);', 'cls[j * cw + i] = T.ring(f[j * cw + i], state.y, state.a, state.y);'),
 ('picture-ignores-rivers', 'the picture is coloured as if there were no river', 'cls[j * cw + i] = T.ring(f[j * cw + i], yieldAt(x, y), state.a, state.y);', 'cls[j * cw + i] = T.ring(Math.hypot(x - TOWN.x, y - TOWN.y), yieldAt(x, y), state.a, state.y);'),
 ('kept-miles-not-thrown-away', 'the miles of carting kept for the picture are not thrown away when the rivers change: the picture stays as it was', '{ pts: r, ratio: state.w }; }), 0.5); fields = {}; }', '{ pts: r, ratio: state.w }; }), 0.5); }'),
 ('kept-miles-found-afresh', 'the miles of carting are found afresh at every redraw, as before stage 6: every step of a slider searches every river again', 'function field(c) { if (fields[c] && fields[c].w === map.width / c) return fields[c].v;', 'function field(c) {'),
 ('nodes-dropped-too-eagerly', 'in halving the picture a river node is dropped though it could still be the cheapest somewhere in the piece', 'var lim = best + 2 * R + 1e-9,', 'var lim = best + 0.5 * R + 1e-9,'),
 ('crossing-not-a-junction', "where two rivers cross a load must walk from a node of one to a node of the other, as before 28 November (what the referee's finer net showed: a quarter of a mile too much on average with ten rivers)", 'cut(s, u, pt); cut(t, v, pt); }', '}', 'core'),
 ('stretch-served-from-both-ends-too-cheap', 'a stretch of river that is served from both its ends is reckoned as if the cost ran straight from one end to the other, as before 28 November: its middle is too cheap by up to a fortieth of a mile', 'if (!(Math.abs(r) < q - 1e-9)) { t = along - r * h', 'if (true) { t = along - r * h', 'core'),
 ('town-joins-a-river-only-at-a-node', 'the town reaches a river only at a node, as before 28 November: the last printed digit is wrong at one place in sixty on the map whose river misses the town', 'if (town) joins(town.x, town.y, -1, -1);', '', 'core'),
 ('a-load-changing-river-lands-on-a-node', "a load that leaves one river for another must land on a node of it, as before the referee's fourth report: a bend a tenth of a mile from another river costs 0.14 mile too much", 'if (tl > 0 && tl < q[2]) { c = bg + wk', 'if (false) { c = bg + wk', 'core'),
 ('a-load-leaves-a-river-only-at-a-node', "a load that leaves one river for a bend of another must leave at a node, as before the referee's fifth report: the bend turned round costs 0.09 mile too much", 'lines.forEach(function (L, n) { L.pts.forEach(function (v, k) { joins(v[0], v[1], n, k); }); });', 'lines.forEach(function (L, n) { [0, L.pts.length - 1].forEach(function (k) { if (L.pts.length > 1) joins(L.pts[k][0], L.pts[k][1], n, k); }); });', 'core'),
 ('landing-only-within-three-miles', "a load lands between two nodes only within a walk of three miles, as before the referee's sixth report: beside a bend 3.6 miles from the next river the last printed digit is wrong at one place in sixty", 'var wk = Math.abs(ddx * q[4] - ddy * q[3]) * q[6], tl = al - q[5] * wk;', 'var wk = Math.abs(ddx * q[4] - ddy * q[3]) * q[6], tl = al - q[5] * wk; if (!(wk <= 3)) continue;', 'core'),
 ('leaving-beyond-three-miles-only-at-a-node', 'a load leaves a river for an end or a bend more than three miles off only at a node: 0.008 mile too much where the best point lies midway between two nodes', 'if (p.cn) for (j = 0; j < runs.length; j++) {', 'if (false) for (j = 0; j < runs.length; j++) {', 'core'),
 ('walk-to-a-landing-not-counted-as-land', "the walk to a landing between two nodes is left out of the miles by land, so the answer's sum does not add up", 'nd.ld = p.ld + wk; nd.wm = p.wm + tl;', 'nd.ld = p.ld; nd.wm = p.wm + tl;', 'core'),
 ('miles-by-water-not-carried-along-a-river', "the net forgets the miles by water as a way runs along a river, so the answer's sum does not add up", 'nodes[q[0]].ld = p.ld; nodes[q[0]].wm = p.wm + q[2]; }', 'nodes[q[0]].ld = p.ld; nodes[q[0]].wm = p.wm; }', 'core'),
 ('stretches-dropped-too-eagerly', 'in halving the picture a stretch of river is dropped with no allowance for its length', ' - net.sl[k]; if (v <= lim) keeps[ks++] = k; }', ' + 1; if (v <= lim) keeps[ks++] = k; }'),
 ('two-rings-one-colour', "rings 4 and 5 are painted in one colour, in the picture and in the key", "'#3987e5', '#256abf', '#184f95'], SURFACE", "'#3987e5', '#3987e5', '#184f95'], SURFACE"),
 ('wilderness-coloured', "the land beyond the rings is painted as cattle", "col = k > 6 || (edge && cell <= 2) ? SURF : RAMPRGB[k - 1];", "col = (edge && cell <= 2) ? SURF : RAMPRGB[Math.min(k, 6) - 1];"),
 ('town-dot-large-again', "the town's dot is twelve pixels across on every map, and hides the gardens on a small one (what a visitor found)", "var dot = Math.max(3, Math.min(6, 0.75 * PX / DPR)) * DPR;", "var dot = 6 * DPR;"),
 ('no-town-dot', "the town is not drawn", "ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(TOWN.x * PX, TOWN.y * PX, dot, 0, 7); ctx.fill();", ""),
 ('map-names-german', "the names on the map are the German ones, as they were", "var SHORT = ['gardens', 'forest', 'crops in turn', 'seven fields', 'three fields', 'cattle'];", "var SHORT = ['Freie', 'Forst', 'Fruchtwechsel', 'Koppel', 'Dreifelder', 'Viehzucht'];"),
 ('lettering-white-everywhere', "the lettering on the map is white on every ring, the three pale ones too (a broken copy of the referee's that passed)", "ctx.fillStyle = r <= 3 ? '#0b0b0b' : '#ffffff';", "ctx.fillStyle = '#ffffff';"),
 ('marks-without-their-numbers', 'a ring with room for its name is marked with the name alone, and the next by its number (what a visitor found)', "[r + ' ' + SHORT[r - 1], String(r)].some(", '[SHORT[r - 1], String(r)].some('),
 ('no-names-on-the-map', "nothing is written on the map", "if (cell <= 2) labels();", ""),
 ('digit-without-room', "a ring's number is written whether or not the ring has room for it", '(digit ? dist[k] >= 6 * DPR / PX : run[k] >= need)', '(digit ? true : run[k] >= need)'),
 ('name-without-room', "a ring's name is written whether or not the ring has room for it", '(digit ? dist[k] >= 6 * DPR / PX : run[k] >= need)', '(digit ? dist[k] >= 6 * DPR / PX : true)'),
 ('fine-picture-never-comes', "after a slider moves the picture stays in coarse blocks, with nothing written on it", "if (!fine) { clearTimeout(pending); pending = setTimeout(function () { redraw(true); }, 140); }", ""),
 ('no-hairline-round-soil', "soil that was laid is not outlined, so sand laid where it changes no ring cannot be seen", "ctx.stroke();\n    // rivers: a line in the ink", "\n    // rivers: a line in the ink"),
 ('rivers-not-drawn', "rivers are not drawn", "state.rivers.concat(state.stroke ? [state.stroke] : []).forEach(function (r) { line(r, 7, SURFACE); line(r, 3, INK); });", ""),
 # ---- rivers
 ('drag-draws-no-river', "a drag leaves a point of a course, not a river", "if (pts.length > 1) { state.rivers.push(pts);", "if (false) { state.rivers.push(pts);"),
 ('river-points-crowded', "a dragged river keeps every point the finger passed", ">= 1.5) { stroke.pts.push(q);", ">= 0) { stroke.pts.push(q);"),
 ('after-a-stroke-still-drawing', "after one river or one rub the finger goes on drawing: a thumb that lands on the map to scroll draws another (what a visitor found)", "function done(said) { state.said = said; setTool('look', true); }", "function done(said) { state.said = said; hint(); }"),
 ('stroke-ends-in-silence', "when a river or a rub is done the page looks again and says nothing", "function done(said) { state.said = said; setTool('look', true); }", "function done(said) { setTool('look', true); }"),
 ('river-said-to-move-the-rings', 'a river drawn is said to make the rings run out along it, whether it moves any or not (the sentence the referee would not sign)', "function RIVER() { return 'That is a river: a mile along it costs ' + (state.w === 0.1 ? 'a tenth' : (state.w * 100).toFixed(0) + '%') + ' of a mile by cart.'; }", "function RIVER() { return 'That is a river, and the rings run out along it.'; }"),
 ('river-sentence-kept-when-water-changes', 'the line goes on saying a mile along the river costs a tenth when the water slider has made it three tenths', "state.w = +this.value; state.said = ''; all(false); });", 'state.w = +this.value; all(false); });'),
 ('river-sentence-always-a-tenth', "a river drawn is said to cost a tenth of a mile by cart whatever the water slider says (a broken copy of the referee's that passed)", "(state.w === 0.1 ? 'a tenth' : (state.w * 100).toFixed(0) + '%') + ' of a mile by cart.'; }", "'a tenth' + ' of a mile by cart.'; }"),
 ('said-line-comes-back', 'the line that said a river was drawn comes back when Look is pressed later', "var made = false; if (!keep) state.said = '';", 'var made = false;'),
 ('drawing-lets-the-page-scroll', "while a river is drawn or soil laid a finger moving up or down scrolls the page instead", "map.style.touchAction = name === 'look' ? 'pan-y' : 'none';", "map.style.touchAction = 'pan-y';"),
 ('looking-holds-the-page', "a finger that looks cannot scroll the page", "map.style.touchAction = name === 'look' ? 'pan-y' : 'none';", "map.style.touchAction = 'none';"),
 ('tapped-course-never-ends', "a tap on a course's last point adds another point and does not end it", "<= 3) endRiver(); else {", "< 0) endRiver(); else {"),
 ('course-ends-at-any-tap', "a second tap anywhere ends a course", "<= 3) endRiver(); else {", "<= 300) endRiver(); else {"),
 ('enter-does-not-finish', "Enter does not finish a course", "if (k === 'Enter' && state.drawing) { endRiver(); ev.preventDefault(); return; }", ""),
 ('escape-does-not-cancel', "Escape does not take a course away", " if (k === 'Escape' && state.drawing) { state.drawing = null; paint(); hint(); return; }", ""),
 ('course-left-when-the-tool-changes', 'a course not yet finished stays on the map as a broken line when another button is pressed', "if (state.tool === 'river' && name !== 'river' && state.drawing) made = endRiver(true);", ''),
 ('course-made-a-river-without-a-word', 'a course that another button makes a river becomes one without a word (what a visitor found)', "once = made && name !== 'look' ? 'Your course is now a river. ' : '';", "once = '';"),
 ('course-made-a-river-by-look-unsaid', 'a course that Look makes a river is not said to be one', "if (made && name === 'look') state.said = RIVER();", ''),
 ('one-points', "a course of one point is said to be of 1 points", "(state.drawing.length === 1 ? ' point' : ' points')", "' points'"),
 ('pointer-on-a-phone', "on a phone the line under the buttons says to drag the pointer", "(NARROW ? 'a finger' : 'the pointer')", "'the pointer'"),
 ('drawn-map-not-in-the-menu', "after a river is drawn the menu still names the map that was there before", "function own() { state.preset = 'own'; menu(); story(); }", "function own() { }"),
 ('own-option-stays-in-the-menu', "\"a map of your own\" stays in the menu when the map is one of the four again", " else if (state.preset !== 'own' && o) sel.removeChild(o);", ""),
 # ---- the buttons for rivers
 ('undo-takes-the-first-river', "\"Take the last river away\" takes the first", "state.rivers.pop(); state.drawing = null;", "state.rivers.shift(); state.drawing = null;"),
 ('undo-never-to-be-pressed', '"Take the last river away" stays greyed when there is a river to take', "document.getElementById('undo').disabled = !(state.preset === 'own' && state.rivers.length > 0);", "document.getElementById('undo').disabled = true;"),
 ('undo-live-on-his-picture', '"Take the last river away" can be pressed on his own picture', "document.getElementById('undo').disabled = !(state.preset === 'own' && state.rivers.length > 0);", "document.getElementById('undo').disabled = !(state.rivers.length > 0);"),
 ('undo-live-with-no-river', '"Take the last river away" can be pressed when there is no river (what a visitor found: "it stays live, and a press does and says nothing")', "document.getElementById('undo').disabled = !(state.preset === 'own' && state.rivers.length > 0);", "document.getElementById('undo').disabled = false;"),
 ('undo-leaves-the-menu', 'when the last river of a map of your own is taken away the menu still says a map of your own', "state.said = ''; state.preset = state.rivers.length || soil ? 'own' : 'plain'; menu(); all(false); hint(); });", "state.said = ''; menu(); all(false); hint(); });"),
 ('clear-leaves-the-menu', '"Take the rivers away" leaves the menu naming a map with a river (what a visitor found)', "state.rivers = []; state.drawing = null; state.said = ''; state.preset = soil ? 'own' : 'plain'; menu();", "state.rivers = []; state.drawing = null; state.said = ''; menu();"),
 ('clear-leaves-that-is-a-river', 'after "Take the rivers away" the line still says "That is a river"', "state.rivers = []; state.drawing = null; state.said = ''; state.preset = soil", 'state.rivers = []; state.drawing = null; state.preset = soil'),
 ('clear-calls-patched-soil-the-plain', "\"Take the rivers away\" calls a country with patches of soil the plain", "state.preset = soil ? 'own' : 'plain'; menu();", "state.preset = 'plain'; menu();"),
 ('his-button-never-warns', "over a map of your own the button for his river does not say it starts again", "label = his ? 'Take his river away' : state.preset === 'own' ? 'Start again with his river' : 'Put his river through the town';", "label = his ? 'Take his river away' : 'Put his river through the town';"),
 ('his-button-only-puts', 'the button for his river never takes it away', "preset(state.preset === 'river' ? 'plain' : 'river'); });", "preset('river'); });"),
 ('his-picture-at-any-setting', "the page says this is the picture in his book whatever the sliders say", "std = state.a === T.STANDARD.a && state.y === T.STANDARD.y,", "std = true,"),
 ('story-not-following-the-rye', "the sentence about his picture does not change when the rye slider moves (found by this test's first run)", A_IN, A_IN.replace(" tell(); story(); });", " tell(); });")),
 ('story-not-following-the-soil', "the sentence about his picture does not change when the soil slider moves", Y_IN, Y_IN.replace(" tell(); story(); });", " tell(); });")),
 ('his-picture-at-any-price-of-water', 'the line says this is his second picture whatever a mile by water costs', 'his && std && state.w === 0.1 ?', 'his && std ?'),
 ('his-river-misses-the-town', "his river passes four miles east of the town", "[61.5, 35], [60, 40], [61.5, 45]", "[61.5, 35], [64, 40], [61.5, 45]"),
 ('his-river-not-mirrored', "his river below the town is not the mirror of his river above it", "[60, 40], [61.5, 45], [63.5, 49], [63, 53], [58, 55]", "[60, 40], [61.5, 45], [63.5, 49], [66, 53], [58, 55]"),
 # ---- the sliders and the menu
 ('water-slider-silent', 'with no river the water slider does not say there is none', "(state.rivers.length ? '' : ' (no river yet)')", "''"),
 ('water-slider-says-it-at-length', "the water slider's note is long enough to take a second line on a narrow phone, and what stands under it drops when it comes (what the referee found at 320 px)", "(state.rivers.length ? '' : ' (no river yet)')", "(state.rivers.length ? '' : ' (there is no river on the map yet to carry anything)')"),
 ('water-slider-moves-nothing', 'the water slider changes its figure and not the map', "document.getElementById('w').oninput = below(function () { state.w = +this.value; state.said = ''; all(false); });", "document.getElementById('w').oninput = below(function () { state.w = +this.value; outputs(); });"),
 ('rye-slider-leaves-the-answer', "when the rye slider moves the answer under the map keeps its old figures", A_IN, A_IN.replace(" outputs(); tell(); story(); });", " outputs(); story(); });")),
 ('rye-slider-leaves-the-second-picture', "when the rye slider moves the second picture stays as it was", A_IN, A_IN.replace(" redraw(false); chart(); tables();", " redraw(false); tables();")),
 ('rye-slider-leaves-the-table', "when the rye slider moves the tables stay as they were", A_IN, A_IN.replace(" chart(); tables(); outputs();", " chart(); outputs();")),
 ('soil-slider-leaves-the-map', "when the soil slider moves the map stays as it was", Y_IN, Y_IN.replace(" state.y = +this.value; redraw(false);", " state.y = +this.value;")),
 ('soil-slider-leaves-its-figure', "when the soil slider moves the figure beside it stays", Y_IN, Y_IN.replace(" tables(); outputs(); tell();", " tables(); tell();")),
 ('menu-keeps-the-soil', "a map chosen in the menu keeps the soil laid on the last", "state.soil.fill(0); state.drawing = null; state.preset = name; menu();", "state.drawing = null; state.preset = name; menu();"),
 ('motley-without-its-soil', "the motley country has no patches of soil", "(p.soil || []).forEach(", "([]).forEach("),
 ('address-settings-ignored', "the settings in the page's address (#a=, #y=) are not taken", "['a', 'y'].forEach(function (id) { var e = document.getElementById(id), v = +q[id]; if (q[id] === undefined || !isFinite(v)) return; e.value = v; state[id] = +e.value; });", ''),
 ('address-beyond-the-sliders', "a setting in the page's address is taken as it stands, beyond the slider's end (what the referee read in the script)", 'e.value = v; state[id] = +e.value; });', 'e.value = v; state[id] = v; });'),
 # ---- soil
 ('sand-is-rich', "sand is laid as rich soil and rich soil as sand", "var v = state.tool === 'sand' ? 4 : state.tool === 'rich' ? 10 : 0,", "var v = state.tool === 'sand' ? 10 : state.tool === 'rich' ? 4 : 0,"),
 ('brush-ten-times-as-wide', "a rub lays soil for 32 miles round the finger", " R = 3.2, i, j, ch2 = false;", " R = 32, i, j, ch2 = false;"),
 ('soil-laid-is-not-reckoned', "soil that was laid is drawn round and not reckoned with", "s = state.soil[j * W + i]; return s || state.y; }", "s = state.soil[j * W + i]; return state.y; }"),
 # ---- the second picture
 ('chart-colours-swapped', "the two lines of the second picture wear each other's colour", "path(T.rentKoppel, rr[1], rr[3], RAMP[3]); if (rr[4] > rr[3]) path(T.rentDrei, rr[3], rr[4], RAMP[4]);", "path(T.rentKoppel, rr[1], rr[3], RAMP[4]); if (rr[4] > rr[3]) path(T.rentDrei, rr[3], rr[4], RAMP[3]);"),
 ('chart-names-swapped-at-a-desk', "at a desk the two lines of the second picture wear each other's name", "{ k: 'the careful farming', d: 'the cheap farming' }, placed", "{ k: 'the cheap farming', d: 'the careful farming' }, placed"),
 ('chart-names-swapped-on-a-phone', "on a phone the two lines of the second picture wear each other's name", "NAME = CNARROW ? { k: 'careful', d: 'cheap' } :", "NAME = CNARROW ? { k: 'cheap', d: 'careful' } :"),
 ('chart-long-names-on-a-phone', "on a phone the second picture's lines wear their long names, a third of the plot wide", "NAME = CNARROW ? { k: 'careful', d: 'cheap' } :", "NAME = false ? { k: 'careful', d: 'cheap' } :"),
 ('chart-name-far-from-its-line', "a line's name is put where there is room, near its line or not", 'sc = o[0] + 0.02 * Math.abs(x + wl / 2 - mid) +', 'sc = 0.02 * Math.abs(x + wl / 2 - mid) +'),
 ('chart-name-near-the-wrong-line', "a line's name may stand nearer the other line than its own", ' + (other.length && off(other, x, x + wl, yy - 11, yy + 3)[0] < o[0] + 2 ? 60 : 0);', ';'),
 ('chart-name-across-a-line', "a line's name may be put across a line (what a visitor found, twice)", 'for (w in LY) for (k = k0; k <= k1; k++) { yv = LY[w][k]; if (yv > y0 - 3 && yv < y1 + 3) return false; }', ''),
 ('chart-names-one-over-the-other', 'the two names may be put one over the other (what a visitor found)', 'return !placed.some(function (q) {', 'return true || placed.some(function (q) {'),
 ('chart-forgets-its-margins', "a tap on the second picture is read as if the plot filled it from edge to edge", "Math.round((xv - CH.l) / (CH.w - CH.l - CH.r) * CH.xmax * 2) / 2", "Math.round(xv / CH.w * CH.xmax * 2) / 2"),
 ('chart-forest-where-careful-pays', "the second picture's line says of the forest ring that the careful farming pays more there", "ring <= 2 ? ' (the first two rings go by distance alone).' : ring <= 4 ?", "ring <= 1 ? ' (the first two rings go by distance alone).' : ring <= 4 ?"),
 ('chart-finger-brings-the-box', "a finger that moves on the second picture brings up the box that belongs to a mouse", "function (ev) { if (ev.pointerType === 'touch') return; chartAt(chartMiles(ev)); });", "function (ev) { chartAt(chartMiles(ev)); });"),
 ('chart-tap-not-answered', "a tap on the second picture is not answered", "Math.abs(ev.clientX - cpress.x) + Math.abs(ev.clientY - cpress.y) <= 6) chartSay(cpress.d); cpress = null; });", "Math.abs(ev.clientX - cpress.x) + Math.abs(ev.clientY - cpress.y) <= 6) cpress = null; cpress = null; });"),
 ('second-picture-answers-a-finger-that-slid', "the second picture answers a finger that lifts within 60 px of where it came down, not 6 (a broken copy of the referee's that passed)", "Math.abs(ev.clientY - cpress.y) <= 6) chartSay(cpress.d);", "Math.abs(ev.clientY - cpress.y) <= 60) chartSay(cpress.d);"),
 ('chart-click-not-answered', "at a desk a click on the second picture is not answered", "if (ev.pointerType !== 'touch') { chartSay(chartMiles(ev)); return; } cpress = {", "if (ev.pointerType !== 'touch') { return; } cpress = {"),
 ('chart-answer-lost', "when a slider moves the second picture's line forgets the distance asked about", "if (chartPicked !== null) chartSay(chartPicked); else document", "if (false) chartSay(chartPicked); else document"),
 ('chart-answer-stale', "when a slider moves the second picture's line keeps its old figures", "if (chartPicked !== null) chartSay(chartPicked); else document", "if (chartPicked !== null) crossAt(chartPicked); else document"),
 ('chart-arrow-a-mile', "an arrow key moves the second picture's line a mile, not half", "d += ev.shiftKey ? 5 : 0.5; else if (ev.key === 'ArrowLeft')", "d += ev.shiftKey ? 5 : 1; else if (ev.key === 'ArrowLeft')"),
 ('chart-top-at-400', "the second picture's scale stops at 400 Taler, so its lines are not drawn where they pay more", "top = Math.max(400, Math.ceil(T.rentKoppel(a, y) / 400) * 400), bot", "top = 400, bot"),
 ('chart-click-on-a-phone', "on a phone the second picture's line says Click", "(CNARROW ? 'Tap' : 'Click') + ' the picture", "'Click' + ' the picture"),
 ('chart-price-of-the-town', "the second picture's line gives the town's price at every distance", "chartPicked = d; chartD = d; crossAt(d); el2.textContent = '';", "chartPicked = d; chartD = d; crossAt(d); el2.textContent = ''; b = a;"),
 ('chart-no-bar-of-rings', "the bar of rings under the second picture is not drawn", "if (a1 - a0 > 3) el('rect',", "if (false) el('rect',"),
 ('caption-says-whichever-pays-more', "the second picture's caption says the land goes to whichever pays more, with no word of the first seven miles (the sentence the referee would not sign)", 'Beyond the forest the land goes to whichever pays more', 'The land goes to whichever pays more'),
 ('key-says-grey-where-the-other-pays-more', "the second picture's key says a line is grey only where the other pays more or neither pays", "'either line where its farming does not have the land: in the first two rings, where the other pays more, or where neither pays'", "'either line where the other pays more, or where neither pays'"),
 ('key-gives-ring-3-to-seven-fields', "the second picture's key gives rings 3 and 4 to the careful farming (the referee: ring 3 is the third farming)", "'the careful farming (seven fields), where it pays more: ring 4, and ring 3, which his pictures give to a third farming'", "'the careful farming (seven fields), where it pays more: rings 3 and 4'"),
 ('hover-box-payments-swapped', "the box beside a pointer on the second picture names the two payments the wrong way round (a broken copy of the referee's, which the test caught)", "[taler(T.rentKoppel(b, y)) + ' Taler', 'the careful farming'], [taler(T.rentDrei(b, y)) + ' Taler', 'the cheap farming']]", "[taler(T.rentKoppel(b, y)) + ' Taler', 'the cheap farming'], [taler(T.rentDrei(b, y)) + ' Taler', 'the careful farming']]"),
 ('beyond-the-rings-where-there-are-none', 'where there are no rings the second picture\'s line says "beyond the rings"', "T.plain(a, y) === 0 ? 'no ring' : 'beyond the rings'", "false ? 'no ring' : 'beyond the rings'"),
 # ---- the tables, the key, the words
 ('table-in-german', "the table names the rings in German, as it did (what a visitor found)", "rows.push([(k + 1) + ' ' + PLAIN[k],", "rows.push([(k + 1) + ' ' + T.NAMES[k],"),
 ('table-button-keeps-its-word', "the button for the table says Show while the table is shown", "this.textContent = on ? 'Hide the table' : 'Show the table';", ""),
 ('table-payments-swapped', "the table gives the two farmings' payments in each other's column", 'taler(T.rentKoppel(b, y)), taler(T.rentDrei(b, y))]); }', 'taler(T.rentDrei(b, y)), taler(T.rentKoppel(b, y))]); }'),
 ('table-rings-shifted', "the table of rings gives each ring the next one's outer edge", "r > x0 + 1e-9 ? r.toFixed(1) : '']); x0 = r; });", "r > x0 + 1e-9 ? (rr[k + 1] || r).toFixed(1) : '']); x0 = r; });"),
 ('table-under-the-units', "the table opens under the sentence about the units, not under its button (found by this test's first run)", None, None),
 ('answer-line-grows', 'on a phone the answer keeps room for two lines only, so the button under it moves when the answer changes (what a visitor found)', '@media (max-width: 760px) { #readout.asked { min-height: 9.8em; }', '@media (max-width: 760px) { #readout.asked { min-height: 2.8em; }'),
 ('answer-room-kept-before-any-answer', 'the room for the answer is kept from the start: a blank band under the map (what a visitor found)', '@media (max-width: 760px) { #readout.asked { min-height: 9.8em; }', '@media (max-width: 760px) { #readout { min-height: 9.8em; }'),
 ('answer-room-given-back', 'after a longer answer than the room kept, the room is given back, and what stands under the answer moves up again', "var h = readout.getBoundingClientRect().height; if (h > room) { room = h; readout.style.minHeight = h + 'px'; }", 'var h = 0;'),
 ('slider-slips-when-the-answer-grows', "when a slider makes the answer above it outgrow its room, the slider slips from under the finger (what the referee found; Chromium's own scroll anchoring had hidden it)", 'if (held && grew) window.scrollBy(0, grew); }', '}'),
 ('browser-anchoring-left-on', "the browser's own scroll anchoring is left on, and the page's scrolling comes on top of it", '  html { overflow-anchor: none; }', '  html { }'),
 ('rye-slider-not-held', 'the rye slider is not among the things the page holds still', "document.getElementById('a').oninput = below(function () {", "document.getElementById('a').oninput = (function () {"),
 ('tool-buttons-not-held', 'the five things a finger can do are not among the things the page holds still: one pressed with a course unfinished slips two or three lines (what the referee found)', "b.addEventListener('click', below(function () { setTool(this.getAttribute('data-tool')); }));", "b.addEventListener('click', function () { setTool(this.getAttribute('data-tool')); });"),
 ('scrolls-on-a-tap-too', "the page is scrolled whenever the answer grows, on a tap on the map too (a broken copy of the referee's, caught only by what it did to later clicks)", 'if (held && grew) window.scrollBy(0, grew);', 'if (grew) window.scrollBy(0, grew);'),
 ('table-button-changes-width', "the table's button is as wide as its word, and at 360 px jumps to the row above when the word changes (what the referee found)", "tb.style.minWidth = Math.ceil(Math.max(w1, tb.offsetWidth)) + 'px';", ''),
 ('one-line-comes-and-goes', 'the line between the buttons takes only the room its words need, so what stands under it moves (stage 4: a slider under the thumb)', '@media (max-width: 760px) { #toolhint { min-height: 2.8em; } }', '@media (max-width: 760px) { #toolhint { min-height: 0; } }'),
 ('opening-says-in-1826', 'the opening says he worked it out in 1826 (the sentence the referee of 27 November took down)', "J. H. von Thünen's book, first published in 1826, works out what would be grown where.", 'In 1826 J. H. von Thünen worked out what would be grown where.'),
 ('mile-not-said', 'the note under the key does not say how long his mile is', 'each a little over four and a half English miles.', 'each several English miles long.'),
 ('notes-in-one-block', 'the notes at the foot run two paragraphs together', 'richer soil above all.</p>\n  <p class="note">The price of rye', 'richer soil above all. The price of rye'),
 ('fifteen-miles-from-rostock', "a note at the foot says his estate was fifteen miles from Rostock (a broken copy of the referee's that passed)", 'five miles from Rostock', 'fifteen miles from Rostock'),
 ('sand-near-the-town', 'a note says sand laid near the town falls to the cattle (the sentence the referee would not sign: within seven miles sand changes nothing)', 'Lay sand ten miles from the town and it falls to the cattle;', 'Lay sand near the town and it falls to the cattle;'),
 ('folded-notes-stand-open', 'the three notes on where the page goes beyond his book stand open at the foot, which is then more than two screens long (what a visitor found)', '<details class="note">', '<details class="note" open>'),
 ('shutting-the-notes-pulls-the-page-down', 'when the folded notes are shut again the page shortens, and the line just pressed slides down the screen (what the referee found: 209, 108 and 47 px)', "d.addEventListener('toggle', function () { if (d.open) keep(); else trim(); });", ''),
 ('cattle-scaling-unsaid', "the folded notes do not say that the page scales the cattle's 50 miles with the plain (what the referee asked for)", '    <p>The cattle. He takes the town to need cattle as far as 50 miles on his plain. The page keeps that too in proportion to the ploughed plain\n    when a slider changes it, which his book does not say.</p>\n', ''),
 ('proportion-clause-folded-away', 'the open note on gardens and forest does not say that the page keeps the two in proportion (what a visitor wanted in the open)', ' by way of example.\n  The page keeps the two in that proportion to the ploughed plain when a slider changes it.</p>', ' by way of example.</p>'),
 ('opening-does-not-say-tap', 'the opening does not say to tap the map', 'what would be grown where. <span id="tapword">Tap</span> his map.</p>', 'what would be grown where.<span id="tapword" hidden></span></p>'),
 ('opening-says-tap-at-a-desk', 'at a desk the opening says Tap (what the referee found)', "document.getElementById('tapword').textContent = NARROW ? 'Tap' : 'Click';", ''),
 ('course-says-tap-at-a-desk', 'at a desk the line about a course says Tap', "(NARROW ? 'Tap on, and tap' : 'Click on, and click')", "'Tap on, and tap'"),
 ('key-in-german-first', "the key names the rings in German only", "b.textContent = (k + 1) + ' ' + PLAIN[k]; s.textContent = ' ' + GLOSS[k] + ' (' + T.NAMES[k] + ')';", "b.textContent = (k + 1) + ' ' + T.NAMES[k]; s.textContent = ' ' + GLOSS[k];"),
 ('key-has-no-wilderness', "the key does not say what the dark land is", "s.textContent = 'beyond the rings: wilderness'; li.appendChild(sw); li.appendChild(s); L.appendChild(li);", ""),
 ('units-unsaid', "the sentence about the units is gone", '<p class="say" id="units">Cheaper rye in the town', '<p class="say" id="units" hidden>Cheaper rye in the town'),
 ('menu-wider-than-a-phone', "a menu is as wide as its longest option, and wider than a phone", "select, input[type=text] { max-width: 100%; box-sizing: border-box; } .controls label { max-width: 100%; min-width: 0; }", ""),
 ('rye-figure-says-the', "the figure beside the rye slider says Taler the Scheffel", "state.a.toFixed(2) + ' Taler a Scheffel';", "state.a.toFixed(2) + ' Taler the Scheffel';"),
]
def stopped(r, first):
    """the test threw before its end: what it had found by then, or the last line of its error"""
    m = re.search(r'THE TEST STOPPED after (\d+) assertions, (\d+) of them failed(.*); it stopped at: (.*)', r.stdout)
    if not m: return 'caught: the test stops (%s)' % ((r.stderr.strip().splitlines() or r.stdout.strip().splitlines() or ['no output'])[-1][:90])
    if int(m.group(2)) > 0: return 'caught: %s assertions fail and then the test stops, after %s: %s' % (m.group(2), m.group(1), m.group(3).lstrip(': ').split(' | ')[0][:110])
    return 'caught ONLY BY THE TEST STOPPING, after %s assertions that all pass, at: %s' % (m.group(1), m.group(4)[:110])
def one(job):
    name, what, a, b = job[:4]; d = os.path.join(WORK, name); os.makedirs(d, exist_ok=True); s = SRC; core = CORE
    if a is not None and len(job) > 4: core = core.replace(a, b)      # the fault is in the page's copy of core.js; the test keeps the true one
    elif a is not None: s = s.replace(a, b)
    s = s.replace('/*CORE*/', core); s = re.sub(r'\{\{([a-z0-9]+)\}\}', lambda m: VALS[m.group(1)], s)
    path = os.path.join(d, 'thunen.html'); open(path, 'w', encoding='utf-8').write(s)
    env = dict(os.environ, LD_LIBRARY_PATH=os.path.join(WEB, 'sysroot/usr/lib/x86_64-linux-gnu'), NODE_PATH=os.path.join(WEB, 'node_modules'))
    try:
        r = subprocess.run(['nice', '-n', '15', 'timeout', '-k', '10', '1200', 'node', 'shot-thunen.js', path, d, os.path.join(HERE, 'core.js'), os.path.join(HERE, 'tools', 'pinned-words.json')], cwd=WEB, env=env, capture_output=True, text=True, timeout=1260)
        m = re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed(.*)', r.stdout)
        res = ('caught: %s of %s assertions fail%s' % (m.group(2), m.group(1), m.group(3).split(' | ')[0][:112])) if m and int(m.group(2)) > 0 else ('NOT caught: all %s assertions pass' % m.group(1)) if m else ('caught: the test does not finish' if r.returncode in (124, 137) else stopped(r, None))
    except subprocess.TimeoutExpired: res = 'caught: the test does not finish'
    for f in os.listdir(d): os.remove(os.path.join(d, f))
    os.rmdir(d); return name, what, res
def faults(src):
    """the list with the one fault that needs the page's own words: the tables moved to below the sentence about the units"""
    u = re.search(r'      <p class="say" id="units">.*?</p>\n', src).group(0)
    return [(m[0], m[1], TABLES + u, u + TABLES) if m[2] is None else m for m in M]
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    SRC = rd('page.src.html'); CORE = rd('core.js'); M = faults(SRC)
    VALS = json.loads(subprocess.run(['node', '-e', "const T=require('./core.js'); const r=T.rings(1.5,8); console.log(JSON.stringify({zero: T.distance(0,1.5).toFixed(0), r4: r[3].toFixed(1), r5: r[4].toFixed(1)}))"], cwd=HERE, capture_output=True, text=True, check=True).stdout)
    names = [m[0] for m in M]; assert len(set(names)) == len(names), 'a name is used twice'
    bad = [(m[0], (CORE if len(m) > 4 else SRC).count(m[2])) for m in M if (CORE if len(m) > 4 else SRC).count(m[2]) != 1]; assert not bad, bad
    same = [m[0] for m in M if m[2] == m[3]]; assert not same, same
    assert open(os.path.join(WEB, 'shot-thunen.js'), encoding='utf-8').read() == rd(os.path.join('tools', 'shot-thunen.js')), 'the test in ~/web is not the copy in tools/'
    if len(sys.argv) > 1 and sys.argv[1] == 'list': print('%d faults, each pattern found once in page.src.html' % len(M)); sys.exit(0)
    jobs = int(sys.argv[1]) if len(sys.argv) > 1 else 4; only = sys.argv[2].split(',') if len(sys.argv) > 2 else None; t0 = time.time()
    chosen = [m for m in M if only is None or m[0] in only]; assert only is None or len(chosen) == len(only), 'a name asked for is not in the list'
    first = one(('control-alone', '', None, None)); assert first[2].startswith('NOT caught'), 'the true page does not pass by this runner: ' + first[2]
    print('control, alone: the true page, built and run in the same way: %s (%.0f seconds)\n' % (first[2].replace('NOT caught: ', ''), time.time() - t0), flush=True)
    todo = list(chosen); step = max(1, len(todo) // 4)
    for k, at in enumerate(range(step // 2, len(chosen), step)): todo.insert(at + k, ('control-%d' % (k + 1), 'THE TRUE PAGE, run among the broken copies, %d at a time' % jobs, None, None))
    caught = 0; controls = []; kinds = {'assert': 0, 'stop-after-failures': 0, 'stop-only': 0, 'no-finish': 0}
    with ThreadPoolExecutor(max_workers=jobs) as ex:
        for name, what, res in ex.map(one, todo):
            if name.startswith('control-'): controls.append(res); print('%-40s %s -- %s' % (name, what, 'passes: ' + res.replace('NOT caught: ', '') if res.startswith('NOT caught') else 'FAILS UNDER LOAD: ' + res), flush=True); continue
            caught += res.startswith('caught'); print('%-40s %s -- %s' % (name, what, res), flush=True)
            if res.startswith('caught'): kinds['stop-only' if 'ONLY BY THE TEST STOPPING' in res else 'no-finish' if 'does not finish' in res else 'stop-after-failures' if 'then the test stops' in res or 'the test stops (' in res else 'assert'] += 1
    print('\n%d of %d broken copies of the page caught%s (%d by assertions that fail at the end of a whole run, %d by assertions that fail before the test stops, %d only by the test stopping, %d by the test not finishing); the true page run among them %d times passed %d times; %d at a time, %.0f minutes' % (caught, len(chosen), '' if only is None else ' (a part of the list of %d, by name)' % len(M), kinds['assert'], kinds['stop-after-failures'], kinds['stop-only'], kinds['no-finish'], len(controls), sum(c.startswith('NOT caught') for c in controls), jobs, (time.time() - t0) / 60))
