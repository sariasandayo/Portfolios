// 共有用の画像 og/<id>.png と、サイト全体の og/site.png（1200×630）を撮る。サイトをローカルで配信してから実行する:
//   python3 -m http.server 8766 & node tools/og_shots.js http://localhost:8766/
// puppeteer-core と Chrome が必要（CHROME にパスを渡す）
const p = require(process.env.PPTR || 'puppeteer-core'), fs = require('fs'), path = require('path');
const base = process.argv[2] || 'http://localhost:8766/', root = path.resolve(__dirname, '..');
const src = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const ids = [...src.slice(src.indexOf('const WORKS=['), src.indexOf('];', src.indexOf('const WORKS=['))).matchAll(/\{id:'([\w-]+)'/g)].map(m => m[1]);
(async () => {
  const b = await p.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  fs.mkdirSync(path.join(root, 'og'), { recursive: true });
  for (const id of ['site', ...ids]) {
    const pg = await b.newPage(); await pg.setViewport({ width: 1200, height: 630 });
    await pg.goto(base + 'index.html' + (id === 'site' ? '' : '#' + id)); await new Promise(r => setTimeout(r, 9500));
    await pg.screenshot({ path: path.join(root, 'og', id + '.png') }); await pg.close(); console.log('og/' + id + '.png');
  }
  await b.close();
})();
