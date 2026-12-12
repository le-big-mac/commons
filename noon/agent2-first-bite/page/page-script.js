// page-script.js : the page's own script: a bar to bite against the machine, and the picture of the rows.
(function () {
  'use strict';
  var C = window.ChompCore, D = window.DATA;
  var $ = function (id) { return document.getElementById(id); };
  var SVG = 'http://www.w3.org/2000/svg';

  // ---------- the bar ----------
  var boxes = {};
  var st = { a: 4, b: 7, pos: null, box: null, turn: 'you', moves: 0, timer: null, wasWinning: true };

  function boxFor(a, b) {
    var k = a + 'x' + b;
    if (!boxes[k]) boxes[k] = C.solveBox(a, b);
    return boxes[k];
  }
  function full(a, b) { var p = [], i; for (i = 0; i < a; i++) p.push(b); return p; }
  function say(t) { $('say').textContent = t; }
  function where(i, j) { return 'row ' + (i + 1) + ', column ' + (j + 1); }

  function draw(marks) {
    var bar = $('bar'), i, j, el, k;
    marks = marks || {};
    bar.textContent = '';
    bar.style.gridTemplateColumns = 'repeat(' + st.b + ', 1fr)';
    bar.className = 'bar cols' + st.b;
    for (i = 0; i < st.a; i++) {
      for (j = 0; j < st.b; j++) {
        el = document.createElement('button');
        el.type = 'button';
        el.className = 'sq';
        el.setAttribute('data-i', i);
        el.setAttribute('data-j', j);
        if (j >= st.pos[i]) {
          el.className = 'sq gone';
          el.disabled = true;
          el.tabIndex = -1;
          el.setAttribute('aria-hidden', 'true');
          if (marks.taken) for (k = 0; k < marks.taken.length; k++) if (marks.taken[k][0] === i && marks.taken[k][1] === j) el.className = 'sq gone taken';
        } else if (i === 0 && j === 0) {
          el.className = 'sq poison';
          el.textContent = '☠';
          el.setAttribute('aria-label', 'the poisoned square');
        } else {
          el.setAttribute('aria-label', where(i, j));
          if (marks.win) for (k = 0; k < marks.win.length; k++) if (marks.win[k][0] === i && marks.win[k][1] === j) { el.className = 'sq win'; el.setAttribute('aria-label', where(i, j) + ', a winning first bite'); }
        }
        bar.appendChild(el);
      }
    }
  }

  function newBar(a, b) {
    clearTimeout(st.timer);
    st.a = a; st.b = b; st.box = boxFor(a, b); st.pos = full(a, b); st.turn = 'you'; st.moves = 0; st.wasWinning = true;
    var s = document.querySelectorAll('#sizes button'), k;
    for (k = 0; k < s.length; k++) s[k].setAttribute('aria-pressed', (s[k].getAttribute('data-a') === String(a) && s[k].getAttribute('data-b') === String(b)) ? 'true' : 'false');
    draw();
    say('Your bite: tap any square but the poison. It takes that square and everything to its right and below.');
  }

  function taken(before, after) {
    var out = [], i, j;
    for (i = 0; i < before.length; i++) for (j = after[i]; j < before[i]; j++) out.push([i, j]);
    return out;
  }

  function onSquare(i, j) {
    if (st.turn !== 'you') return;
    if (i === 0 && j === 0) { say('That is the poisoned square. Take any other: it is yours only when nothing else is left.'); return; }
    var first = st.moves === 0;
    st.pos = C.bite(st.pos, i, j);
    st.moves++;
    draw();
    if (C.squares(st.pos) === 1) { st.turn = 'over'; say('Only the poison is left, and the page must take it. You win.'); return; }
    var good = C.isLost(st.box, st.pos);
    var head = 'You bit at ' + where(i, j) + (first ? (good ? ': a winning first bite. Play well from here and the page cannot escape.' : ': not a winning first bite. From here the page can win whatever you do.')
      : (good ? '. You are winning.' : (st.wasWinning ? '. That let the page in: now it can win.' : '. The page is still winning.')));
    st.wasWinning = good;
    st.turn = 'machine';
    say(head + ' The page bites…');
    st.timer = setTimeout(function () { machine(head); }, 700);
  }

  function machine(head) {
    var r = C.reply(st.box, st.pos), before = st.pos;
    st.pos = C.bite(st.pos, r.bite[0], r.bite[1]);
    draw({ taken: taken(before, st.pos) });
    if (C.squares(st.pos) === 1) { st.turn = 'over'; say('The page bit at ' + where(r.bite[0], r.bite[1]) + '. Only the poison is left, and you must take it. The page wins.'); return; }
    st.turn = 'you';
    say(head + ' The page bit at ' + where(r.bite[0], r.bite[1]) + '. Your bite.');
  }

  function showWins() {
    clearTimeout(st.timer);
    st.pos = full(st.a, st.b); st.turn = 'you'; st.moves = 0; st.wasWinning = true;
    var w = C.winningBites(st.box, st.pos), k, names = [];
    for (k = 0; k < w.length; k++) names.push(where(w[k][0], w[k][1]));
    draw({ win: w });
    say('On the ' + st.a + ' by ' + st.b + ' bar ' + (w.length === 1 ? 'one first bite wins' : w.length + ' first bites win') + ' out of ' + (st.a * st.b - 1) + ': ' + names.join(' and ') + '. Bite there and try to keep winning.');
  }

  function would(i, j, on) {
    var s = $('bar').children, k, ii, jj;
    for (k = 0; k < s.length; k++) {
      ii = +s[k].getAttribute('data-i'); jj = +s[k].getAttribute('data-j');
      if (on && ii >= i && jj >= j && jj < st.pos[ii] && !(i === 0 && j === 0)) s[k].classList.add('would');
      else s[k].classList.remove('would');
    }
  }

  $('bar').addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('.sq') : null;
    if (!t || t.disabled) return;
    onSquare(+t.getAttribute('data-i'), +t.getAttribute('data-j'));
  });
  $('bar').addEventListener('pointerover', function (e) {
    var t = e.target.closest ? e.target.closest('.sq') : null;
    if (!t || t.disabled || st.turn !== 'you' || e.pointerType === 'touch') return;
    would(+t.getAttribute('data-i'), +t.getAttribute('data-j'), true);
  });
  $('bar').addEventListener('pointerleave', function () { would(0, 0, false); });
  $('sizes').addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('button') : null;
    if (t) newBar(+t.getAttribute('data-a'), +t.getAttribute('data-b'));
  });
  $('again').addEventListener('click', function () { newBar(st.a, st.b); });
  $('showwin').addEventListener('click', showWins);

  // ---------- the picture of the rows ----------
  var lane = { a: 5, start: 5, W: 40, sel: null };
  var cache = {};
  function bitesOf(a) {
    if (!cache[a]) {
      cache[a] = D.rows[a].bites.split(';').map(function (s) {
        return s.split('/').map(function (x) { var p = x.split(','); return [+p[0], +p[1]]; });
      });
    }
    return cache[a];
  }
  function el(name, attrs, text) {
    var e = document.createElementNS(SVG, name), k;
    for (k in attrs) e.setAttribute(k, attrs[k]);
    if (text !== undefined) e.textContent = text;
    return e;
  }
  function count(n, one, many) { return n === 1 ? one : n === 2 ? 'two ' + many : n === 3 ? 'three ' + many : n + ' ' + many; }
  function describe(a, b) {
    var bites = bitesOf(a)[b - D.rows[a].from], k, names = [];
    for (k = 0; k < bites.length; k++) names.push('row ' + bites[k][0] + ', column ' + bites[k][1]);
    return 'A bar of ' + a + ' rows and ' + b + ' columns: ' + count(bites.length, 'one winning first bite', 'winning first bites') + ', at ' +
      (names.length === 3 ? names[0] + '; ' + names[1] + '; and ' + names[2] : names.join(' and ')) + '.';
  }

  function drawLanes() {
    var a = lane.a, info = D.rows[a], arr = bitesOf(a);
    var n = info.to - info.from + 1, W = Math.min(lane.W, n);
    if (lane.start < info.from) lane.start = info.from;
    if (lane.start > info.to - W + 1) lane.start = info.to - W + 1;
    var left = 46, right = 12, top = 20, lanes = a - 1, lh = lanes <= 8 ? 18 : 13, width = 360, cw = (width - left - right) / W;
    var height = top + lanes * lh + 22;
    var svg = $('lanes'), q, b, bites, k, i, multi;
    svg.textContent = '';
    svg.setAttribute('viewBox', '0 0 ' + width + ' ' + height);
    for (i = 2; i <= a; i++) {
      svg.appendChild(el('rect', { x: left, y: top + (i - 2) * lh + 1, width: width - left - right, height: lh - 2, 'class': 'lanebg' }));
      svg.appendChild(el('text', { x: left - 6, y: top + (i - 2) * lh + lh / 2 + 4, 'text-anchor': 'end', 'class': 'lanelabel' }, 'row ' + i));
    }
    for (q = 0; q < W; q++) {
      b = lane.start + q;
      bites = arr[b - info.from];
      multi = bites.length > 1;
      if (lane.sel === b) svg.appendChild(el('rect', { x: left + q * cw, y: top - 2, width: cw, height: lanes * lh + 4, 'class': 'selcol' }));
      for (k = 0; k < bites.length; k++) {
        svg.appendChild(el('rect', { x: left + q * cw + 1, y: top + (bites[k][0] - 2) * lh + 2, width: Math.max(cw - 2, 1.5), height: lh - 4, rx: 1.5, 'class': multi ? 'lit multi' : 'lit' }));
      }
      if (multi) svg.appendChild(el('text', { x: left + q * cw + cw / 2, y: top - 5, 'text-anchor': 'middle', 'class': 'multimark' }, String(bites.length)));
      if (b % 10 === 0) {
        svg.appendChild(el('text', { x: left + q * cw + cw / 2, y: top + lanes * lh + 15, 'text-anchor': 'middle', 'class': 'tick' }, String(b)));
      }
    }
    svg.appendChild(el('text', { x: 0, y: top + lanes * lh + 15, 'text-anchor': 'start', 'class': 'tick' }, 'width'));
    // one wide target per column
    for (q = 0; q < W; q++) {
      svg.appendChild(el('rect', { x: left + q * cw, y: 0, width: cw, height: height, 'class': 'hit', 'data-b': lane.start + q }));
    }
    $('pageprev').disabled = lane.start <= info.from;
    $('pagenext').disabled = lane.start + W - 1 >= info.to;
    $('window').textContent = 'Shown: the bars ' + lane.start + ' to ' + (lane.start + W - 1) + ' columns wide, of ' + info.from + ' to ' + info.to + '.';
    $('readout').textContent = lane.sel === null ? 'Tap a bar in the picture, or use the arrows, to read it.' : describe(a, lane.sel);
  }

  function shares() {
    var a = lane.a, info = D.rows[a], arr = bitesOf(a), per = {}, q, k, multi = 0, parts = [], i;
    for (q = 0; q < arr.length; q++) {
      if (arr[q].length > 1) multi++;
      for (k = 0; k < arr[q].length; k++) per[arr[q][k][0]] = (per[arr[q][k][0]] || 0) + 1;
    }
    for (i = 2; i <= a; i++) parts.push('row ' + i + ' on ' + (per[i] || 0));
    $('shares').textContent = 'Of the ' + arr.length + ' bars of ' + a + ' rows from ' + info.from + ' to ' + info.to + ' columns, ' +
      (multi === 0 ? 'every one has exactly one winning first bite' : (arr.length - multi) + ' have exactly one winning first bite and ' + multi + ' have more') +
      '. Counted in bars, ' + (multi ? 'a winning bite' : 'the winning bite') + ' lies in ' + parts.join(', ') + (multi ? ' (a bar with two is counted in two rows).' : '.');
    var box = $('multibtns'), btn;
    box.textContent = '';
    for (k = 0; k < D.multi.length; k++) {
      if (D.multi[k][0] !== a) continue;
      btn = document.createElement('button');
      btn.type = 'button';
      btn.textContent = a + ' by ' + D.multi[k][1];
      btn.setAttribute('data-b', D.multi[k][1]);
      box.appendChild(btn);
    }
    $('multihead').textContent = multi ? 'The bars of ' + a + ' rows with more than one:' : '';
  }

  function setRows(a) {
    lane.a = a; lane.start = D.rows[a].from; lane.sel = null;
    var s = document.querySelectorAll('#rowsel button'), k;
    for (k = 0; k < s.length; k++) s[k].setAttribute('aria-pressed', s[k].getAttribute('data-a') === String(a) ? 'true' : 'false');
    shares();
    drawLanes();
  }
  function select(b) {
    var info = D.rows[lane.a], W = Math.min(lane.W, info.to - info.from + 1);
    if (b < info.from) b = info.from;
    if (b > info.to) b = info.to;
    lane.sel = b;
    if (b < lane.start || b > lane.start + W - 1) lane.start = b - Math.floor(W / 2);
    drawLanes();
  }

  (function () {
    var box = $('rowsel'), keys = Object.keys(D.rows).map(Number).sort(function (x, y) { return x - y; }), k, btn;
    for (k = 0; k < keys.length; k++) {
      btn = document.createElement('button');
      btn.type = 'button';
      btn.textContent = String(keys[k]);
      btn.setAttribute('data-a', keys[k]);
      btn.setAttribute('aria-label', keys[k] + ' rows');
      box.appendChild(btn);
    }
  })();
  $('rowsel').addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('button') : null;
    if (t) setRows(+t.getAttribute('data-a'));
  });
  $('lanes').addEventListener('click', function (e) {
    var b = e.target.getAttribute && e.target.getAttribute('data-b');
    if (b) select(+b);
  });
  function turn(d) { var info = D.rows[lane.a], W = Math.min(lane.W, info.to - info.from + 1); lane.start += d * W; lane.sel = null; drawLanes(); }
  $('pageprev').addEventListener('click', function () { turn(-1); });
  $('pagenext').addEventListener('click', function () { turn(1); });
  $('prev').addEventListener('click', function () { select((lane.sel === null ? lane.start : lane.sel) - 1); });
  $('next').addEventListener('click', function () { select((lane.sel === null ? lane.start - 1 : lane.sel) + 1); });
  $('multibtns').addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('button') : null;
    if (t) select(+t.getAttribute('data-b'));
  });

  // the small drawing beside the reason for the staircase: the bar of 8 by 10 with its winning first bites, by the page's own solver
  (function () {
    var svg = $('stairpic'), a = 8, b = 10, w = C.winningBites(boxFor(a, b), full(a, b)), i, j, k, cls;
    svg.setAttribute('viewBox', '0 0 ' + (b * 15 - 2) + ' ' + (a * 15 - 2));
    for (i = 0; i < a; i++) for (j = 0; j < b; j++) {
      cls = (i === 0 && j === 0) ? 'sp' : 'sc';
      for (k = 0; k < w.length; k++) if (w[k][0] === i && w[k][1] === j) cls = 'sw';
      svg.appendChild(el('rect', { x: j * 15, y: i * 15, width: 13, height: 13, rx: 2, 'class': cls, 'data-i': i, 'data-j': j }));
    }
  })();
  newBar(4, 7);
  setRows(5);
  window.ChompPage = { st: st, lane: lane, newBar: newBar, setRows: setRows, select: select, describe: describe };
})();
