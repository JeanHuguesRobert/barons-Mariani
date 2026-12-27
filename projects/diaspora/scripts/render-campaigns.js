import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
const file = name => fileURLToPath(new URL('../'+name, import.meta.url));
const registry = JSON.parse(readFileSync(file('data/campaigns.json'), 'utf8'));
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const uuid = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
if (registry.schema !== 'diaspora.campaigns/v1' || registry.service_base !== 'https://services.acorsica.org/3code') throw Error('Invalid campaign registry');
const seen = new Set();
const unique = id => { if (!uuid.test(id) || seen.has(id)) throw Error('Invalid or duplicate service ID'); seen.add(id); };
for (const c of registry.campaigns) {
  unique(c.service_id);
  if (!['Annuaire','Rayonnement'].includes(c.branch) || !/^[a-z0-9-]+$/.test(c.slug)) throw Error('Invalid campaign');
  for (const m of c.missions) unique(m.service_id);
}
const section = (branch, id) => `<section id="${id}"><h2>${esc(branch)}</h2>${registry.campaigns.filter(c=>c.branch===branch).map(c=>{
  const url=registry.service_base+'/campaign/'+c.service_id;
  return `<article class="card" id="${esc(c.slug)}"><p class="muted">${esc(c.id)}</p><h3>${esc(c.title)}</h3><p>${esc(c.goal)}</p><p>${esc(c.description)}</p><p><a href="${esc(url)}">Ouvrir cette campagne dans le service contributif</a></p><h4>Choisir une mission</h4>${c.missions.map(m=>`<div class="result"><h4>${esc(m.title)}</h4><p>${esc(m.description)}</p><p><a class="button" href="${esc(url+'?mission_id='+m.service_id)}">Créer un exemplaire pour cette mission</a></p></div>`).join('\n')}</article>`;
}).join('\n')}</section>`;
const html=`<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Participer — DIASPORA</title><link rel="stylesheet" href="styles.css"></head>
<body data-page="campaigns"><a class="skip" href="#contenu">Aller au contenu</a><header class="site-header"><p class="mark"><a href="index.html">DIASPORA</a></p><nav aria-label="Sections"><a href="index.html">Accueil</a><a href="book.html">Livre</a><a href="magazine.html">Magazine</a><a href="directory.html">Annuaire</a><a href="campaigns.html" aria-current="page">Participer · Rayonnement</a><a href="map.html">Carte</a><a href="match.html">Correspondance</a><a href="guide.html">Guide</a><a href="contribute.html">Contribuer</a><a href="privacy.html">Confidentialité</a></nav></header>
<main id="contenu"><h1>Choisir une mission</h1><p class="lede">Les Corses dans le monde. La Corse dans le monde.</p><p>Une mission est une invitation libre. Choisissez une action : le service contributif permet de créer un exemplaire adressable, de préparer son tract et son QR, de le transmettre et de proposer un résultat.</p><p><a href="#annuaire">Annuaire</a> · <a href="#rayonnement">Rayonnement</a> · <a href="https://services.acorsica.org/3code#retrouver">J’ai reçu une Bouteille à la Mer</a> · <a href="../annexes/rayonnement.md">Dossier et sources</a></p><p class="muted">Liaisons documentées au ${esc(registry.updated_at)} : ${registry.campaigns.length} campagnes, ${registry.campaigns.reduce((n,c)=>n+c.missions.length,0)} missions. État de participation à consulter dans le service ; aucun accomplissement présumé.</p>${section('Annuaire','annuaire')}${section('Rayonnement','rayonnement')}<p><a href="https://1755.acorsica.org/">Livre Vivant 1755</a> · <a href="https://services.acorsica.org/3code/guide">Guide des Bouteilles à la Mer</a></p></main><footer class="site-footer"><p>C.O.R.S.I.C.A. · Corpus vivant · <a href="../data/campaigns.json">Liaisons canoniques</a></p></footer><script type="module" src="app.js"></script></body></html>\n`;
if (process.argv.includes('--check')) {
  if (readFileSync(file('web/campaigns.html'), 'utf8') !== html) throw Error('Campaign projection out of date');
  console.log('ok campaign projection: '+registry.campaigns.length+' campaigns, '+(seen.size-registry.campaigns.length)+' missions');
} else writeFileSync(file('web/campaigns.html'),html);
