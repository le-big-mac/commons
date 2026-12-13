// core.js : the two boards of the page and their sums.  No drawing here.
// Board "beam": a bar of 3 by 3 cells, three slices of it bent into a ring (slice 3 touches slice 1).  27 cells, all to be covered.
// Board "slab": three layers of cells, endless sideways in two directions; of it, the 43 cells within 3 steps of one cell of the bottom
// layer are to be covered, and a centre may stand on any of the 79 cells within 4 steps (further off it would reach none of the 43).
// A cross is a centre with the cells that touch its faces: the neighbours in its own slice or layer, and the cell before and after it
// (beam) or below and above it (slab), where there is one.
(function (root) {
  function beamCells() {
    const out = [];
    for (let s = 0; s < 3; s++) for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) out.push({ id: 'b' + s + i + j, group: s, row: i, col: j, need: true, s: s, i: i, j: j });
    return out;
  }
  function slabCells() {
    const out = [];
    for (let z = 1; z <= 3; z++) {
      const R = 5 - z;
      for (let y = -R; y <= R; y++) for (let x = -R; x <= R; x++) {
        const d = Math.abs(x) + Math.abs(y) + (z - 1);
        if (d <= 4) out.push({ id: 's' + z + '_' + x + '_' + y, group: z - 1, row: y + R, col: x + R, need: d <= 3, x: x, y: y, z: z });
      }
    }
    return out;
  }
  const BOARDS = {
    beam: { name: 'beam', groups: ['slice 1', 'slice 2', 'slice 3'], size: [3, 3, 3], cells: beamCells() },
    slab: { name: 'slab', groups: ['bottom layer', 'middle layer', 'top layer'], size: [9, 7, 5], cells: slabCells() }
  };
  Object.keys(BOARDS).forEach(k => {
    const B = BOARDS[k]; B.byId = {}; B.cells.forEach(c => { B.byId[c.id] = c; }); B.need = B.cells.filter(c => c.need).length;
  });
  // the cells of a cross whose centre stands on the cell with this id (only cells that the board has)
  function ball(name, id) {
    const B = BOARDS[name], c = B.byId[id]; let ids;
    if (name === 'beam') {
      ids = ['b' + c.s + c.i + c.j, 'b' + ((c.s + 1) % 3) + c.i + c.j, 'b' + ((c.s + 2) % 3) + c.i + c.j];
      [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(d => { const i = c.i + d[0], j = c.j + d[1]; if (i >= 0 && i < 3 && j >= 0 && j < 3) ids.push('b' + c.s + i + j); });
    } else {
      ids = ['s' + c.z + '_' + c.x + '_' + c.y, 's' + c.z + '_' + (c.x + 1) + '_' + c.y, 's' + c.z + '_' + (c.x - 1) + '_' + c.y, 's' + c.z + '_' + c.x + '_' + (c.y + 1), 's' + c.z + '_' + c.x + '_' + (c.y - 1)];
      if (c.z > 1) ids.push('s' + (c.z - 1) + '_' + c.x + '_' + c.y);
      if (c.z < 3) ids.push('s' + (c.z + 1) + '_' + c.x + '_' + c.y);
    }
    return ids.filter(x => B.byId[x]);
  }
  // how often each cell is covered, and the counts over the cells that are to be covered
  function tally(name, centres) {
    const B = BOARDS[name], cover = {}; B.cells.forEach(c => { cover[c.id] = 0; });
    centres.forEach(id => { ball(name, id).forEach(x => { cover[x] += 1; }); });
    let once = 0, more = 0, none = 0;
    B.cells.forEach(c => { if (!c.need) return; const n = cover[c.id]; if (n === 1) once += 1; else if (n === 0) none += 1; else more += 1; });
    return { cover: cover, once: once, more: more, none: none, need: B.need, centres: centres.length, done: once === B.need };
  }
  // every way to cover the beam's ring: a plain search (the first cell not yet covered is covered in each way in turn)
  function beamPackings() {
    const B = BOARDS.beam, order = B.cells.map(c => c.id), found = [];
    (function go(k, covered, chosen) {
      while (k < order.length && covered[order[k]]) k += 1;
      if (k === order.length) { found.push(chosen.slice().sort()); return; }
      ball('beam', order[k]).forEach(u => {
        const b = ball('beam', u); if (b.some(x => covered[x])) return;
        const c2 = Object.assign({}, covered); b.forEach(x => { c2[x] = true; }); go(k + 1, c2, chosen.concat([u]));
      });
    })(0, {}, []);
    // each filling is found once: its centres are met in the order of the first cells they cover
    return found;
  }
  // one arrangement on the slab that covers 42 of the 43 exactly once and none twice (found by make-check.py; the page's test counts it again)
  const SLAB_BEST = ["s2_-3_0", "s1_-2_-1", "s3_-1_0", "s1_-1_1", "s1_0_-3", "s2_0_-1", "s2_0_2", "s1_0_4", "s1_1_0", "s3_1_1", "s1_2_-2", "s1_2_2", "s2_3_0"];
  const SLAB_MOST = 42;
  function plural(n, one, many) { return n + ' ' + (n === 1 ? one : many); }
  function sentence(name, t) {
    const what = name === 'beam' ? 'the 27 cells' : 'the 43 marked cells';
    if (t.centres === 0) return 'No cross yet. Tap a cell to put the centre of a cross there; tap it again to take the cross away.';
    if (t.done) return 'Done: every one of ' + what + ' is in exactly one cross. ' + (name === 'beam' ? 'There are six ways to do it; this is one of them.' : '');
    let s = t.once + ' of ' + what + ' ' + (t.once === 1 ? 'is' : 'are') + ' in exactly one cross, ' + t.more + ' in two or more, ' + t.none + ' in none.';
    if (name === 'slab' && t.once === SLAB_MOST && t.more === 0) s += ' That is the most there is: 42, never 43. The cell left out is marked \u25CB, in the bottom layer.';
    return s;
  }
  const api = { BOARDS: BOARDS, ball: ball, tally: tally, beamPackings: beamPackings, SLAB_BEST: SLAB_BEST, SLAB_MOST: SLAB_MOST, sentence: sentence, plural: plural };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.CrossesCore = api;
})(typeof window !== 'undefined' ? window : this);
