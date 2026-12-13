// node test-core.js : core.js's sentences and figures for the settings of page-check.json (made in Python by a second hand)
const C = require('./core.js'), K = require('./page-check.json'); let bad = 0;
for (const k of Object.keys(K)) {
  const v = Object.assign({}, C.HALES, K[k].fields, { plantHours: K[k].hours }), c = C.chain(v);
  if (C.sentence(v) !== K[k].sentence || Math.abs(c.plantUnder - K[k].plantUnder) > 1e-9 || Math.abs(c.manUnder - K[k].manUnder) > 1e-9 || Math.abs(c.ratio - K[k].ratio) > 1e-9) { bad++; console.log('DIFFERS: ' + k); }
}
for (const k of Object.keys(C.PRESETS)) { const v = C.preset(k); if (['plantOz', 'plantIn2', 'manOz', 'lungsOz', 'manFt2'].some(f => Math.abs(v[f] - K[k].fields[f]) > 1e-9) || v.plantHours !== K[k].hours) { bad++; console.log('A BUTTON\'S FIGURES DIFFER: ' + k); } }
console.log('CORE: ' + Object.keys(K).length + ' settings and ' + Object.keys(C.PRESETS).length + ' buttons held against the Python table, ' + bad + ' differ'); process.exit(bad ? 1 : 0);
