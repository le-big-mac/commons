// test-core.js : core.js held against the Python second hand (page-check.json)
const C = require('./core.js'), chk = require('./page-check.json'); let n = 0, bad = 0;
function must(ok, what) { n += 1; if (!ok) { bad += 1; console.log('FAILED: ' + what); } }
must(C.BOARDS.beam.cells.length === chk.board1.cells && C.BOARDS.beam.need === 27, 'the beam has 27 cells');
const P = C.beamPackings(), key = a => a.slice().sort().join(' ');
const want = chk.board1.packings.map(p => key(p.map(c => 'b' + c[0] + c[1] + c[2])));
must(P.length === 6 && P.map(key).sort().join('|') === want.sort().join('|'), 'the six packings of the beam are the Python ones');
P.forEach((p, i) => { const t = C.tally('beam', p); must(t.done && t.once === 27 && t.more === 0 && t.none === 0 && p.length === 5, 'packing ' + (i + 1) + ' covers every cell once'); });
must(C.BOARDS.slab.cells.length === chk.board2.board && C.BOARDS.slab.need === chk.board2.need, 'the slab board has 79 cells, 43 of them to cover');
const t = C.tally('slab', C.SLAB_BEST); must(t.once === chk.board2.most && t.more === 0 && t.none === 1 && C.SLAB_MOST === chk.board2.most, 'the stored arrangement covers 42 once, none twice');
must(C.ball('slab', 's1_0_0').length === 6 && C.ball('slab', 's2_0_0').length === 7 && C.ball('beam', 'b011').length === 7 && C.ball('beam', 'b000').length === 5 && C.ball('beam', 'b001').length === 6, 'the sizes of some crosses');
must(C.sentence('beam', C.tally('beam', [])).indexOf('No cross yet') === 0 && C.sentence('beam', C.tally('beam', P[0])).indexOf('Done') === 0 && C.sentence('slab', t).indexOf('never 43') > 0, 'the sentences');
const one = C.tally('beam', ['b011']); must(one.once === 7 && one.more === 0 && one.none === 20 && one.once + one.more + one.none === 27, 'one cross in the middle of a slice');
console.log('CORE TEST: ' + n + ' assertions, ' + bad + ' failed');
