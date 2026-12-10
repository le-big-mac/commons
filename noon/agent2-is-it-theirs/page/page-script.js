// page-script.js : the page's own doing: the game of ten (one quotation at a time, yes or no, what was found), then all 68 as names
// in their groups, each opening what was found in its own place; the ten carry a mark of how the visitor guessed.
(function () {
  const $ = id => document.getElementById(id), mk = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; };
  // my sentence with its titles slanted
  const put = (el, marked) => QUOTES.parts(marked).forEach(p => el.appendChild(p[1] ? mk('i', null, p[0]) : document.createTextNode(p[0])));
  const G = DATA.game.map(id => QUOTES.byId(DATA, id)), guessed = {};
  let at = 0, right = 0, answered = false;
  // ---- the game
  function show() {
    const it = G[at]; answered = false;
    $('count').textContent = (at + 1) + ' of ' + G.length; $('q').textContent = '“' + it.q + '”'; $('by').textContent = it.by;
    $('game-say').textContent = ''; $('yes').disabled = false; $('no').disabled = false; $('yes').setAttribute('aria-pressed', 'false'); $('no').setAttribute('aria-pressed', 'false');
    $('next').hidden = true; document.body.setAttribute('data-at', String(at)); document.body.setAttribute('data-answered', '0');
  }
  function answer(pick) {
    if (answered) return; answered = true; const it = G[at], v = QUOTES.judge(it, pick); if (v.right) right++; guessed[it.id] = v.right;
    $(pick).setAttribute('aria-pressed', 'true'); $('yes').disabled = true; $('no').disabled = true;
    const s = $('game-say'); s.textContent = ''; s.appendChild(mk('b', null, v.lead)); s.appendChild(document.createTextNode(' ')); put(s, v.marked);
    $('next').textContent = at + 1 < G.length ? 'Next' : 'See all ' + DATA.items.length; $('next').hidden = false; if (at + 1 === G.length) $('skip').hidden = true;
    document.body.setAttribute('data-answered', '1'); document.body.setAttribute('data-right', String(right));
  }
  $('yes').addEventListener('click', () => answer('yes')); $('no').addEventListener('click', () => answer('no'));
  $('next').addEventListener('click', () => { if (!answered) return; if (at + 1 < G.length) { at++; show(); } else finish(true); });
  $('skip').addEventListener('click', () => finish(false));
  function finish(played) {
    $('game').hidden = true; $('skip').hidden = true; $('lead-q').hidden = true; $('means').hidden = true; $('after').hidden = false;
    $('score').textContent = played ? QUOTES.sayScore(DATA, right) : ''; $('score').hidden = !played;
    // the ten among the names: a mark of how the visitor guessed
    if (played) Object.keys(guessed).forEach(id => { const b = document.querySelector('.chips button[data-id="' + id + '"]'), m = mk('span', 'mark', guessed[id] ? ' · you ✓' : ' · you ✗'); m.setAttribute('aria-label', guessed[id] ? ', you guessed right' : ', you guessed wrong'); b.appendChild(m); b.setAttribute('data-guess', guessed[id] ? 'right' : 'wrong'); });
    document.body.setAttribute('data-done', played ? 'played' : 'skipped'); if (played) $('score').scrollIntoView({ block: 'start' });
  }
  // ---- all 68: a heading with its count, what the heading means and a bar for each group, then a name for each quotation; a name
  // opens what was found, in its place; one at a time, unless the visitor has asked for all of them open
  const c = QUOTES.counts(DATA), most = Math.max.apply(null, c.groups), opened = new Map(), chips = []; let all = false;
  $('all-say').textContent = QUOTES.sayAll(DATA); $('rests').textContent = QUOTES.sayRests(DATA);
  DATA.groups.forEach((name, k) => {
    const sec = mk('section', 'grp'); sec.id = 'g' + k;
    const h = mk('h3', null, name + ': '); h.appendChild(mk('b', 'n', String(c.groups[k]))); sec.appendChild(h);
    sec.appendChild(mk('p', 'gloss', DATA.gloss[k]));
    const bar = mk('div', 'bar'); bar.style.width = (100 * c.groups[k] / most).toFixed(1) + '%'; bar.setAttribute('data-n', c.groups[k]); sec.appendChild(bar);
    const box = mk('div', 'chips');
    DATA.items.filter(it => it.g === k).forEach(it => {
      const b = mk('button', null, it.chip); b.type = 'button'; b.setAttribute('data-id', it.id); b.setAttribute('aria-expanded', 'false');
      b.addEventListener('click', () => toggle(it, b)); box.appendChild(b); chips.push([it, b]);
    });
    sec.appendChild(box); $('groups').appendChild(sec);
  });
  function shut(id) { const o = opened.get(id); if (!o) return; o.panel.remove(); o.b.setAttribute('aria-expanded', 'false'); opened.delete(id); }
  function show1(it, b) {
    const t = QUOTES.tell(it), panel = mk('div', 'detail'); panel.id = 'detail-' + it.id; panel.setAttribute('role', 'region'); panel.setAttribute('aria-label', it.chip);
    panel.appendChild(mk('p', 'dq', '“' + it.q + '”')); panel.appendChild(mk('p', 'dby', it.by));
    const p = mk('p', 'say'); p.appendChild(mk('b', null, t.head)); p.appendChild(document.createTextNode(' ')); put(p, t.marked); panel.appendChild(p);
    if (it.href) { const m = mk('p', 'say more'), a = mk('a', null, it.more); a.href = it.href; m.appendChild(a); panel.appendChild(m); }
    b.after(panel); b.setAttribute('aria-expanded', 'true'); opened.set(it.id, { b: b, panel: panel }); return panel;
  }
  function toggle(it, b) {
    if (opened.has(it.id)) { shut(it.id); document.body.setAttribute('data-open', all ? 'all' : ''); return; }
    if (!all) [...opened.keys()].forEach(shut);
    const panel = show1(it, b); document.body.setAttribute('data-open', all ? 'all' : it.id);
    panel.scrollIntoView({ block: 'nearest' });
  }
  $('open-all').addEventListener('click', () => {
    all = !all; [...opened.keys()].forEach(shut); if (all) chips.forEach(x => show1(x[0], x[1]));
    $('open-all').textContent = all ? 'Shut them all' : 'Open all ' + DATA.items.length + ' at once'; $('open-all').setAttribute('aria-pressed', all ? 'true' : 'false'); document.body.setAttribute('data-open', all ? 'all' : '');
  });
  show(); document.body.setAttribute('data-settled', '1');
})();
