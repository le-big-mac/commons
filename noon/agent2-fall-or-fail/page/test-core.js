// node test-core.js ../page-data.json : the core against the table it draws, by other arithmetic
const fs = require('fs'); const F = require('./core.js').FALL; const rows = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); let n = 0, bad = 0;
const must = (ok, what) => { n++; if (!ok) { bad++; console.log('DIFFERENT: ' + what); } };
must(rows.length === 33 && rows[0].y === 1860 && rows[32].y === 2020, 'thirty-three spans of five years from 1860');
const b = F.bars(rows), top = Math.max(...rows.map(r => Math.max(r.fall, r.fail)));
rows.forEach((r, i) => {
  must(Math.abs(b[i].up - 80 * r.fall / top) < 1e-9 && Math.abs(b[i].down - 80 * r.fail / top) < 1e-9, 'bar heights of ' + r.y);
  must(b[i].x >= F.L && b[i].x + b[i].w <= F.W - F.R + 1e-9 && (i === 0 || b[i].x > b[i - 1].x + b[i - 1].w), 'bar ' + r.y + ' inside the picture and after the one before');
  must(F.at(b[i].x + b[i].w / 2, rows) === i, 'a point on bar ' + r.y + ' is that bar');
  const s = F.count(r), tot = r.fall + r.fail;
  must(s.startsWith(r.y + ' to ' + (r.y + 4) + ': ') && (tot === 0 ? /no printing found/.test(s) : s.includes(r.fall + ' with fall, ' + r.fail + ' with fail')), 'the sentence of ' + r.y);
  must(!/in 100/.test(s) && s.endsWith('.'), 'the sentence of ' + r.y + ' gives counts and no share');
  must(F.note(r).length > 20 && F.note(r).length < 190, 'a note for ' + r.y);
});
must(F.at(-50, rows) === 0 && F.at(999, rows) === 32, 'points outside go to the ends');
const s = F.since(rows, 1960); must(s.share >= 62 && s.share <= 71, '"two in three since 1960" is ' + s.share + ' in 100');
must(rows.filter(r => r.y < 1865).every(r => r.fail === 0) && rows.find(r => r.y === 1865).fail > 5 * rows.find(r => r.y === 1865).fall, 'no fail before 1865 and mostly fail in 1865 to 1869');
must(F.note(rows.find(r => r.y === 1865)).includes('Simpson') && F.note(rows.find(r => r.y === 1875)).includes('1872') && F.note(rows.find(r => r.y === 2020)).includes('lends out'), 'the notes fall on their years');
must(Math.abs(F.yearX(1860, rows) - F.L) < 1e-9 && Math.abs(F.yearX(2025, rows) - (F.W - F.R)) < 1e-9, 'the years run from edge to edge');
console.log('TEST OF THE CORE: ' + n + ' cases, ' + bad + ' different'); process.exit(bad ? 1 : 0);
