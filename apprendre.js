'use strict';
/* Apprendre : révision espacée, « À revoir », « Je connais », jeu « Place-la sur la frise »,
   « Au même moment », liens entre fiches, image d'une fiche, pictogrammes des rubriques.
   Les états d'apprentissage et les liens sont rangés à part des fiches :
   ils survivent aux mises à jour du catalogue. */

const JOUR = 86400000;
const INTERVALLES = [1, 3, 7, 21, 60]; // jours entre deux révisions réussies
if (!donnees.appr || typeof donnees.appr !== 'object') donnees.appr = {};
if (!Array.isArray(donnees.liens)) donnees.liens = [];

const etatAppr = (id) => donnees.appr[id] || {};
function majAppr(id, champs) {
  donnees.appr[id] = Object.assign({}, donnees.appr[id], champs);
  const e = donnees.appr[id];
  if (!e.r && !e.k) delete donnees.appr[id];
  sauvegarder();
  majPastille();
}
function aReviser() {
  const maintenant = Date.now();
  return donnees.fiches.filter((f) => { const e = etatAppr(f.id); return e.r && (e.p || 0) <= maintenant; });
}
function attenuation(f) {
  return reglages.sansAttenuer || !etatAppr(f.id).k ? 1 : 0.45;
}

// Petit point sur l'icône quand des révisions attendent
function majPastille() {
  const bt = document.getElementById('bt-apprendre');
  if (bt) bt.classList.toggle('pastille-on', aReviser().length > 0);
}

/* ---------- Pictogrammes des rubriques ---------- */

const PICTOS = [
  [/voiture|automobile/i, 'M2.5 11.5V9l1.6-3.2h7.8L13.5 9v2.5M2.5 11.5h11M4.5 13a1 1 0 1 0 0-.01M11.5 13a1 1 0 1 0 0-.01'],
  [/cathédrale|religi/i, 'M8 1.5v3M6.5 3h3M4 14.5V8l4-3.5L12 8v6.5M2 14.5h12M7 14.5v-3a1 1 0 0 1 2 0v3'],
  [/architect|monument|chantier|bâtiment/i, 'M2 14.5h12M3 14.5V7h10v7.5M5.5 14.5V9.5M8 14.5V9.5M10.5 14.5V9.5M2.5 7 8 3l5.5 4'],
  [/peint/i, 'M10.5 2.5 13.5 5.5 7 12H4v-3ZM9 4l3 3M4 12l-1.5 2'],
  [/chant/i, 'M8 2a2.5 2.5 0 0 1 2.5 2.5v3a2.5 2.5 0 0 1-5 0v-3A2.5 2.5 0 0 1 8 2ZM4 7.5a4 4 0 0 0 8 0M8 11.5v3'],
  [/avion/i, 'M8 1.5c.7 0 1.1.8 1.1 1.8v3.4l4.4 2.5v1.4L9.1 9.3v3l1.5 1.1v1.1L8 13.8l-2.6.7v-1.1l1.5-1.1v-3L2.5 10.6V9.2l4.4-2.5V3.3c0-1 .4-1.8 1.1-1.8Z'],
  [/bateau|croisi/i, 'M2 11h12l-1.8 3H3.8ZM3.5 11V8h9v3M5.5 8V5.5h5V8M8 5.5V2.5'],
  [/musici|compos|groupe/i, 'M6 12.5V3.5l7-1.5v9M6 12.5a1.8 1.8 0 1 1-1.8-1.8A1.8 1.8 0 0 1 6 12.5ZM13 11a1.8 1.8 0 1 1-1.8-1.8A1.8 1.8 0 0 1 13 11Z'],
];
const cachePictos = new Map();
function pictoDe(f) {
  if (reglages.sansPictos || !f.r || typeof Path2D === 'undefined') return null;
  if (!cachePictos.has(f.r)) {
    const p = PICTOS.find(([re]) => re.test(f.r));
    cachePictos.set(f.r, p ? new Path2D(p[1]) : null);
  }
  return cachePictos.get(f.r);
}
function dessinerPicto(f, x, base, couleur) {
  const p = pictoDe(f);
  if (!p) return;
  ctx.save();
  ctx.translate(x, base - 11);
  ctx.scale(0.75, 0.75);
  ctx.strokeStyle = couleur; ctx.lineWidth = 1.7; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.stroke(p);
  ctx.restore();
}

/* ---------- Liens entre fiches ---------- */

const TYPES_LIENS = {
  influence: ['a influencé', 'influencé par'],
  maitre: ['maître de', 'élève de'],
  rival: ['rival de', 'rival de'],
  lie: ['lié à', 'lié à'],
};
function liensDe(id) { return donnees.liens.filter((l) => l.a === id || l.b === id); }

// Quand une fiche est choisie, un fil la relie aux fiches liées visibles
function dessinerLiens() {
  if (!vue.choix) return;
  const liens = liensDe(vue.choix);
  if (!liens.length) return;
  const zone = (id) => zonesTouche.find((z) => z.id === id);
  const depart = zone(vue.choix);
  if (!depart) return;
  const cx = (z) => z.x + Math.min(z.w, 60) / 2, cy = (z) => z.y + 13;
  ctx.save();
  ctx.strokeStyle = couleurs.encre; ctx.globalAlpha = 0.6; ctx.lineWidth = 1.5; ctx.setLineDash([5, 4]);
  for (const l of liens) {
    const autre = zone(l.a === vue.choix ? l.b : l.a);
    if (!autre) continue;
    const x0 = cx(depart), y0 = cy(depart), x1 = cx(autre), y1 = cy(autre);
    ctx.beginPath();
    ctx.moveTo(x0, y0);
    ctx.quadraticCurveTo((x0 + x1) / 2 + (y1 - y0) * 0.25, (y0 + y1) / 2 - (x1 - x0) * 0.25, x1, y1);
    ctx.stroke();
  }
  ctx.restore();
}

/* ---------- Images des fiches (gardées dans le téléphone) ---------- */

let baseImages = null;
function ouvrirBaseImages() {
  if (baseImages) return baseImages;
  baseImages = new Promise((ok, ko) => {
    if (!window.indexedDB) { ko(new Error('indisponible')); return; }
    const req = indexedDB.open('frise-images', 1);
    req.onupgradeneeded = () => req.result.createObjectStore('images');
    req.onsuccess = () => ok(req.result);
    req.onerror = () => ko(req.error);
  });
  return baseImages;
}
async function lireImage(id) {
  try {
    const db = await ouvrirBaseImages();
    return await new Promise((ok) => {
      const r = db.transaction('images').objectStore('images').get(id);
      r.onsuccess = () => ok(r.result || null); r.onerror = () => ok(null);
    });
  } catch (err) { return null; }
}
async function ecrireImage(id, valeur) {
  const db = await ouvrirBaseImages();
  await new Promise((ok, ko) => {
    const t = db.transaction('images', 'readwrite');
    if (valeur) t.objectStore('images').put(valeur, id); else t.objectStore('images').delete(id);
    t.oncomplete = ok; t.onerror = () => ko(t.error);
  });
}
async function toutesLesImages() {
  try {
    const db = await ouvrirBaseImages();
    return await new Promise((ok) => {
      const res = {}, t = db.transaction('images').objectStore('images').openCursor();
      t.onsuccess = () => { const c = t.result; if (c) { res[c.key] = c.value; c.continue(); } else ok(res); };
      t.onerror = () => ok(res);
    });
  } catch (err) { return {}; }
}
// Réduit la photo (480 px au plus) pour ne pas remplir le téléphone
function reduireImage(fichier) {
  return new Promise((ok, ko) => {
    const url = URL.createObjectURL(fichier);
    const img = new Image();
    img.onload = () => {
      const k = Math.min(1, 480 / Math.max(img.width, img.height));
      const c = document.createElement('canvas');
      c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
      c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
      URL.revokeObjectURL(url);
      ok(c.toDataURL('image/jpeg', 0.78));
    };
    img.onerror = () => { URL.revokeObjectURL(url); ko(new Error('image')); };
    img.src = url;
  });
}

/* ---------- Ajouts dans la fiche ---------- */

function auMemeMoment(f) {
  const A = f.a, B = f.b != null ? f.b : f.a;
  const marge = Math.max(8, (ANNEE_EN_COURS - A) * 0.02);
  const ecart = (o) => (o.a > B ? o.a - B : o.a < A ? A - o.a : 0);
  return donnees.fiches.filter((o) => o.id !== f.id && !o.p && (o.f !== f.f || o.r !== f.r) && ecart(o) <= marge)
    .sort((p, q) => ecart(p) - ecart(q) || q.i - p.i).slice(0, 4);
}

function blocFicheApprendre(f, partie) {
  const e = etatAppr(f.id);
  if (partie === 'boutons') {
    return '<button class="bascule" id="fa-revoir" aria-pressed="' + !!e.r + '">À revoir</button>' +
      '<button class="bascule" id="fa-connais" aria-pressed="' + !!e.k + '">Je connais</button>' +
      '<label class="bascule">Image<input type="file" id="fa-image" accept="image/*" hidden></label>';
  }
  const memes = auMemeMoment(f);
  const liens = liensDe(f.id);
  return '<div id="fa-photo"></div>' +
    '<p class="petit-titre" data-i="lien">Liens</p><div class="puces">' +
    liens.map((l) => {
      const autre = donnees.fiches.find((x) => x.id === (l.a === f.id ? l.b : l.a));
      if (!autre) return '';
      const libelle = TYPES_LIENS[l.t] ? TYPES_LIENS[l.t][l.a === f.id ? 0 : 1] : 'lié à';
      return '<span class="puce lien"><button data-va="' + autre.id + '"><span>' + libelle + '</span> <b>' + echapper(autre.n) + '</b></button><button class="retirer" data-retirer="' + donnees.liens.indexOf(l) + '" aria-label="Retirer ce lien">×</button></span>';
    }).join('') +
    '<button class="puce ajout" id="fa-lier">Ajouter un lien</button></div>' +
    (memes.length ? '<p class="petit-titre" data-i="horloge">Au même moment</p><div class="puces">' +
      memes.map((o) => '<button class="puce" data-va="' + o.id + '"><span class="pastille-famille" style="background:' + FAM[o.f].couleur + '"></span><b>' + echapper(o.n) + '</b> <span>' + echapper(o.at || formatAn(o.a)) + '</span></button>').join('') + '</div>' : '');
}

function brancherFicheApprendre(f) {
  const revoir = document.getElementById('fa-revoir');
  revoir.onclick = () => {
    const on = !etatAppr(f.id).r;
    majAppr(f.id, on ? { r: true, e: 0, p: Date.now(), k: false } : { r: false });
    ouvrirFiche(f.id);
    message(on ? 'Ajoutée à la révision du jour' : 'Retirée de la révision');
  };
  document.getElementById('fa-connais').onclick = () => {
    const on = !etatAppr(f.id).k;
    majAppr(f.id, on ? { k: true, r: false } : { k: false });
    demanderDessin(); ouvrirFiche(f.id);
  };
  document.getElementById('fa-image').onchange = async (ev) => {
    const fichier = ev.target.files[0];
    if (!fichier) return;
    try { await ecrireImage(f.id, await reduireImage(fichier)); ouvrirFiche(f.id); message('Image ajoutée'); }
    catch (err) { message('Cette image n’a pas pu être enregistrée.'); }
  };
  lireImage(f.id).then((src) => {
    const boite = document.getElementById('fa-photo');
    if (!src || !boite || vue.choix !== f.id) return;
    boite.innerHTML = '<img class="photo-fiche" alt="" src="' + src + '"><button class="lien-discret" id="fa-sans-image">Retirer l’image</button>';
    document.getElementById('fa-sans-image').onclick = async () => { await ecrireImage(f.id, null); ouvrirFiche(f.id); };
  });
  document.getElementById('fa-lier').onclick = () => ouvrirChoixLien(f);
  contenu.querySelectorAll('[data-retirer]').forEach((b) => {
    b.onclick = () => { donnees.liens.splice(+b.dataset.retirer, 1); sauvegarder(); demanderDessin(); ouvrirFiche(f.id); };
  });
  contenu.querySelectorAll('.lien [data-va]').forEach((b) => { b.onclick = () => allerAFiche(b.dataset.va); });
}

function ouvrirChoixLien(f) {
  let type = 'influence';
  ouvrirFeuille('lien',
    '<p class="titre-feuille" data-i="lien">Relier « ' + echapper(f.n) + ' » à…</p>' +
    '<div class="ligne" id="l-type">' + Object.entries(TYPES_LIENS).map(([k, v], i) =>
      '<button class="segment" data-t="' + k + '" aria-pressed="' + (i === 0) + '">' + v[0][0].toUpperCase() + v[0].slice(1) + '</button>').join('') + '</div>' +
    '<input id="l-champ" class="champ-lien" type="search" placeholder="Nom d’une autre fiche" autocomplete="off">' +
    '<div id="l-res" class="liste-choix"></div>' +
    '<div class="actions"><button class="bouton discret" id="l-retour">Retour à la fiche</button></div>');
  contenu.querySelectorAll('[data-t]').forEach((b) => {
    b.onclick = () => { type = b.dataset.t; contenu.querySelectorAll('[data-t]').forEach((x) => x.setAttribute('aria-pressed', String(x === b))); };
  });
  const champL = document.getElementById('l-champ'), res = document.getElementById('l-res');
  champL.oninput = () => {
    const q = normaliser(champL.value.trim());
    if (!q) { res.innerHTML = ''; return; }
    res.innerHTML = donnees.fiches.filter((o) => o.id !== f.id && normaliser(o.n).includes(q)).sort((p, r) => r.i - p.i).slice(0, 6)
      .map((o) => '<button data-cible="' + o.id + '"><span class="pastille-famille" style="background:' + FAM[o.f].couleur + '"></span>' + echapper(o.n) + ' <span class="gris">' + echapper(texteDates(o)) + '</span></button>').join('') || '<p class="aide">Rien trouvé</p>';
    res.querySelectorAll('[data-cible]').forEach((b) => {
      b.onclick = () => {
        donnees.liens.push({ a: f.id, b: b.dataset.cible, t: type });
        sauvegarder(); demanderDessin(); ouvrirFiche(f.id);
        message('Lien ajouté');
      };
    });
  };
  document.getElementById('l-retour').onclick = () => ouvrirFiche(f.id);
  setTimeout(() => champL.focus(), 50);
}

/* ---------- Écran Apprendre ---------- */

function ouvrirApprendre() {
  const dues = aReviser();
  const suivies = Object.values(donnees.appr).filter((e) => e.r).length;
  const connues = Object.values(donnees.appr).filter((e) => e.k).length;
  ouvrirFeuille('apprendre',
    '<p class="titre-feuille" data-i="chapeau">Apprendre</p><div class="bloc-appr">' +
    '<section><p class="petit-titre" data-i="cartes">Révision du jour</p>' +
    '<p class="aide">' + (dues.length ? dues.length + ' fiche' + (dues.length > 1 ? 's' : '') + ' à revoir aujourd’hui.' : (suivies ? 'Rien à revoir aujourd’hui. Revenez demain.' : 'Touchez « À revoir » dans une fiche pour la faire revenir ici à intervalles de plus en plus longs.')) + '</p>' +
    '<button class="bouton plein" id="a-reviser"' + (dues.length ? '' : ' disabled') + '>Réviser' + (dues.length > 10 ? ' 10 fiches' : '') + '</button></section>' +
    '<section><p class="petit-titre" data-i="repere">Place-la sur la frise</p>' +
    '<p class="aide">Une fiche est cachée : glissez la frise pour mettre le repère sur sa date. Série de 5.</p>' +
    '<button class="bouton plein" id="a-jeu">Jouer</button></section>' +
    '<p class="aide">' + suivies + ' fiche' + (suivies > 1 ? 's' : '') + ' en révision, ' + connues + ' connue' + (connues > 1 ? 's' : '') + '.</p>' +
    '</div>');
  document.getElementById('a-reviser').onclick = () => demarrerRevision(dues.slice(0, 10));
  document.getElementById('a-jeu').onclick = demarrerJeu;
}

/* Cartes de révision : se souvenir, puis vérifier */
function demarrerRevision(liste) {
  let i = 0, sues = 0;
  const carte = () => {
    const f = liste[i];
    if (!f) {
      ouvrirFeuille('revision', '<p class="titre-feuille" data-i="coche">Révision terminée</p>' +
        '<p class="texte">' + liste.length + ' carte' + (liste.length > 1 ? 's' : '') + ' revue' + (liste.length > 1 ? 's' : '') + ', ' + sues + ' sue' + (sues > 1 ? 's' : '') + '. Les fiches sues reviendront plus tard, les autres demain.</p>' +
        '<div class="actions"><button class="bouton plein" id="r-fin">Fermer</button></div>');
      document.getElementById('r-fin').onclick = fermerFeuille;
      majPastille();
      return;
    }
    const fam = FAM[f.f];
    const question = f.p ? 'Quand a-t-il ou elle vécu ?' : f.b != null ? 'De quand à quand ?' : 'En quelle année ?';
    ouvrirFeuille('revision',
      '<p class="compteur">' + (i + 1) + ' / ' + liste.length + '</p>' +
      '<div class="famille" style="color:' + fam.couleur + '"><span class="carre" style="background:' + fam.couleur + '"></span>' + echapper(fam.nom) + (f.r ? ' · ' + echapper(f.r) : '') + '</div>' +
      '<h2 class="titre-carte">' + echapper(f.n) + '</h2>' +
      '<p class="question">' + question + '</p>' +
      '<div id="r-reponse" hidden><p class="reponse">' + echapper(texteDates(f)) + '</p>' +
      '<p class="aide">' + echapper(epoqueDe(f.a)) + '</p>' +
      (f.t ? '<p class="texte">' + echapper(f.t) + '</p>' : '') + '</div>' +
      '<div class="actions" id="r-actions"><button class="bouton plein" id="r-voir">Voir la réponse</button></div>');
    document.getElementById('r-voir').onclick = () => {
      document.getElementById('r-reponse').hidden = false;
      document.getElementById('r-actions').innerHTML =
        '<button class="bouton plein" id="r-oui">Je savais</button><button class="bouton discret" id="r-non">À revoir encore</button>';
      document.getElementById('r-oui').onclick = () => { reussite(f, true); sues++; i++; carte(); };
      document.getElementById('r-non').onclick = () => { reussite(f, false); i++; carte(); };
    };
  };
  carte();
}

// Fait avancer une fiche dans ses révisions ; 5 réussites de suite : elle devient « connue »
function reussite(f, ok) {
  const e = etatAppr(f.id);
  if (!e.r) return;
  if (ok) {
    const etape = (e.e || 0) + 1;
    if (etape >= INTERVALLES.length) majAppr(f.id, { r: false, k: true, e: etape });
    else majAppr(f.id, { e: etape, p: Date.now() + INTERVALLES[etape - 1] * JOUR });
  } else majAppr(f.id, { e: 0, p: Date.now() + JOUR });
}

/* ---------- Jeu « Place-la sur la frise » ---------- */

const boiteQuiz = document.getElementById('quiz');

// Pendant une question, un appui sur la frise ou sur les années pose le repère à cet endroit
function appuiJeu(x, y) {
  if (!quiz || quiz.reponse || quiz.fini) return false;
  const axe = VERTICAL ? y : x;
  quiz.pos = Math.min(ANNEE_EN_COURS + 0.99, anA(axe));
  demanderDessin();
  return true;
}

function demarrerJeu() {
  const masquees = new Set(reglages.masquees);
  const pool = donnees.fiches.filter((f) => !masquees.has(f.f) && !(f.p && reglages.sansPersonnages) && f.a > -5000 && f.a < ANNEE_EN_COURS);
  const prioritaires = pool.filter((f) => etatAppr(f.id).r);
  const autres = pool.filter((f) => !etatAppr(f.id).r && f.i >= 3);
  const melanger = (t) => t.map((v) => [Math.random(), v]).sort((p, q) => p[0] - q[0]).map((v) => v[1]);
  const liste = melanger(prioritaires).slice(0, 3).concat(melanger(autres)).slice(0, 5);
  if (!liste.length) { message('Pas assez de fiches pour jouer'); return; }
  quiz = { liste: melanger(liste), i: 0, ecarts: [], bien: 0, cible: null, reponse: false };
  fermerFeuille();
  basculerRecherche(false);
  questionJeu();
}

function toleranceJeu(f) { return Math.max(3, Math.round((ANNEE_EN_COURS - f.a) * 0.04)); }

function questionJeu() {
  const f = quiz.liste[quiz.i];
  quiz.cible = f.id; quiz.reponse = false;
  vue.choix = null; vue.couloir = false;
  vue.s = Math.max(vue.s, 300);
  borner();
  // Le repère part du milieu de l'écran ; un appui sur la frise le déplace à cet endroit
  quiz.pos = anA(centreAxe());
  const question = f.p ? 'Quand est né(e)' : f.b != null ? 'Quand commence' : 'Quand a eu lieu';
  boiteQuiz.innerHTML =
    '<p class="compteur">' + (quiz.i + 1) + ' / ' + quiz.liste.length + '</p>' +
    '<p class="q">' + question + ' <b>' + echapper(f.n) + '</b> ?</p>' +
    '<p class="aide">Touchez la frise à l’endroit de la date. Glissez ou pincez pour vous déplacer.</p>' +
    '<div class="ligne"><button class="bouton plein" id="q-ici">C’est ici</button><button class="bouton discret" id="q-stop">Arrêter</button></div>';
  boiteQuiz.hidden = false;
  document.getElementById('q-ici').onclick = validerJeu;
  document.getElementById('q-stop').onclick = arreterJeu;
  demanderDessin();
}

function validerJeu() {
  const f = quiz.liste[quiz.i];
  const choisi = quiz.pos != null ? quiz.pos : anA(centreAxe());
  const ecart = Math.round(Math.abs(choisi - f.a));
  const tol = toleranceJeu(f);
  const verdict = ecart <= tol ? 'Bien placée' : ecart <= tol * 3 ? 'Pas loin' : 'À revoir';
  quiz.ecarts.push(ecart);
  if (ecart <= tol) quiz.bien++;
  if (etatAppr(f.id).r) reussite(f, ecart <= tol);
  quiz.cible = null; quiz.reponse = true; quiz.choisi = choisi;
  vue.choix = f.id;
  vue.c = (choisi + f.a) / 2;
  vue.s = Math.max(vue.s, Math.abs(choisi - f.a) * 1.6);
  borner();
  centrerSur(f, false);
  vue.c = (choisi + f.a) / 2; borner();
  boiteQuiz.innerHTML =
    '<p class="compteur">' + (quiz.i + 1) + ' / ' + quiz.liste.length + '</p>' +
    '<p class="q"><b>' + verdict + '</b> · ' + (ecart === 0 ? 'pile sur la date' : ecart + ' an' + (ecart > 1 ? 's' : '') + ' d’écart') + '</p>' +
    '<p class="aide">' + echapper(f.n) + ' : ' + echapper(texteDates(f)) + ' (' + echapper(epoqueDe(f.a)) + ')</p>' +
    '<div class="ligne"><button class="bouton plein" id="q-suite">' + (quiz.i + 1 < quiz.liste.length ? 'Suivante' : 'Résultat') + '</button>' +
    (etatAppr(f.id).r ? '' : '<button class="bouton discret" id="q-revoir">À revoir</button>') + '</div>';
  document.getElementById('q-suite').onclick = () => { quiz.i++; quiz.i < quiz.liste.length ? questionJeu() : finJeu(); };
  const rv = document.getElementById('q-revoir');
  if (rv) rv.onclick = () => { majAppr(f.id, { r: true, e: 0, p: Date.now() + JOUR, k: false }); rv.remove(); message('Ajoutée à la révision'); };
  demanderDessin();
}

function finJeu() {
  const moyenne = Math.round(quiz.ecarts.reduce((s, e) => s + e, 0) / quiz.ecarts.length);
  boiteQuiz.innerHTML =
    '<p class="q"><b>' + quiz.bien + ' sur ' + quiz.liste.length + '</b> bien placées</p>' +
    '<p class="aide">Écart moyen : ' + moyenne + ' an' + (moyenne > 1 ? 's' : '') + '.</p>' +
    '<div class="ligne"><button class="bouton plein" id="q-encore">Rejouer</button><button class="bouton discret" id="q-stop">Fermer</button></div>';
  document.getElementById('q-encore').onclick = demarrerJeu;
  document.getElementById('q-stop').onclick = arreterJeu;
  quiz.reponse = false; quiz.fini = true;
  demanderDessin();
}

function arreterJeu() {
  quiz = null;
  boiteQuiz.hidden = true;
  demanderDessin();
  synchroRetour();
}

// Repère du jeu : une ligne au milieu de l'axe du temps, avec l'année visée
function dessinerRepereQuiz() {
  if (!quiz || quiz.fini) return;
  const an = quiz.reponse ? quiz.choisi : (quiz.pos != null ? quiz.pos : anA(centreAxe()));
  const p = X(an);
  const txt = formatAn(Math.round(an));
  ctx.save();
  ctx.fillStyle = couleurs.encre;
  ctx.globalAlpha = quiz.reponse ? 0.45 : 0.9;
  ctx.font = police(800, 12);
  const w = largeurTexte(txt, police(800, 12)) + 14;
  if (VERTICAL) {
    ctx.fillRect(RUBAN, Math.round(p) - 1, W - RUBAN, 2);
    rectArrondi(W - w - 8, p - 11, w, 22, 11);
    ctx.fillStyle = couleurs.fond; ctx.fillText(txt, W - w - 1, p + 4);
  } else {
    const bas = H - BANDE - BAS;
    ctx.fillRect(Math.round(p) - 1, HAUT_VIE, 2, bas - HAUT_VIE);
    rectArrondi(p - w / 2, bas - 30, w, 22, 11);
    ctx.fillStyle = couleurs.fond; ctx.fillText(txt, p - w / 2 + 7, bas - 15);
  }
  ctx.restore();
}

/* ---------- Démarrage ---------- */

document.getElementById('bt-apprendre').onclick = () => {
  basculerRecherche(false);
  feuilleType === 'apprendre' ? fermerFeuille() : ouvrirApprendre();
};
majPastille();
demanderDessin();
