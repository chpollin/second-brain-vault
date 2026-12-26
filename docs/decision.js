// One curated argument, grounded in build-time-verified passages from the synthetic example.
const root = document.querySelector('#argument');
const LANG_KEY = 'second-brain-vault-lang';
const THEME_KEY = 'second-brain-vault-theme';
function stored(key) {
  try { return localStorage.getItem(key); } catch { return null; }
}
function store(key, value) {
  try { localStorage.setItem(key, value); } catch {}
}
// The page is authored in English; ?lang=de or a stored language swaps the authored strings. Source passages stay English.
const askedLang = new URLSearchParams(location.search).get('lang');
const lang = askedLang === 'de' || askedLang === 'en' ? askedLang : stored(LANG_KEY) === 'de' ? 'de' : 'en';
const de = lang === 'de';
const DE = {
  skip:'Zur Entscheidung', 'nav.method':'Methode', title:'Warum TIFF?', subtitle:'Bildformat-Entscheidung im Fotoarchiv',
  argument:'Gründe, Entscheidung, Ableitung und Geltungsgrenze', grounds:'Gründe', information:'Information erhalten', format:'Offen dokumentiert',
  scanner:'Scanner liefert TIFF', ground:'begründen', master:'Archivmaster', 'master.do':'unverändert bewahren', copy:'Nutzungskopie',
  'copy.do':'ansehen und teilen', alternative:'Nur JPEG behalten', rejected:'verworfen', scope:'Geltungsbereich', photo:'Gilt für Fotos',
  audio:'Audio braucht eine eigene Entscheidung', note:'Synthetisches Beispiel. Beleg durch Auswahl öffnen. Originalpassagen auf Englisch.',
  derive:'ableiten', error:'Die Belege konnten nicht geladen werden.', 'error.link':'Entscheidungsnotiz öffnen', imprint:'Impressum:'
};
const t = de ? {derive:'ableiten', evidence:'Originalbeleg', line:'Original, Zeile'} : {derive:'derive', evidence:'Original evidence', line:'Original, line'};
document.documentElement.lang = lang;
document.querySelectorAll('[data-href]').forEach(node => { node.href = node.dataset.href + '?lang=' + lang; });
if (de) {
  document.title = 'Warum TIFF? Second Brain Vault';
  document.querySelectorAll('[data-t]').forEach(node => { node.textContent = DE[node.dataset.t]; });
  document.querySelectorAll('[data-t-label]').forEach(node => node.setAttribute('aria-label', DE[node.dataset.tLabel]));
}
const other = de ? 'en' : 'de';
const langLink = document.getElementById('lang-switch');
if (langLink) {
  const url = new URL(location.href);
  url.searchParams.set('lang', other);
  langLink.href = url.search + url.hash;
  langLink.hreflang = other;
  langLink.lang = other;
  langLink.textContent = other.toUpperCase();
  langLink.setAttribute('aria-label', other === 'de' ? 'Seite auf Deutsch anzeigen' : 'Show this page in English');
  langLink.hidden = false;
  langLink.addEventListener('click', () => store(LANG_KEY, other));
}
const toggle = document.getElementById('theme-toggle');
if (toggle) {
  const docRoot = document.documentElement;
  const labelToggle = () => {
    const dark = docRoot.getAttribute('data-theme') === 'dark';
    const words = de ? ['Zum hellen Farbschema wechseln', 'Zum dunklen Farbschema wechseln'] : ['Switch to the light theme', 'Switch to the dark theme'];
    const text = dark ? words[0] : words[1];
    toggle.querySelector('.visually-hidden').textContent = text;
    toggle.title = text;
  };
  toggle.hidden = false;
  labelToggle();
  toggle.addEventListener('click', () => {
    const next = docRoot.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    docRoot.setAttribute('data-theme', next);
    store(THEME_KEY, next);
    labelToggle();
  });
}
let evidenceMap = {};
let active = '';
let ready = false;
const svgNS = 'http://www.w3.org/2000/svg';
/** Align connecting lines to the actual rendered button boundaries after evidence reflow. */
function draw() {
  const svg = document.querySelector('#connections');
  svg.replaceChildren();
  document.querySelector('.copy-label').textContent = root.clientWidth < 768 ? t.derive + ' ↓' : t.derive;
  const frame = root.getBoundingClientRect();
  svg.setAttribute('viewBox', `0 0 ${frame.width} ${frame.height}`);
  const defs = document.createElementNS(svgNS, 'defs');
  const marker = document.createElementNS(svgNS, 'marker');
  for (const [key, value] of Object.entries({id:'decision-arrow', viewBox:'0 0 10 10', refX:'9', refY:'5', markerWidth:'6', markerHeight:'6', orient:'auto'})) marker.setAttribute(key, value);
  const tip = document.createElementNS(svgNS, 'path'); tip.setAttribute('d', 'M0 0 L10 5 L0 10z'); marker.append(tip); defs.append(marker); svg.append(defs);
  for (const [from, to] of [['information', 'master'], ['format', 'master'], ['scanner', 'master'], ['master', 'copy']]) {
    const a = root.querySelector(`[data-key="${from}"] button`).getBoundingClientRect();
    const b = root.querySelector(`[data-key="${to}"] button`).getBoundingClientRect();
    const x1 = a.right - frame.left, y1 = a.top + a.height / 2 - frame.top;
    const x2 = b.left - frame.left, y2 = b.top + b.height / 2 - frame.top;
    const path = document.createElementNS(svgNS, 'path');
    path.setAttribute('d', `M${x1} ${y1} C${(x1 + x2) / 2} ${y1},${(x1 + x2) / 2} ${y2},${x2} ${y2}`);
    path.setAttribute('marker-end', 'url(#decision-arrow)'); svg.append(path);
  }
}
/** Show exactly one build-time-verified original passage at its selected object. */
function render(key) {
  root.querySelectorAll('.evidence').forEach(node => node.remove());
  root.querySelectorAll('button').forEach(button => { button.setAttribute('aria-expanded', 'false'); button.removeAttribute('aria-controls'); });
  active = Object.hasOwn(evidenceMap, key) ? key : '';
  if (active && ready) {
    const item = evidenceMap[active];
    const object = root.querySelector(`[data-key="${active}"]`);
    const evidence = document.createElement('div'); evidence.className = 'evidence'; evidence.id = 'selected-evidence'; evidence.setAttribute('role', 'region'); evidence.setAttribute('aria-label', t.evidence);
    const quote = document.createElement('blockquote'); quote.lang = 'en'; quote.textContent = item.quote;
    const link = document.createElement('a'); link.href = item.url; link.textContent = item.title;
    const line = document.createElement('span'); line.className = 'line-label'; line.textContent = `${t.line} ${item.line}`;
    evidence.append(quote, link, line); object.append(evidence);
    const button = object.querySelector('button'); button.setAttribute('aria-expanded', 'true'); button.setAttribute('aria-controls', 'selected-evidence');
  }
  requestAnimationFrame(draw);
  if (langLink) {
    const u = new URL(location.href);
    u.searchParams.set('lang', other);
    langLink.href = u.search + u.hash;
  }
}
function select(key) { if (ready) location.hash = active === key ? '' : key; }
for (const button of root.querySelectorAll('button')) {
  const key = button.closest('[data-key]').dataset.key;
  button.addEventListener('click', () => select(key));
}
root.addEventListener('keydown', event => {
  if (event.key === 'Escape' && active) {
    event.preventDefault(); const button = root.querySelector(`[data-key="${active}"] button`);
    history.replaceState(null, '', location.pathname + location.search); render(''); button.focus();
  }
});
window.addEventListener('hashchange', () => render(decodeURIComponent(location.hash.slice(1))));
new ResizeObserver(draw).observe(root);
try {
  const response = await fetch('explorer.json'); if (!response.ok) throw new Error('data');
  const data = await response.json();
  if (data.schemaVersion !== 2 || !data.evidence) throw new Error('schema');
  evidenceMap = data.evidence;
  ready = true;
  render(decodeURIComponent(location.hash.slice(1)));
} catch {
  document.querySelector('#load-error').hidden = false;
  root.querySelectorAll('button').forEach(button => { button.disabled = true; });
}
