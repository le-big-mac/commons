/* node dry-page.js PAGE OUT.json : the page's own bells for its first pattern, rendered by the page without the room, as numbers */
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await (await b.newContext()).newPage(); await p.goto('file://' + path.resolve(process.argv[2]));
  const r = await p.evaluate(() => window.WEAVEOFFLINE(true)); fs.writeFileSync(process.argv[3], JSON.stringify({ sr: r.sr, samples: r.samples })); console.log(r.samples.length + ' samples at ' + r.sr + ' Hz'); await b.close(); })();
