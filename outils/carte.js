// Produit carte.js. Dans un dossier à part : npm i world-atlas@2 world-countries topojson-client, puis node carte.js <chemin de sortie>.
const topo = require('world-atlas/countries-110m.json');
const { feature } = require('topojson-client');
const W = require('world-countries');
const parNum = {}; W.forEach((c) => { parNum[c.ccn3] = c; });
const cont = (c) => {
  if (!c) return null;
  if (c.region === 'Americas') return c.subregion === 'South America' ? 'AS' : 'AN';
  return { Africa: 'AF', Europe: 'EU', Asia: 'AA', Oceania: 'OC' }[c.region] || null;
};
const parNom = { Kosovo: 'EU', 'N. Cyprus': 'AA', Somaliland: 'AF', 'W. Sahara': 'AF' };
const LAT0 = 84, LAT1 = -57;
const px = (lon, lat) => [Math.round((lon + 180) * 10) / 10, Math.round((LAT0 - lat) * 10) / 10];
const formes = {}; // code pays → { continent → tracé } (les outre-mer vont avec leur continent)
const aire = (r) => { let a = 0; for (let i = 0; i < r.length; i++) { const [x1, y1] = r[i], [x2, y2] = r[(i + 1) % r.length]; a += x1 * y2 - x2 * y1; } return Math.abs(a / 2); };
for (const f of feature(topo, topo.objects.countries).features) {
  const c = parNum[f.id]; const k = cont(c) || parNom[f.properties.name]; const code = c ? c.cca2 : '_' + f.properties.name;
  if (!k) { if (f.properties.name !== 'Antarctica' && f.properties.name !== 'Fr. S. Antarctic Lands') console.error('?', f.properties.name, f.id); continue; }
  const polys = f.geometry.type === 'Polygon' ? [f.geometry.coordinates] : f.geometry.coordinates;
  for (const poly of polys) {
    let ring = poly[0];
    if (ring.some((p, i) => i && Math.abs(p[0] - ring[i - 1][0]) > 180)) ring = ring.map(([lo, la]) => [lo < 0 ? lo + 360 : lo, la]);
    const r = ring.map(([lo, la]) => px(lo, la));
    // Territoires d'outre-mer d'un pays d'Europe (Guyane, Antilles…) : rangés avec le continent où ils sont
    let kk = k;
    if (k === 'EU') { const mx = ring.reduce((a, p) => a + p[0], 0) / ring.length, my = ring.reduce((a, p) => a + p[1], 0) / ring.length; if (mx < -25) kk = my < 12 ? 'AS' : 'AN'; else if (my < 30 && mx > 40) kk = 'AF'; }
    if (aire(r) < 0.6) continue;
    // points proches fusionnés
    const q = []; for (const p of r) { const l = q[q.length - 1]; if (!l || Math.abs(l[0] - p[0]) + Math.abs(l[1] - p[1]) >= 0.8) q.push(p); }
    if (q.length < 3) continue;
    formes[code] = formes[code] || {}; formes[code][kk] = (formes[code][kk] || '') + 'M' + q.map((p) => p[0] + ' ' + p[1]).join('L') + 'Z';
  }
}
const points = {};
W.forEach((c) => { if (c.latlng && c.latlng.length === 2) points[c.cca2] = px(c.latlng[1], c.latlng[0]); });
const contPays = {}; W.forEach((c) => { const k = cont(c); if (k) contPays[c.cca2] = k; });
const out = '// Produit par outils/carte (Natural Earth 1:110m, domaine public ; world-countries, ODbL) : pays et continents en projection simple, 360 × ' + (LAT0 - LAT1) + '.\n' +
  'const CARTE = ' + JSON.stringify({ h: LAT0 - LAT1, formes, points, pays: contPays }) + ';\n';
require('fs').writeFileSync(process.argv[2] || 'carte.js', out);
console.log(out.length);
