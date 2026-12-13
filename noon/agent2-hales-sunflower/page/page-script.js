// page-script.js : the page's own part: the buttons, the fields, the sentence and the two bars.  All sums are core.js's.
(function () {
  const C = window.HalesCore; const $ = id => document.getElementById(id);
  const NUM = ['plantOz', 'plantIn2', 'manOz', 'lungsOz', 'manFt2'];
  let v = C.preset('hales');
  const same = (a, b) => NUM.every(k => a[k] === b[k]) && a.plantHours === b.plantHours;
  // the buttons, one for each set of figures
  const box = $('presets');
  Object.keys(C.PRESETS).forEach(name => {
    const b = document.createElement('button'); b.type = 'button'; b.id = 'set-' + name; b.textContent = C.PRESETS[name].label;
    b.addEventListener('click', () => { v = C.preset(name); fill(); draw(); }); box.appendChild(b);
  });
  function fill() { NUM.forEach(k => { $(k).value = String(v[k]); }); }
  function bars(c) {
    // two bars from one edge; their lengths are the depths, on a scale that stays put from button to button
    const X0 = 8, W = 374, top = C.barTop(c);
    const rows = [['the man, in 24 hours', c.manUnder, c.manMm, c.manGm2], ['the plant, in ' + (c.sameHours ? '24' : '12') + ' hours', c.plantUnder, c.plantMm, c.plantGm2]];
    let s = '';
    rows.forEach((r, i) => {
      const y = 4 + i * 50, w = Math.max(2, W * (1 / r[1]) / top);
      s += '<text x="' + X0 + '" y="' + (y + 10) + '">' + r[0] + ': a film 1/' + C.whole(r[1]) + ' of an inch deep</text>';
      s += '<rect class="bar" x="' + X0 + '" y="' + (y + 16) + '" width="' + w.toFixed(1) + '" height="12" rx="2"><title>' + r[0] + ': ' + r[2].toFixed(2) + ' millimetres deep; ' + C.whole(r[3]) + ' grams of water for a square metre of surface</title></rect>';
      s += '<text class="sub" x="' + X0 + '" y="' + (y + 39) + '">' + r[2].toFixed(2) + ' mm; ' + C.whole(r[3]) + ' grams for a square metre of surface</text>';
    });
    $('bars').innerHTML = s;
  }
  function draw() {
    const ok = NUM.every(k => isFinite(v[k]) && v[k] > 0 || (k === 'lungsOz' && v[k] === 0)) && v.lungsOz < v.manOz;
    Object.keys(C.PRESETS).forEach(name => $('set-' + name).setAttribute('aria-pressed', String(same(v, C.preset(name)))));
    $('h12').setAttribute('aria-pressed', String(v.plantHours === 12)); $('h24').setAttribute('aria-pressed', String(v.plantHours === 24));
    if (!ok) { $('say').textContent = 'These figures cannot be reckoned with: every one must be more than nothing, and the lungs’ share less than the whole.'; $('bars').innerHTML = ''; return; }
    $('say').textContent = C.sentence(v); bars(C.chain(v));
  }
  NUM.forEach(k => $(k).addEventListener('input', () => { v[k] = parseFloat($(k).value); draw(); }));
  $('h12').addEventListener('click', () => { v = C.withHours(v, 12); fill(); draw(); }); $('h24').addEventListener('click', () => { v = C.withHours(v, 24); fill(); draw(); });
  fill(); draw();
  window.HalesPage = { state: () => Object.assign({}, v), set: (name) => { v = C.preset(name); fill(); draw(); } };
})();
