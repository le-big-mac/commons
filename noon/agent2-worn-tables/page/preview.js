// preview.js GROUP OUT.png : the picture of one group, for my own look (not the page's test)
const fs = require('fs'); const { chromium } = require('playwright');
const c = require('./core.js').init(JSON.parse(fs.readFileSync('data.json', 'utf8'))); const g = process.argv[2];
const svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + c.W + ' ' + c.height() + '" width="390">' +
  '<style>.lab{font:10.5px system-ui,sans-serif;fill:#52514e}.ax{stroke:#c3c2b7}.sel0{fill:none;stroke:#fcfcfb;stroke-width:4.5}.sel{fill:none;stroke:#0b0b0b;stroke-width:1.8}</style>' + c.stripes(g) + c.mark(g, 3) + '</svg>';
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 400, height: 320 } });
  await p.setContent('<body style="margin:4px;background:#fcfcfb">' + svg + '<p style="font:13px sans-serif">' + c.caption(g) + '<br>' + c.words(g, 3).join('<br>') + '</p></body>');
  await p.screenshot({ path: process.argv[3], fullPage: true }); await b.close(); })();
