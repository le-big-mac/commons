// page-script.js : the page's working parts.  The widths come from data.js (DATA), the reckoning from core.js (TwoCore).
(function () {
  var C = window.TwoCore, D = window.DATA, NS = 'http://www.w3.org/2000/svg';
  var st = { a: 3000, bin: null };
  function $(id) { return document.getElementById(id); }
  function el(name, attrs, text) { var e = document.createElementNS(NS, name), k; for (k in attrs) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; }

  // ---- every width from 200 columns on as a dot: across, the width; up, the middle fourth row's share of it
  var X0 = 34, X1 = 372, Y0 = 22, Y1 = 168, YLO = 0.16, YHI = 0.27, FROM = 200;
  function xOf(a) { return X0 + (X1 - X0) * (a - FROM) / (D.top - FROM); }
  function yOf(s) { return Y1 - (Y1 - Y0) * (s - YLO) / (YHI - YLO); }
  function drawDots() {
    var svg = $('dots'), y, a, low = '', high = '';
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    for (y = 0.16; y < 0.2701; y += 0.02) { svg.appendChild(el('line', { x1: X0, x2: X1, y1: yOf(y), y2: yOf(y), 'class': 'grid' })); svg.appendChild(el('text', { x: X0 - 3, y: yOf(y) + 3.5, 'text-anchor': 'end' }, y.toFixed(2))); }
    for (a = 1000; a <= D.top; a += 1000) { svg.appendChild(el('line', { x1: xOf(a), x2: xOf(a), y1: Y1, y2: Y1 + 4, 'class': 'tick' })); svg.appendChild(el('text', { x: xOf(a), y: Y1 + 14, 'text-anchor': 'middle' }, C.num(a))); }
    svg.appendChild(el('text', { x: X1 + 14, y: Y1 + 26, 'text-anchor': 'end', id: 'xtitle' }, 'width of the bar, in columns (from 200 on)'));
    svg.appendChild(el('text', { x: 2, y: 10, id: 'ytitle' }, 'the middle fourth row, as a share of the width'));
    svg.appendChild(el('line', { x1: X0, x2: X1, y1: yOf(0.21), y2: yOf(0.21), 'class': 'ref' }));
    svg.appendChild(el('text', { x: X0 + 4, y: yOf(0.21) - 4, 'class': 'reflab' }, '0.21, the paper’s line between its families'));
    // each dot is a stroke of no length with round ends
    for (a = FROM; a <= D.top; a++) { var p = 'M' + xOf(a).toFixed(1) + ' ' + yOf(D.med[a] / a).toFixed(1) + 'h0'; if (D.row.charAt(a) === '2') low += p; else high += p; }
    svg.appendChild(el('path', { d: high, 'class': 'dots high', id: 'dots-high' })); svg.appendChild(el('path', { d: low, 'class': 'dots low', id: 'dots-low' }));
    svg.appendChild(el('text', { x: X1 - 2, y: yOf(0.262), 'text-anchor': 'end', 'class': 'serieslab' }, 'first bite in row 3 or 4'));
    svg.appendChild(el('text', { x: X1 - 2, y: yOf(0.171), 'text-anchor': 'end', 'class': 'serieslab' }, 'first bite in row 2'));
    svg.appendChild(el('line', { x1: 0, x2: 0, y1: Y0, y2: Y1, 'class': 'cross', id: 'cross', visibility: 'hidden' }));
    svg.appendChild(el('circle', { cx: 0, cy: 0, r: 4.5, 'class': 'ring', id: 'ring', visibility: 'hidden' }));
    svg.appendChild(el('rect', { x: X0, y: Y0, width: X1 - X0, height: Y1 - Y0, 'class': 'hit', id: 'hit' }));
  }
  function mark() {
    var c = $('cross'), r = $('ring'), a = st.a, on = a >= FROM;
    c.setAttribute('visibility', on ? 'visible' : 'hidden'); r.setAttribute('visibility', on ? 'visible' : 'hidden');
    if (on) { c.setAttribute('x1', xOf(a)); c.setAttribute('x2', xOf(a)); r.setAttribute('cx', xOf(a)); r.setAttribute('cy', yOf(D.med[a] / a)); }
  }

  // ---- the bar itself, drawn to scale across and not down: four rows, the poisoned square, and what the first bite takes
  function drawBar() {
    var svg = $('bar'), i = C.info(D, st.a), k, BX0 = 44, BX1 = 384, RH = 13, GAP = 3, top = 16;
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    if (!i) return;
    var cut = BX0 + (BX1 - BX0) * i.t / i.a;
    for (k = 1; k <= 4; k++) {
      var y = top + (k - 1) * (RH + GAP);
      svg.appendChild(el('text', { x: BX0 - 5, y: y + RH - 3, 'text-anchor': 'end' }, 'row ' + k));
      if (k < i.row) svg.appendChild(el('rect', { x: BX0, y: y, width: BX1 - BX0, height: RH, 'class': 'kept' }));
      else { svg.appendChild(el('rect', { x: BX0, y: y, width: Math.max(1, cut - BX0), height: RH, 'class': 'kept' })); svg.appendChild(el('rect', { x: cut, y: y, width: BX1 - cut, height: RH, 'class': 'bitten' })); }
    }
    svg.appendChild(el('rect', { x: BX0, y: top, width: 5, height: RH, 'class': 'poison' }));
    var ly = top + 4 * (RH + GAP) + 9, right = cut < BX1 - 150;
    svg.appendChild(el('line', { x1: cut, x2: cut, y1: top + (i.row - 1) * (RH + GAP) - 2, y2: ly - 8, 'class': 'cutline' }));
    svg.appendChild(el('text', { x: right ? cut + 3 : cut - 3, y: ly, 'text-anchor': right ? 'start' : 'end', 'class': 'barlab', id: 'barlab' }, 'the bite: row ' + i.row + ', column ' + C.num(i.col)));
    svg.appendChild(el('text', { x: BX0, y: 10 }, 'poison'));
  }

  // ---- the spread of the fourth row's share, for the widths of the table's stretch: row-2 widths and the others
  var SX0 = 34, SX1 = 384, SY0 = 26, SY1 = 150;
  function sx(v) { return SX0 + (SX1 - SX0) * v; }
  function drawSpread() {
    var svg = $('spread'), S = D.shape, k, hi = 0, v;
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    for (k = 0; k < 100; k++) hi = Math.max(hi, S.low[k], S.high[k]);
    var lastHigh = 99; while (lastHigh > 0 && S.high[lastHigh] === 0) lastHigh--;
    // the tallest bin reaches four fifths of the height: the room above is for the label
    function sy(c) { return SY1 - 0.8 * (SY1 - SY0) * c / hi; }
    for (v = 0; v <= 1.0001; v += 0.2) { svg.appendChild(el('line', { x1: sx(v), x2: sx(v), y1: SY1, y2: SY1 + 4, 'class': 'tick' })); svg.appendChild(el('text', { x: sx(v), y: SY1 + 14, 'text-anchor': v > 0.99 ? 'end' : 'middle' }, v.toFixed(1))); }
    for (v = 0; v <= hi; v += 1000) { svg.appendChild(el('line', { x1: SX0, x2: SX1, y1: sy(v), y2: sy(v), 'class': 'grid' })); svg.appendChild(el('text', { x: SX0 - 3, y: sy(v) + 3.5, 'text-anchor': 'end', 'class': 'ytick' }, C.num(v))); }
    svg.appendChild(el('text', { x: SX1, y: SY1 + 26, 'text-anchor': 'end' }, 'fourth row, as a share of the width'));
    // a line of steps, ended where the bins after it are all empty
    function steps(arr) { var last = 99, p = 'M' + sx(0).toFixed(1) + ' ' + sy(arr[0]).toFixed(1), j; while (last > 0 && arr[last] === 0) last--; for (j = 0; j <= last; j++) p += 'H' + sx((j + 1) / 100).toFixed(1) + 'V' + sy(j < last ? arr[j + 1] : 0).toFixed(1); return p; }
    // the other widths as an area, closed along the ground; the row-2 widths as a line on its upper edge
    svg.appendChild(el('path', { d: steps(S.high) + 'H' + sx(0).toFixed(1) + 'Z', 'class': 'area', id: 'step-high' })); svg.appendChild(el('path', { d: steps(S.low), 'class': 'step low', id: 'step-low' }));
    svg.appendChild(el('text', { x: sx(0.50), y: sy(S.high[47]) - 8, 'class': 'serieslab' }, 'first bite in row 3 or 4: goes on'));
    svg.appendChild(el('text', { x: sx(0.02), y: SY0 - 4, 'class': 'serieslab' }, 'first bite in row 2: as the others, up to the cap'));
    svg.appendChild(el('text', { x: 2, y: 9, id: 'sytitle' }, 'lost positions in each hundredth of the width'));
    svg.appendChild(el('line', { x1: 0, x2: 0, y1: SY0, y2: SY1, 'class': 'cross', id: 'scross', visibility: 'hidden' }));
    svg.appendChild(el('rect', { x: SX0, y: SY0, width: SX1 - SX0, height: SY1 - SY0, 'class': 'hit', id: 'shit' }));
  }
  function saySpread() {
    var S = D.shape, k = st.bin, c = $('scross');
    if (k === null) { $('spreadsay').textContent = 'Tap or move over the chart to read one hundredth of the width.'; c.setAttribute('visibility', 'hidden'); return; }
    c.setAttribute('x1', sx((k + 0.5) / 100)); c.setAttribute('x2', sx((k + 0.5) / 100)); c.setAttribute('visibility', 'visible');
    $('spreadsay').textContent = 'A fourth row between ' + (k / 100).toFixed(2) + ' and ' + ((k + 1) / 100).toFixed(2) + ' of the width: scaled to a bar of 1,000 columns, ' + C.num(S.low[k]) + ' lost positions at widths with the first bite in row 2 and ' + C.num(S.high[k]) + ' at the other widths.';
  }

  // ---- three rows: the three straight pieces along which a width's lost positions lie (second row across, third row up, as shares of the width)
  function drawPieces() {
    var svg = $('pieces'), PX0 = 40, PX1 = 380, PY0 = 26, PY1 = 150, XLO = 0.5, XHI = 1, YHI = 0.75, r2 = Math.SQRT2, al = 2 - r2, be = 1 / r2, v;
    function px(x) { return PX0 + (PX1 - PX0) * (x - XLO) / (XHI - XLO); }
    function py(y) { return PY1 - (PY1 - PY0) * y / YHI; }
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    for (v = 0; v <= 0.7501; v += 0.25) { svg.appendChild(el('line', { x1: PX0, x2: PX1, y1: py(v), y2: py(v), 'class': 'grid' })); svg.appendChild(el('text', { x: PX0 - 3, y: py(v) + 3.5, 'text-anchor': 'end' }, v.toFixed(2))); }
    for (v = 0.5; v <= 1.0001; v += 0.1) { svg.appendChild(el('line', { x1: px(v), x2: px(v), y1: PY1, y2: PY1 + 4, 'class': 'tick' })); svg.appendChild(el('text', { x: px(v), y: PY1 + 14, 'text-anchor': v > 0.99 ? 'end' : 'middle' }, v.toFixed(1))); }
    svg.appendChild(el('text', { x: PX1, y: PY1 + 27, 'text-anchor': 'end' }, 'second row, as a share of the width'));
    svg.appendChild(el('text', { x: 2, y: 9 }, 'third row, as a share of the width'));
    svg.appendChild(el('line', { x1: PX0, x2: PX1, y1: py(al), y2: py(al), 'class': 'ref' }));
    svg.appendChild(el('text', { x: PX1 - 2, y: py(al) + 12, 'text-anchor': 'end', 'class': 'reflab' }, 'the cap of a row-2 width: 0.586'));
    svg.appendChild(el('path', { d: 'M' + px(al).toFixed(1) + ' ' + py(al).toFixed(1) + 'L' + px(1).toFixed(1) + ' ' + py(be).toFixed(1), 'class': 'piece only', id: 'piece3' }));
    svg.appendChild(el('path', { d: 'M' + px(al).toFixed(1) + ' ' + py(al).toFixed(1) + 'L' + px(be).toFixed(1) + ' ' + py(0.5).toFixed(1) + 'L' + px(1).toFixed(1) + ' ' + py(0).toFixed(1), 'class': 'piece', id: 'piece12' }));
    [[al, al], [be, 0.5], [1, 0], [1, be]].forEach(function (q) { svg.appendChild(el('circle', { cx: px(q[0]).toFixed(1), cy: py(q[1]).toFixed(1), r: 2.6, 'class': 'corner' })); });
    svg.appendChild(el('text', { x: px(0.645), y: py(0.5) + 4, 'text-anchor': 'end', 'class': 'serieslab piecelab' }, 'piece 1'));
    svg.appendChild(el('text', { x: px(0.79), y: py(0.20), 'text-anchor': 'end', 'class': 'serieslab piecelab' }, 'piece 2'));
    svg.appendChild(el('text', { x: px(0.80), y: py(0.655) - 7, 'text-anchor': 'middle', 'class': 'serieslab piecelab' }, 'piece 3'));
  }

  // ---- choosing a width
  function show() {
    var i = C.info(D, st.a);
    $('say').textContent = C.sentence(D, st.a); $('width').value = st.a;
    $('prev2').disabled = C.next(D, st.a, -1, true) === null; $('next2').disabled = C.next(D, st.a, 1, true) === null; $('prevother').disabled = C.next(D, st.a, -1, false) === null; $('nextother').disabled = C.next(D, st.a, 1, false) === null;
    mark(); drawBar();
    document.body.setAttribute('data-family', i && i.family ? i.family : 'none');
  }
  function pick(a) { a = Math.round(a); if (!(a >= D.first)) a = D.first; if (a > D.top) a = D.top; st.a = a; show(); }
  function fromPointer(clientX) { var svg = $('dots'), r = svg.getBoundingClientRect(), x = (clientX - r.left) * 390 / r.width; pick(FROM + (x - X0) / (X1 - X0) * (D.top - FROM)); }
  function binFromPointer(clientX) { var svg = $('spread'), r = svg.getBoundingClientRect(), x = (clientX - r.left) * 390 / r.width, k = Math.floor((x - SX0) / (SX1 - SX0) * 100); st.bin = Math.max(0, Math.min(99, k)); saySpread(); }
  function start() {
    var c = C.counts(D);
    $('count').textContent = 'Of the ' + C.num(c.levels) + ' widths from 200 to ' + C.num(D.top) + ' columns, ' + C.num(c.lowByMiddle) + ' are LOW by the paper’s rule and ' + C.num(c.lowByBite) + ' have their bar’s first bite in row 2; the two disagree at ' + c.disagree + ' widths. (Your browser counted that just now, from the table this page carries.)';
    drawDots(); drawSpread(); drawPieces(); saySpread(); show();
    $('dots').addEventListener('click', function (e) { fromPointer(e.clientX); });
    $('dots').addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') fromPointer(e.clientX); });
    $('spread').addEventListener('click', function (e) { binFromPointer(e.clientX); });
    $('spread').addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') binFromPointer(e.clientX); });
    $('width').addEventListener('change', function () { pick(+$('width').value); });
    $('minus').addEventListener('click', function () { pick(st.a - 1); }); $('plus').addEventListener('click', function () { pick(st.a + 1); });
    $('prev2').addEventListener('click', function () { var x = C.next(D, st.a, -1, true); if (x !== null) pick(x); });
    $('next2').addEventListener('click', function () { var x = C.next(D, st.a, 1, true); if (x !== null) pick(x); });
    $('nextother').addEventListener('click', function () { var x = C.next(D, st.a, 1, false); if (x !== null) pick(x); });
    $('prevother').addEventListener('click', function () { var x = C.next(D, st.a, -1, false); if (x !== null) pick(x); });
  }
  window.TwoPage = { pick: pick, state: st, bin: function (k) { st.bin = k; saySpread(); } };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
