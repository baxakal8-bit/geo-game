const html = require('fs').readFileSync('c:/Users/Bax/Desktop/github repos/karpathy-jobs/GEO GAME/standalone.html', 'utf8');
const normFn = html.match(/normalizeString\(s\) \{([\s\S]*?)findByCapital/)[1];
const normalizeString = new Function('s', normFn + '; return typeof aliases !== "undefined" ? (aliases[n] || n) : n;');
console.log('Finland:', normalizeString('Finland'));
console.log('Turkey:', normalizeString('Turkey'));
console.log('Türkiye:', normalizeString('Türkiye'));
