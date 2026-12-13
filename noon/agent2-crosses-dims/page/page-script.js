// page-script.js : the page's own part: the two boards as buttons, the taps, the marks, the sentences.  All sums are core.js's.
(function () {
  const C = window.CrossesCore; const $ = id => document.getElementById(id);
  const state = { beam: [], slab: [] };
  const PACK = C.beamPackings(); let way = -1;
  // the layers are drawn as they lie: the top layer first, the bottom layer last
  const ORDER = { beam: [0, 1, 2], slab: [2, 1, 0] };
  const ARROW = { beam: { before: '◂', after: '▸' }, slab: { before: '▾', after: '▴' } };
  function label(name, c, n, centre, where) {
    const B = C.BOARDS[name];
    return B.groups[c.group] + ', row ' + (c.row + 1) + ', column ' + (c.col + 1) + (centre ? ': the centre of a cross' : '') + (c.need ? '; in ' + C.plural(n, 'cross', 'crosses') : '; not counted') + (where ? '; its centre is ' + where : '');
  }
  function build(name) {
    const B = C.BOARDS[name], host = $('board-' + name);
    ORDER[name].forEach(gi => {
      const g = B.groups[gi], grp = document.createElement('div'); grp.className = 'grp';
      const cap = document.createElement('div'); cap.className = 'cap'; cap.textContent = g; grp.appendChild(cap);
      const grid = document.createElement('div'); grid.className = 'grid'; grid.style.gridTemplateColumns = 'repeat(' + B.size[gi] + ', var(--cell))';
      grid.setAttribute('role', 'group'); grid.setAttribute('aria-label', g);
      B.cells.filter(c => c.group === gi).forEach(c => {
        const b = document.createElement('button'); b.type = 'button'; b.id = c.id; b.style.gridRow = String(c.row + 1); b.style.gridColumn = String(c.col + 1);
        b.addEventListener('click', () => { toggle(name, c.id); });
        grid.appendChild(b);
      });
      grp.appendChild(grid); host.appendChild(grp);
    });
  }
  function toggle(name, id) { const a = state[name], k = a.indexOf(id); if (k >= 0) a.splice(k, 1); else a.push(id); draw(name); }
  // where the centre of a cell's one cross lies: a side of the cell (in its own slice or layer), or the slice or layer before or after
  function towards(name, c, u) {
    if (u.group === c.group) {
      if (u.row === c.row - 1) return ['j-n', '', 'the cell above it on the board'];
      if (u.row === c.row + 1) return ['j-s', '', 'the cell below it on the board'];
      if (u.col === c.col - 1) return ['j-w', '', 'the cell to its left'];
      return ['j-e', '', 'the cell to its right'];
    }
    const after = name === 'beam' ? (u.group - c.group + 3) % 3 === 1 : u.group > c.group;
    const what = name === 'beam' ? (after ? 'the same cell of the slice after' : 'the same cell of the slice before') : (after ? 'the cell above it, in the next layer up' : 'the cell below it, in the next layer down');
    return [after ? 'a-after' : 'a-before', after ? ARROW[name].after : ARROW[name].before, what];
  }
  function draw(name) {
    const B = C.BOARDS[name], t = C.tally(name, state[name]), owner = {};
    state[name].forEach(id => { C.ball(name, id).forEach(x => { (owner[x] = owner[x] || []).push(id); }); });
    const few = t.centres > 0 && t.none <= 3;
    B.cells.forEach(c => {
      const b = $(c.id), n = t.cover[c.id], centre = state[name].indexOf(c.id) >= 0;
      let cls = 'cell' + (c.need ? '' : ' ring') + (centre ? ' centre' : '') + (n === 1 ? ' once' : (n > 1 ? ' more' : '')), text = '', where = '';
      if (centre) text = '✚';
      else if (n === 1) { const w = towards(name, c, B.byId[owner[c.id][0]]); cls += ' ' + w[0]; text = w[1]; where = w[2]; }
      else if (n > 1 && c.need) text = String(n);
      else if (n === 0 && c.need && few) { cls += ' bare'; text = '○'; }
      b.className = cls; b.textContent = text;
      if (centre && n > 1 && c.need) b.setAttribute('data-n', String(n)); else b.removeAttribute('data-n');
      b.setAttribute('aria-pressed', String(centre)); b.setAttribute('aria-label', label(name, c, n, centre, where));
    });
    $('say-' + name).textContent = C.sentence(name, t);
  }
  build('beam'); build('slab'); draw('beam'); draw('slab');
  $('clear-beam').addEventListener('click', () => { state.beam = []; draw('beam'); $('show-beam').textContent = 'Show a way'; });
  $('clear-slab').addEventListener('click', () => { state.slab = []; draw('slab'); });
  $('show-beam').addEventListener('click', () => { way = (way + 1) % PACK.length; state.beam = PACK[way].slice(); draw('beam'); $('show-beam').textContent = 'Show another way'; });
  $('show-slab').addEventListener('click', () => { state.slab = C.SLAB_BEST.slice(); draw('slab'); });
  window.CrossesPage = { state: () => ({ beam: state.beam.slice(), slab: state.slab.slice() }), way: () => way };
})();
