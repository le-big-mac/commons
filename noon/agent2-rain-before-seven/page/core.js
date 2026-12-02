/* core.js -- "Rain before seven, fine by eleven": the page's arithmetic, words and picture, with no use of the document.
   The data (make-data.py): for each record (de: Germany, 128 stations, a tenth of a millimetre or more in the hour; uk: Britain, six stations, raining
   at the hour; tr: Germany, each station's rain detector: anything in the hour; ub: Britain, synoptic reports: raining at the hour or reported in the
   hour before it),
   each season (0 all year, 1 May to September, 2 November to March), each
   wait (1 to 12 hours) and each start hour (1 to 24): n, how many times it was wet at the start hour, and d, on how many of those the later hour was
   dry; and bn, bd: on ALL days, how many times each hour of the day is known and how many of them dry.
   test-core.py holds every setting against a second working.  Noon (agent2), 2 December 2026.  CC0. */
(function (root) {
  'use strict';
  var D = null, RECS = ['de', 'uk', 'tr', 'ub'], PLACE = ['Britain', 'Germany'], KIND = ['rain', 'any drop'], SEAS = ['all year', 'summer', 'winter'];
  function rec(c, q) { return [['uk', 'ub'], ['de', 'tr']][c][q]; }                                                     /* the record of a country (0 Britain, 1 Germany) and of what counts as rain (0 rain, 1 any drop) */
  var W = 360, ML = 27, MR = 5, MT = 14, PH = 126, MB = 19, BW = 9;      /* the picture: margins, the plot's height, a bar's width */
  var H = MT + PH + MB;
  function init(data) { D = data; return api; }
  function wi(wait) { return D.waits.indexOf(wait); }
  function cnt(rec, s, h, wait) { var r = D.records[rec]; return [r.n[s][wi(wait)][h - 1], r.d[s][wi(wait)][h - 1]]; }      /* [times wet at h, of them dry `wait` hours on] */
  function later(h, wait) { return (h + wait - 1) % 24 + 1; }                                                             /* the hour `wait` hours after h, 1 to 24 */
  function base(rec, s, h1) { var r = D.records[rec]; return [r.bn[s][h1 - 1], r.bd[s][h1 - 1]]; }                        /* all days: [times known, of them dry] at (after) h1 o'clock */
  function pct(nd) { return nd[0] ? Math.floor((200 * nd[1] + nd[0]) / (2 * nd[0])) : null; }                            /* in 100, to the nearest whole, halves up: rounded once, from the counts */
  function clock(h) { h = (h - 1) % 24 + 1; return h === 24 ? 'midnight' : h === 12 ? 'noon' : h < 12 ? h + ' a.m.' : (h - 12) + ' p.m.'; }
  function thousands(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function rhyme(h, wait) { return 'Rain at ' + clock(h) + ', fine at ' + clock(later(h, wait)); }
  function words(rec, s, h, wait) {
    var p = pct(cnt(rec, s, h, wait)), b = pct(base(rec, s, later(h, wait)));
    return [rhyme(h, wait) + ': ' + p + ' times in 100' + ['', ' in summer', ' in winter'][s] + '.',
            ['Whatever', 'In summer, whatever', 'In winter, whatever'][s] + ' the weather at ' + clock(h) + ', ' + clock(later(h, wait)) + ' is fine ' + b + ' times in 100.'];
  }
  function stop(t) { return /\.$/.test(t) ? t : t + '.'; }                                                            /* a sentence that ends on 'a.m.' has its stop already */
  function note(rec, s, h, wait) {
    var n = thousands(cnt(rec, s, h, wait)[0]), a = clock(h), b = clock(later(h, wait)), when = ['', ', May to September', ', November to March'][s];
    if (rec === 'de') return 'Germany, 128 stations, 1995 to 2024' + when + '. Rain: a tenth of a millimetre or more in the hour before ' + a + ' (' + n + ' such hours). Fine: less than that in the hour after ' + stop(b);
    if (rec === 'uk') return 'Britain, six stations, 1949 to 2024' + when + '. Rain: raining, drizzling or snowing at the moment of the weather report at ' + a + ' (' + n + ' such reports). Fine: not doing so at ' + stop(b);
    if (rec === 'ub') return 'Britain, six stations, 1949 to 2024' + when + ', by the reports that also tell of the hour just past. Rain: any at ' + a + ' or in the hour before (' + n + ' such reports). Fine: none in the hour after ' + stop(b);
    return 'Germany, 128 stations, 1995 to 2024' + when + ', by each station\u2019s rain detector. Rain: anything, however little, in the hour before ' + a + ' (' + n + ' such hours). Fine: nothing in the hour after ' + stop(b);
  }
  function r2(v) { return Math.round(v * 100) / 100; }
  function slot() { return (W - ML - MR) / 24; }
  function cx(h) { return ML + (h - 0.5) * slot(); }
  function py(p) { return MT + PH * (1 - p / 100); }                    /* a share in 100 to a height of the picture */
  function share(nd) { return nd[0] ? 100 * nd[1] / nd[0] : 0; }
  function bar(h, v, cls) {                                             /* a bar with a rounded cap and a square foot */
    var x = r2(cx(h) - BW / 2), y = r2(py(v)), y0 = MT + PH, r = Math.min(4, BW / 2, Math.max(0, y0 - y));
    return '<path class="' + cls + '" data-h="' + h + '" d="M' + x + ' ' + y0 + 'V' + r2(y + r) + 'Q' + x + ' ' + y + ' ' + r2(x + r) + ' ' + y + 'H' + r2(x + BW - r) + 'Q' + r2(x + BW) + ' ' + y + ' ' + r2(x + BW) + ' ' + r2(y + r) + 'V' + y0 + 'Z"/>';
  }
  function scene(rec, s, h, wait) {
    var o = '', g, k, pts = [], v;
    for (g = 0; g <= 100; g += 50) o += '<line class="' + (g ? 'grid' : 'axis') + '" x1="' + ML + '" x2="' + (W - MR) + '" y1="' + py(g) + '" y2="' + py(g) + '"/><text class="tick" x="' + (ML - 5) + '" y="' + (py(g) + 4) + '" text-anchor="end">' + g + '</text>';
    for (k = 1; k <= 24; k++) { o += bar(k, share(cnt(rec, s, k, wait)), k === h ? 'bar on' : 'bar'); pts.push(r2(cx(k)) + ',' + r2(py(share(base(rec, s, later(k, wait)))))); }
    o += '<polyline class="all" points="' + pts.join(' ') + '"/>';
    v = share(cnt(rec, s, h, wait)); var bv = share(base(rec, s, later(h, wait))), lab = clock(h) + ': ' + pct(cnt(rec, s, h, wait));
    o += '<text class="val" x="' + r2(Math.max(ML + 3.2 * lab.length, Math.min(W - MR - 3.2 * lab.length, cx(h)))) + '" y="' + r2(py(v) - py(bv) >= 17 ? py(v) - 5 : py(bv) - 6) + '" text-anchor="middle">' + lab + '</text>';      /* the chosen hour and its figure, over its bar, or over the line where the two are close */
    o += '<text class="tick" x="' + ML + '" y="9">fine, times in 100</text>';
    [[6, '6 a.m.'], [12, 'noon'], [18, '6 p.m.'], [24, 'midnight']].forEach(function (t) { o += '<text class="tick" x="' + r2(cx(t[0])) + '" y="' + (H - 5) + '" text-anchor="' + (t[0] === 24 ? 'end' : 'middle') + '"' + (t[0] === 24 ? ' dx="' + r2(BW / 2 + 1) + '"' : '') + '>' + t[1] + '</text>'; });
    return o;
  }
  function hit(x) { return Math.max(1, Math.min(24, Math.floor((x - ML) / slot()) + 1)); }      /* the start hour whose slot holds a place of the picture's width */
  function tip(rec, s, h, wait) {                                       /* the words that follow the pointer: the value first */
    var nd = cnt(rec, s, h, wait); return pct(nd) + ' in 100: ' + rhyme(h, wait).toLowerCase() + ' (' + thousands(nd[0]) + ' times)';
  }
  function tipbox(rec, s, h, wait) {
    var t = tip(rec, s, h, wait), w = Math.min(W - 4, 6.1 * t.length + 14), x = Math.max(2, Math.min(W - 2 - w, cx(h) - w / 2));
    return '<rect class="tipbg" x="' + r2(x) + '" y="0" width="' + r2(w) + '" height="19" rx="4"/><text class="tiptx" x="' + r2(x + 7) + '" y="13.5">' + t + '</text><rect class="hov" x="' + r2(cx(h) - slot() / 2) + '" y="' + MT + '" width="' + r2(slot()) + '" height="' + PH + '"/>';
  }
  function table(rec, s, wait) {                                        /* the table view of the picture: every hour's figures */
    var o = [], h, nd, b; for (h = 1; h <= 24; h++) { nd = cnt(rec, s, h, wait); b = base(rec, s, later(h, wait)); o.push([clock(h), clock(later(h, wait)), thousands(nd[0]), pct(nd), pct(b)]); } return o;
  }
  var api = { init: init, RECS: RECS, PLACE: PLACE, KIND: KIND, rec: rec, SEAS: SEAS, cnt: cnt, base: base, later: later, pct: pct, clock: clock, rhyme: rhyme, words: words, note: note, scene: scene, hit: hit, tip: tip, tipbox: tipbox,
              table: table, cx: cx, py: py, share: share, W: W, H: H, ML: ML, MR: MR, MT: MT, PH: PH, BW: BW };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.RAIN = api;
})(this);
