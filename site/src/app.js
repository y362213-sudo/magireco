/* 魔紀考據錄 — single-page app. Vanilla JS, hash routing (#name only), lazy JSON shards, instant 繁/简 switching. */
(() => {
'use strict';

// ---------- tiny utils ----------
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const h = (tag, attrs = {}, html = '') => { const el = document.createElement(tag); for (const k in attrs) { if (attrs[k] != null) el.setAttribute(k, attrs[k]); } if (html) el.innerHTML = html; return el; };
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const store = {
  get(k, d) { try { const v = localStorage.getItem('mjk:' + k); return v == null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem('mjk:' + k, JSON.stringify(v)); } catch { /* storage unavailable */ } }
};
const idle = window.requestIdleCallback || ((f) => setTimeout(f, 200));
const isFine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
const ICON = {
  search: '<svg class="i" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2"/></svg>',
  home: '<svg class="i" viewBox="0 0 24 24"><path d="M4 10.5 12 4l8 6.5V20h-5.5v-5.5h-5V20H4z"/></svg>',
  people: '<svg class="i" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.2"/><path d="M3 19c.6-3.3 3-5 6-5s5.4 1.7 6 5"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14c2.6.1 4.4 1.6 5 4.5"/></svg>',
  time: '<svg class="i" viewBox="0 0 24 24"><path d="M12 3v18"/><circle cx="12" cy="7" r="2"/><circle cx="12" cy="17" r="2"/><path d="M14 7h6M4 17h6"/></svg>',
  gem: '<svg class="i" viewBox="0 0 24 24"><path d="M12 3 20 10l-8 11-8-11z"/><path d="M4 10h16"/></svg>',
  more: '<svg class="i" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
  sun: '<svg class="i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.2 5.2l1.4 1.4M17.4 17.4l1.4 1.4M5.2 18.8l1.4-1.4M17.4 6.6l1.4-1.4"/></svg>',
  moon: '<svg class="i" viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg>',
  up: '<svg class="i" viewBox="0 0 24 24"><path d="m6 14 6-6 6 6"/></svg>',
  link: '<svg class="i" viewBox="0 0 24 24"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>',
  dice: '<svg class="i" viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="3"/><circle cx="9" cy="9" r="1"/><circle cx="15" cy="15" r="1"/><circle cx="15" cy="9" r="1"/><circle cx="9" cy="15" r="1"/></svg>'
};

// ---------- state ----------
const S = {
  lang: store.get('lang', null) || (/^zh-(cn|sg|hans)/i.test(navigator.language || '') ? 'hans' : 'hant'),
  cache: { hant: {}, hans: {} },
  meta: null, ents: new Map(), route: null, scrollMem: new Map(), lastHash: null,
};
document.documentElement.lang = S.lang === 'hans' ? 'zh-Hans' : 'zh-Hant';

// UI strings (both scripts; content data carries its own)
const T = {
  hant: { site: '魔紀考據錄', sub: '魔法紀錄 劇情設定考據百科', search: '搜尋角色、設定、事件…', home: '首頁', chars: '角色', timeline: '時間線', world: '世界觀', systems: '能力體系', magic: '固有魔法', power: '最強論', potential: '未現之形', stories: '劇情索引', glossary: '辭典', graph: '關係圖', more: '更多', about: '關於本站', all: '全部', open: '前往頁面', src: '出處', none: '找不到符合的結果', copy: '已複製連結', back: '上一頁', next: '下一頁', toc: '本頁目錄', rel: '人際關係', fulltext: '全文', names: '名稱', loading: '載入中…', random: '隨機一條', related: '相關條目', mentions: '在其他條目中被提及', ego: '關係網', theme: '切換深淺色', lang: '切換為简体', filterChars: '輸入名字、地區或勢力篩選', resultsFor: '的全文搜尋結果', moreRes: '按 Enter 看全部全文結果', tip: '提示：按 / 或 Ctrl K 隨時搜尋', cat: '分類', who: '角色', wish: '願望', mg: '固有魔法', type: '類型', jump: '跳到', era: '時代', allEra: '全部時代', filterTl: '篩選角色或關鍵字', events: '事件', copyLink: '複製本段連結', apps: '出場劇情', sel: '選擇', openK: '開啟', modeK: '名稱／全文' },
  hans: { site: '魔纪考据录', sub: '魔法纪录 剧情设定考据百科', search: '搜索角色、设定、事件…', home: '首页', chars: '角色', timeline: '时间线', world: '世界观', systems: '能力体系', magic: '固有魔法', power: '最强论', potential: '未现之形', stories: '剧情索引', glossary: '辞典', graph: '关系图', more: '更多', about: '关于本站', all: '全部', open: '前往页面', src: '出处', none: '找不到符合的结果', copy: '已复制链接', back: '上一页', next: '下一页', toc: '本页目录', rel: '人际关系', fulltext: '全文', names: '名称', loading: '载入中…', random: '随机一条', related: '相关条目', mentions: '在其他条目中被提及', ego: '关系网', theme: '切换深浅色', lang: '切換為繁體', filterChars: '输入名字、地区或势力筛选', resultsFor: '的全文搜索结果', moreRes: '按 Enter 看全部全文结果', tip: '提示：按 / 或 Ctrl K 随时搜索', cat: '分类', who: '角色', wish: '愿望', mg: '固有魔法', type: '类型', jump: '跳到', era: '时代', allEra: '全部时代', filterTl: '筛选角色或关键字', events: '事件', copyLink: '复制本段链接', apps: '出场剧情', sel: '选择', openK: '打开', modeK: '名称／全文' }
};
const t = (k) => (T[S.lang][k] ?? k);

// ---------- data loading ----------
const BASE = 'data/';
function load(name, lang = S.lang) {
  const c = S.cache[lang];
  if (!c[name]) {
    c[name] = fetch(`${BASE}${lang}/${name}.json`).then(r => { if (!r.ok) throw new Error(`${name} ${r.status}`); return r.json(); })
      .catch(err => { delete c[name]; throw err; });
  }
  return c[name];
}
async function loadMeta(lang = S.lang) {
  const m = await load('meta', lang);
  if (lang === S.lang) {
    S.meta = m; S.ents = new Map();
    for (const e of m.ents) S.ents.set(e[0], { id: e[0], n: e[1], j: e[2], a: e[3], k: e[4], g: e[5], s: e[6], c: e[7], f: e[8] });
  }
  return m;
}
const shardOf = (id) => S.meta.shard[id];
const ent = (id) => S.ents.get(id);

// ---------- shell ----------
const NAV = ['chars', 'timeline', 'world', 'systems', 'magic', 'power', 'potential', 'stories', 'glossary', 'graph'];
function shell() {
  const bar = h('header', { class: 'bar' });
  bar.innerHTML = `<div class="bar-in">
    <a class="brand" href="#" aria-label="${esc(t('site'))}"><span class="brand-gem"></span><span data-t="site">${esc(t('site'))}</span></a>
    <nav class="nav" aria-label="主要">${NAV.map(k => `<a href="#${k}" data-nav="${k}" data-t="${k}">${esc(t(k))}</a>`).join('')}</nav>
    <div class="bar-tools">
      <button class="search-btn" id="btn-search" type="button" aria-label="${esc(t('search'))}">${ICON.search}<span class="lbl" data-t="search">${esc(t('search'))}</span><kbd>/</kbd></button>
      <button class="icon-btn lang-btn" id="btn-lang" type="button" title="${esc(t('lang'))}"></button>
      <button class="icon-btn" id="btn-theme" type="button" title="${esc(t('theme'))}"></button>
    </div></div>`;
  document.body.prepend(bar);
  const tabs = h('nav', { class: 'tabs', 'aria-label': '分頁' });
  tabs.innerHTML = `<a href="#" data-nav="home">${ICON.home}<span data-t="home">${esc(t('home'))}</span></a>
    <a href="#chars" data-nav="chars">${ICON.people}<span data-t="chars">${esc(t('chars'))}</span></a>
    <a href="#timeline" data-nav="timeline">${ICON.time}<span data-t="timeline">${esc(t('timeline'))}</span></a>
    <a href="#systems" data-nav="systems">${ICON.gem}<span data-t="systems">${esc(t('systems'))}</span></a>
    <a href="#more" data-nav="more">${ICON.more}<span data-t="more">${esc(t('more'))}</span></a>`;
  document.body.append(tabs);
  const top = h('button', { class: 'totop', type: 'button', 'aria-label': 'top' }, ICON.up);
  top.onclick = () => window.scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  document.body.append(top);
  addEventListener('scroll', () => top.classList.toggle('on', scrollY > 900), { passive: true });
  $('#btn-search').onclick = () => openPalette();
  $('#btn-lang').onclick = () => switchLang();
  $('#btn-theme').onclick = () => cycleTheme();
  paintTools();
}
function paintTools() {
  $('#btn-lang').innerHTML = S.lang === 'hant' ? '<b>繁</b><span>/简</span>' : '<span>繁/</span><b>简</b>';
  $('#btn-lang').title = t('lang');
  const th = document.documentElement.dataset.theme;
  const dark = th ? th === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
  $('#btn-theme').innerHTML = dark ? ICON.sun : ICON.moon;
  $$('[data-t]').forEach(el => { el.textContent = t(el.dataset.t); });
  document.title = S.route && S.route.title ? `${S.route.title} · ${t('site')}` : t('site');
}
function cycleTheme() {
  const root = document.documentElement;
  const sysDark = matchMedia('(prefers-color-scheme: dark)').matches;
  const cur = root.dataset.theme || (sysDark ? 'dark' : 'light');
  const next = cur === 'dark' ? 'light' : 'dark';
  root.dataset.theme = next; store.set('theme', next); paintTools();
}
{ const th = store.get('theme', null); if (th) document.documentElement.dataset.theme = th; }

// ---------- language switch (keeps reading position) ----------
async function switchLang() {
  const to = S.lang === 'hant' ? 'hans' : 'hant';
  // find an anchor element near the top of the viewport to keep position
  let anchor = null, offset = 0;
  const cands = $$('main [id], main .ev, main .cc, main p, main li').slice(0, 4000);
  for (const el of cands) { const r = el.getBoundingClientRect(); if (r.bottom > 80) { anchor = el; offset = r.top; break; } }
  const path = anchor ? domPath(anchor) : null;
  try { await loadMeta(to); } catch (e) { toast('載入失敗，請檢查網路'); return; }
  S.lang = to; store.set('lang', to);
  document.documentElement.lang = to === 'hans' ? 'zh-Hans' : 'zh-Hant';
  await loadMeta(to);
  paintTools();
  await render(true);
  if (path) { const el = fromPath(path); if (el) window.scrollTo(0, scrollY + el.getBoundingClientRect().top - offset); }
}
function domPath(el) { const p = []; const root = $('main'); while (el && el !== root) { const par = el.parentElement; if (!par) break; p.unshift(Array.prototype.indexOf.call(par.children, el)); el = par; } return p; }
function fromPath(p) { let el = $('main'); for (const i of p) { if (!el || !el.children[i]) return el; el = el.children[i]; } return el; }

// ---------- router ----------
function parseHash() {
  const raw = decodeURIComponent((location.hash || '').slice(1));
  if (!raw) return { v: 'home' };
  if (/^c\d+(-|$)/.test(raw)) { const [id, ...rest] = raw.split('-'); return { v: 'ent', id, sec: rest.join('-') || null }; }
  const m = raw.match(/^([a-z]+)(?:-(.+))?$/i);
  if (!m) return { v: 'home' };
  const head = m[1];
  if (head === 'e' && m[2]) { const [slug, ...rest] = m[2].split('--'); return { v: 'ent', id: 'e-' + slug, sec: rest.join('--') || null }; }
  if (head === 'a' && m[2]) { const [slug, ...rest] = m[2].split('--'); return { v: 'article', id: slug, sec: rest.join('--') || null }; }
  if (head === 's' && m[2]) return { v: 'story', id: m[2] };
  if (head === 'q' && m[2]) return { v: 'search', q: m[2] };
  if (head === 'era' && m[2]) return { v: 'timeline', era: m[2] };
  return { v: head, sub: m[2] || null };
}
let renderSeq = 0;
async function render(keepScroll = false) {
  const seq = ++renderSeq;
  const r = parseHash();
  S.route = r;
  const main = $('main');
  closePop();
  $$('[data-nav]').forEach(a => a.toggleAttribute('aria-current', a.dataset.nav === navKey(r)));
  if (!keepScroll) main.innerHTML = '<div class="read"><div class="skeleton" style="width:40%;height:2rem"></div><div class="skeleton"></div><div class="skeleton" style="width:85%"></div></div>';
  try {
    const view = VIEWS[r.v] || VIEWS.notfound;
    const node = await view(r);
    if (seq !== renderSeq) return;
    main.innerHTML = '';
    main.append(node);
    if (!keepScroll) node.classList.add('fade-in');
    enhance(main);
    paintTools();
    afterRender?.();
  } catch (err) {
    console.error(err);
    if (seq !== renderSeq) return;
    main.innerHTML = `<div class="read empty"><p>載入失敗：${esc(err.message)}</p><p><button class="chip" onclick="location.reload()">重新整理</button></p></div>`;
  }
}
let afterRender = null;
function navKey(r) {
  if (r.v === 'ent') { const e = ent(r.id); return e && (e.k === 'character' || e.k === 'npc') ? 'chars' : 'glossary'; }
  if (r.v === 'article') { const a = S.meta.arts[r.id]; return a ? a.cat : 'world'; }
  if (r.v === 'story') return 'stories';
  return r.v;
}
function onHash() {
  const prev = S.lastHash;
  if (prev != null) S.scrollMem.set(prev, scrollY);
  const cur = location.hash;
  S.lastHash = cur;
  const r = parseHash();
  const restore = S.scrollMem.get(cur);
  afterRender = () => {
    if (r.sec) { const el = document.getElementById('sec-' + r.sec); if (el) { el.scrollIntoView(); return; } }
    if (r.v === 'timeline' && r.era) { const el = document.getElementById('era-' + r.era); if (el) { el.scrollIntoView(); return; } }
    window.scrollTo(0, restore ?? 0);
  };
  // same page, only section changed → no re-render
  if (prev && S.route && r.v === 'ent' && S.route.v === 'ent' && r.id === S.route.id && r.sec) { S.route = r; afterRender(); return; }
  render();
}

// ---------- shared renderers ----------
function gemStyle(c) { return c ? `style="--g:${esc(c)}"` : ''; }
function entLink(id, label) {
  const e = ent(id);
  if (!e) return `<span>${esc(label || id)}</span>`;
  return `<a class="e k-${e.k}" href="#${esc(id)}" data-e="${esc(id)}" ${gemStyle(e.c)}>${esc(label || e.n)}</a>`;
}
function crumbs(list) { return `<nav class="crumbs">${list.map((x, i) => (i ? '<span>›</span>' : '') + (x[1] ? `<a href="${x[1]}">${esc(x[0])}</a>` : `<span>${esc(x[0])}</span>`)).join('')}</nav>`; }
function tocHTML(secs, baseHash) {
  return `<div class="toc"><div class="t">${esc(t('toc'))}</div>${secs.map(s => `<a href="#${baseHash}${s.id}" data-sec="${esc(s.id)}" class="${s.lv === 3 ? 'sub' : ''}">${esc(s.t)}</a>`).join('')}</div>`;
}
function mobileToc(secs, baseHash) {
  return `<div class="mobile-toc"><div class="chips">${secs.filter(s => s.lv !== 3).map(s => `<a class="chip" href="#${baseHash}${s.id}" data-sec="${esc(s.id)}">${esc(s.t)}</a>`).join('')}</div></div>`;
}
function sectionsHTML(secs) {
  return secs.map(s => `<section class="prose" ${s.lv === 3 ? '' : ''}><h${s.lv || 2} id="sec-${esc(s.id)}">${esc(s.t)}</h${s.lv || 2}>${s.h || ''}</section>`).join('');
}
function scrollSpy(root) {
  const links = $$('.toc a[data-sec], .mobile-toc a[data-sec]', root);
  if (!links.length || !('IntersectionObserver' in window)) return;
  const map = new Map(); links.forEach(a => { const k = a.dataset.sec; if (!map.has(k)) map.set(k, []); map.get(k).push(a); });
  const heads = $$('[id^="sec-"]', root);
  const vis = new Set();
  const io = new IntersectionObserver((ents) => {
    ents.forEach(en => { if (en.isIntersecting) vis.add(en.target.id); else vis.delete(en.target.id); });
    let best = null;
    for (const hd of heads) { if (hd.getBoundingClientRect().top < innerHeight * .35) best = hd; }
    if (!best) best = heads[0];
    links.forEach(a => a.classList.remove('on'));
    const k = best && best.id.slice(4);
    (map.get(k) || []).forEach(a => { a.classList.add('on'); if (a.closest('.mobile-toc')) a.scrollIntoView({ block: 'nearest', inline: 'center' }); });
  }, { rootMargin: '0px 0px -60% 0px' });
  heads.forEach(hd => io.observe(hd));
}

// ---------- views ----------
const VIEWS = {};

VIEWS.home = async () => {
  const m = S.meta; const home = (await load('home')) || {};
  S.route.title = '';
  const el = h('div', { class: 'wide' });
  const doors = [
    ['world', home.doors?.world], ['timeline', home.doors?.timeline], ['systems', home.doors?.systems], ['chars', home.doors?.chars],
    ['magic', home.doors?.magic], ['power', home.doors?.power], ['potential', home.doors?.potential], ['stories', home.doors?.stories]
  ];
  el.innerHTML = `
  <section class="hero">
    <div class="eyebrow">${esc(home.eyebrow || '')}</div>
    <h1>${esc(t('site'))}<small>${esc(t('sub'))}</small></h1>
    <p class="lede">${home.lede || ''}</p>
    <div class="hero-search" role="button" tabindex="0" id="hero-search">${ICON.search}<span>${esc(t('search'))}</span><kbd style="margin-left:auto">/</kbd></div>
    <div class="stats">${(home.stats || []).map(s => `<div><b>${esc(s[0])}</b>${esc(s[1])}</div>`).join('')}</div>
  </section>
  <div class="doors">${doors.map(([k, d], i) => `<a class="door" href="#${k}"><span class="num">${String(i + 1).padStart(2, '0')}</span><h3>${esc(t(k))}</h3><p>${esc(d || '')}</p></a>`).join('')}</div>
  <div class="home-cols">
    <div class="read" style="margin:0">
      <div class="sect-h"><h2>${esc(home.introTitle || '')}</h2></div>
      <div class="prose">${home.intro || ''}</div>
    </div>
    <div>
      <div class="sect-h"><h2>${esc(home.pathTitle || '')}</h2></div>
      <ol class="list-plain">${(home.path || []).map(p => `<li><a class="e" href="${esc(p[0])}">${esc(p[1])}</a><div style="font-family:var(--f-ui);font-size:.85rem;color:var(--muted)">${esc(p[2] || '')}</div></li>`).join('')}</ol>
      <div class="sect-h"><h2>${esc(t('random'))}</h2><a href="javascript:void 0" id="fact-next">${ICON.dice}</a></div>
      <div class="fact prose" id="fact"></div>
      <p style="font-family:var(--f-ui);font-size:.82rem;color:var(--muted)">${esc(t('tip'))}</p>
    </div>
  </div>`;
  const facts = home.facts || [];
  const showFact = () => { if (!facts.length) return; const f = facts[Math.floor(Math.random() * facts.length)]; const box = $('#fact', el); box.innerHTML = f; enhance(box); };
  setTimeout(showFact);
  el.addEventListener('click', (ev) => { if (ev.target.closest('#fact-next')) { ev.preventDefault(); showFact(); } if (ev.target.closest('#hero-search')) openPalette(); });
  el.addEventListener('keydown', (ev) => { if (ev.target.id === 'hero-search' && ev.key === 'Enter') openPalette(); });
  return el;
};

VIEWS.more = async () => {
  S.route.title = t('more');
  const el = h('div', { class: 'read' });
  const items = ['world', 'magic', 'power', 'potential', 'stories', 'glossary', 'graph', 'about'];
  el.innerHTML = `<h1 style="margin-top:.5rem">${esc(t('more'))}</h1><div class="art-list">${items.map(k => `<a class="art-card" href="#${k}"><h3>${esc(t(k))}</h3><p>${esc(S.meta.blurb?.[k] || '')}</p></a>`).join('')}</div>
  <p><button class="chip" id="m-lang">${esc(t('lang'))}</button> <button class="chip" id="m-theme">${esc(t('theme'))}</button></p>`;
  el.addEventListener('click', ev => { if (ev.target.id === 'm-lang') switchLang(); if (ev.target.id === 'm-theme') cycleTheme(); });
  return el;
};

// characters grid
VIEWS.chars = async (r) => {
  S.route.title = t('chars');
  const m = S.meta;
  const groups = m.groups; // [{id, t, s}]
  const chars = m.ents.filter(e => e[4] === 'character' || e[4] === 'npc').map(e => ent(e[0]));
  const sel = store.get('charGroup', 'all');
  const el = h('div', { class: 'wide' });
  el.innerHTML = `${crumbs([[t('home'), '#'], [t('chars')]])}<h1>${esc(t('chars'))}</h1><p class="lede">${m.blurb?.chars || ''}</p>
  <div class="toolbar"><label class="filter">${ICON.search}<input id="cf" type="search" placeholder="${esc(t('filterChars'))}" autocomplete="off"></label></div>
  <div class="chips scroll" id="cg" role="group">${[['all', t('all'), chars.length], ...groups.map(g => [g.id, g.t, chars.filter(c => c.g === g.id).length])].filter(x => x[2] > 0).map(([id, n, c]) => `<button class="chip" type="button" data-g="${esc(id)}" aria-pressed="${id === sel}">${esc(n)}<span class="n">${c}</span></button>`).join('')}</div>
  <div id="cgrid"></div>`;
  const grid = $('#cgrid', el); const input = $('#cf', el);
  let group = sel;
  const draw = () => {
    const q = input.value.trim().toLowerCase();
    const list = chars.filter(c => (group === 'all' || c.g === group) && (!q || (c.n + '|' + c.j + '|' + c.a + '|' + c.s + '|' + (m.groupName[c.g] || '')).toLowerCase().includes(q)));
    if (!list.length) { grid.innerHTML = `<div class="empty">${esc(t('none'))}</div>`; return; }
    const by = new Map(); list.forEach(c => { if (!by.has(c.g)) by.set(c.g, []); by.get(c.g).push(c); });
    let out = '';
    for (const g of groups) { const arr = by.get(g.id); if (!arr) continue; out += `<div class="group-h">${esc(g.t)} · ${arr.length}</div><div class="grid-chars">${arr.map(card).join('')}</div>`; }
    grid.innerHTML = out; enhance(grid);
  };
  const card = (c) => `<a class="cc" href="#${esc(c.id)}" data-e="${esc(c.id)}" ${gemStyle(c.c)}><span class="gem"></span><span class="n">${esc(c.n)}</span><span class="j">${esc(c.j)}</span><span class="s">${esc(c.s)}</span></a>`;
  input.addEventListener('input', draw);
  $('#cg', el).addEventListener('click', ev => { const b = ev.target.closest('[data-g]'); if (!b) return; group = b.dataset.g; store.set('charGroup', group); $$('#cg .chip', el).forEach(x => x.setAttribute('aria-pressed', x === b)); draw(); });
  draw();
  return el;
};

// entity page (characters and other entities)
VIEWS.ent = async (r) => {
  const e = ent(r.id);
  if (!e) return VIEWS.notfound(r);
  const shard = await load(shardOf(r.id));
  const p = shard[r.id];
  S.route.title = e.n;
  const isChar = e.k === 'character' || e.k === 'npc';
  const base = r.id.startsWith('e-') ? `e-${r.id.slice(2)}--` : `${r.id}-`;
  const secs = p.secs || [];
  const el = h('div', { class: 'page has-aside' });
  el.style.setProperty('--g', e.c || 'var(--accent)');
  const groupName = S.meta.groupName[e.g] || S.meta.kindName[e.k] || '';
  const listHash = isChar ? '#chars' : '#glossary';
  const relHTML = (p.rel && p.rel.length) ? `<section class="prose"><h2 id="sec-rel">${esc(t('rel'))}</h2><div class="rel-list">${p.rel.map(x => `<div class="rel"><div class="who">${ent(x.to) ? `<span class="gem" ${gemStyle(ent(x.to).c)}></span>` : ''}${entLink(x.to, x.n)}<span class="ty">${esc(x.ty)}</span></div><p>${x.h}</p></div>`).join('')}</div>${p.rel.length > 2 ? `<canvas class="ego" id="ego" aria-label="${esc(t('ego'))}"></canvas>` : ''}</section>` : '';
  const allSecs = [...secs];
  if (p.rel && p.rel.length) { const idx = allSecs.findIndex(s => s.id === p.relAfter); allSecs.splice(idx >= 0 ? idx + 1 : Math.min(allSecs.length, 2), 0, { id: 'rel', t: t('rel'), lv: 2, _rel: true }); }
  if (p.apps && p.apps.length) allSecs.push({ id: 'apps', t: t('apps'), lv: 2, _apps: true });
  if (p.back && p.back.length) allSecs.push({ id: 'back', t: t('mentions'), lv: 2, _back: true });
  const appsHTML = () => { const by = new Map(); p.apps.forEach(id => { const st = S.meta.st[id]; if (!st) return; if (!by.has(st[1])) by.set(st[1], []); by.get(st[1]).push([id, st[0]]); }); return `<section class="prose"><h2 id="sec-apps">${esc(t('apps'))}</h2>${S.meta.stg.filter(g => by.has(g[0])).map(g => `<h4>${esc(g[1])} · ${by.get(g[0]).length}</h4><p class="seealso">${by.get(g[0]).map(([id, n]) => `<a class="chip" href="#s-${esc(id)}">${esc(n)}</a>`).join('')}</p>`).join('')}</section>`; };
  const bodyHTML = allSecs.map(s => s._apps ? appsHTML() : s._rel ? relHTML : s._back ? `<section class="prose"><h2 id="sec-back">${esc(t('mentions'))}</h2><p class="seealso">${p.back.map(id => entLink(id)).join('<span aria-hidden="true">·</span>')}</p></section>` : `<section class="prose"><h${s.lv || 2} id="sec-${esc(s.id)}">${esc(s.t)}</h${s.lv || 2}>${s.h || ''}</section>`).join('');
  // pager: previous/next within same group
  const peers = S.meta.ents.filter(x => x[5] === e.g && x[4] === e.k).map(x => x[0]);
  const i = peers.indexOf(r.id);
  const prev = i > 0 ? ent(peers[i - 1]) : null, next = i >= 0 && i < peers.length - 1 ? ent(peers[i + 1]) : null;
  el.innerHTML = `<article class="read">
    ${crumbs([[t('home'), '#'], [isChar ? t('chars') : t('glossary'), listHash], [groupName, isChar ? '#chars' : null], [e.n]])}
    <header class="ch-head">${isChar ? '<div class="ch-gem" aria-hidden="true"></div>' : ''}<div style="min-width:0;${isChar ? '' : 'grid-column:1/-1'}"><div class="eyebrow">${esc(groupName)}</div><h1>${esc(e.n)}</h1><div class="jp">${esc(e.j)}</div>${p.alias ? `<div class="alias">${esc(p.alias)}</div>` : ''}</div></header>
    ${p.tag ? `<p class="tagline">${p.tag}</p>` : ''}
    ${mobileToc(allSecs, base)}
    <div class="mob-info"></div>
    ${bodyHTML}
    <div class="pager">${prev ? `<a href="#${esc(prev.id)}"><small>${esc(t('back'))}</small><span class="n">${esc(prev.n)}</span></a>` : '<span></span>'}${next ? `<a href="#${esc(next.id)}"><small>${esc(t('next'))}</small><span class="n">${esc(next.n)}</span></a>` : '<span></span>'}</div>
  </article>
  <aside>${p.info && p.info.length ? `<div class="info"><div class="head"><span class="gem"></span>${esc(e.n)}</div>${p.info.map(([k, v]) => `<div class="row"><span>${esc(k)}</span><span>${v}</span></div>`).join('')}</div>` : ''}${tocHTML(allSecs, base)}</aside>`;
  // on small screens, move the infobox into the article flow just after the tagline
  const mq = matchMedia('(max-width: 1079px)');
  if (mq.matches) { const info = $('aside .info', el); if (info) $('.mob-info', el).append(info); }
  setTimeout(() => { scrollSpy(el); const cv = $('#ego', el); if (cv) egoGraph(cv, r.id, p.rel); });
  return el;
};

// articles (world / systems / power / potential / about)
async function articleIndex(cat) {
  S.route.title = t(cat);
  const arts = Object.entries(S.meta.arts).filter(([, a]) => a.cat === cat).sort((a, b) => a[1].o - b[1].o);
  if (arts.length === 1) { location.replace('#a-' + arts[0][0]); return h('div'); }
  const el = h('div', { class: 'wide' });
  el.innerHTML = `${crumbs([[t('home'), '#'], [t(cat)]])}<h1>${esc(t(cat))}</h1><p class="lede" style="max-width:40em">${S.meta.blurb?.[cat] || ''}</p>
  <div class="art-list">${arts.map(([slug, a], i) => `<a class="art-card" href="#a-${esc(slug)}"><span class="eyebrow">${String(i + 1).padStart(2, '0')}</span><h3>${esc(a.t)}</h3><p>${esc(a.s || '')}</p></a>`).join('')}</div>`;
  return el;
}
for (const c of ['world', 'systems', 'power', 'potential', 'about']) VIEWS[c] = () => articleIndex(c);

VIEWS.article = async (r) => {
  const a0 = S.meta.arts[r.id];
  if (!a0) return VIEWS.notfound(r);
  const shard = await load(a0.f);
  const a = shard[r.id];
  S.route.title = a.t;
  const base = `a-${r.id}--`;
  const siblings = Object.entries(S.meta.arts).filter(([, x]) => x.cat === a0.cat).sort((x, y) => x[1].o - y[1].o).map(x => x[0]);
  const i = siblings.indexOf(r.id);
  const prev = i > 0 ? siblings[i - 1] : null, next = i < siblings.length - 1 ? siblings[i + 1] : null;
  const el = h('div', { class: 'page has-aside' });
  el.innerHTML = `<article class="read">
    ${crumbs([[t('home'), '#'], [t(a0.cat), '#' + a0.cat], [a.t]])}
    <div class="eyebrow">${esc(t(a0.cat))}</div><h1>${esc(a.t)}</h1>${a.lede ? `<p class="lede">${a.lede}</p>` : ''}
    ${mobileToc(a.secs, base)}
    <div class="prose">${a.intro || ''}</div>
    ${a.tiers ? tiersHTML(a.tiers) : ''}
    ${sectionsHTML(a.secs)}
    <div class="pager">${prev ? `<a href="#a-${esc(prev)}"><small>${esc(t('back'))}</small><span class="n">${esc(S.meta.arts[prev].t)}</span></a>` : '<span></span>'}${next ? `<a href="#a-${esc(next)}"><small>${esc(t('next'))}</small><span class="n">${esc(S.meta.arts[next].t)}</span></a>` : '<span></span>'}</div>
  </article><aside>${tocHTML(a.secs, base)}${a.see && a.see.length ? `<div class="toc"><div class="t">${esc(t('related'))}</div>${a.see.map(id => `<a href="#${esc(id)}">${esc(ent(id)?.n || id)}</a>`).join('')}</div>` : ''}</aside>`;
  setTimeout(() => scrollSpy(el));
  return el;
};
function tiersHTML(tiers) {
  return `<section>${tiers.map((tr, i) => `<div class="tier" id="sec-tier-${i}" style="--lvl:${Math.max(.08, .62 - i * .1)}"><div class="lab">${esc(tr.l)}<small>${esc(tr.s || '')}</small></div><div class="mem">${tr.m.map(x => `<div class="tm"><span class="who">${x.id ? entLink(x.id, x.n) : esc(x.n)}</span><p>${x.h}</p></div>`).join('')}</div></div>`).join('')}</section>`;
}

// timeline
VIEWS.timeline = async (r) => {
  S.route.title = t('timeline');
  const tl = await load('timeline');
  const el = h('div', { class: 'wide' });
  const eraSel = r.era || null;
  el.innerHTML = `${crumbs([[t('home'), '#'], [t('timeline')]])}
    <div class="read" style="margin:0 auto 0"><h1>${esc(t('timeline'))}</h1><div class="prose lede">${tl.intro || ''}</div>
    <div class="toolbar"><label class="filter">${ICON.search}<input id="tf" type="search" placeholder="${esc(t('filterTl'))}" autocomplete="off"></label><span class="chips" id="tcanon">${tl.canons.map(c => `<button type="button" class="chip" data-c="${esc(c[0])}" aria-pressed="true">${esc(c[1])}</button>`).join('')}</span></div></div>
    <div class="tl-wrap"><nav class="tl-side" id="tside"><div class="tl-side-t eyebrow" style="margin:0 0 .4rem .6rem">${esc(t('jump'))}</div>${tl.eras.map(e => `<a href="#era-${esc(e.id)}" data-era="${esc(e.id)}"><span>${esc(e.t)}</span><span class="n">${e.n}</span></a>`).join('')}</nav>
    <div id="tlist" style="min-width:0"></div></div>`;
  const list = $('#tlist', el), input = $('#tf', el);
  const off = new Set(store.get('tlOff', []));
  $$('#tcanon .chip', el).forEach(b => b.setAttribute('aria-pressed', !off.has(b.dataset.c)));
  const draw = () => {
    const q = input.value.trim().toLowerCase();
    let html = '';
    let total = 0;
    for (const era of tl.eras) {
      const evs = tl.ev.filter(x => x.e === era.id && !off.has(x.c) && (!q || x.q.includes(q)));
      total += evs.length;
      if (!evs.length && q) continue;
      html += `<section class="era" id="era-${esc(era.id)}"><header><div class="range">${esc(era.r || '')}</div><h2>${esc(era.t)}</h2>${era.h && !q ? `<div class="prose">${era.h}</div>` : ''}</header>
      ${evs.map(x => `<div class="ev"><div class="when">${esc(x.w)}</div><div class="body prose"><p>${x.h}</p><div class="meta">${x.c !== 'main' ? `<span class="badge ${esc(x.c)}">${esc(tl.canonName[x.c] || x.c)}</span>` : `<span class="badge main">${esc(tl.canonName.main)}</span>`}${x.s ? `<a href="#s-${esc(x.s)}">${esc(x.st || '')}</a>` : ''}</div></div></div>`).join('')}</section>`;
    }
    list.innerHTML = html || `<div class="empty">${esc(t('none'))}</div>`;
    enhance(list);
  };
  let tmr; input.addEventListener('input', () => { clearTimeout(tmr); tmr = setTimeout(draw, 120); });
  $('#tcanon', el).addEventListener('click', ev => { const b = ev.target.closest('[data-c]'); if (!b) return; const c = b.dataset.c; if (off.has(c)) off.delete(c); else off.add(c); b.setAttribute('aria-pressed', !off.has(c)); store.set('tlOff', [...off]); draw(); });
  $('#tside', el).addEventListener('click', ev => { const a = ev.target.closest('[data-era]'); if (!a) return; ev.preventDefault(); const tgt = document.getElementById('era-' + a.dataset.era); if (tgt) tgt.scrollIntoView(); history.replaceState(null, '', '#era-' + a.dataset.era); S.lastHash = location.hash; });
  draw();
  setTimeout(() => {
    const links = $$('#tside a', el);
    const io = new IntersectionObserver(() => {
      let best = null; for (const s of $$('.era', el)) { if (s.getBoundingClientRect().top < innerHeight * .3) best = s; }
      links.forEach(a => a.classList.toggle('on', best && a.dataset.era === best.id.slice(4)));
      const on = links.find(a => a.classList.contains('on')); if (on && innerWidth < 1080) on.scrollIntoView({ block: 'nearest', inline: 'center' });
    }, { rootMargin: '0px 0px -65% 0px' });
    $$('.era', el).forEach(s => io.observe(s));
  });
  return el;
};

// magic table
VIEWS.magic = async () => {
  S.route.title = t('magic');
  const mg = await load('magic');
  const el = h('div', { class: 'wide' });
  const cats = mg.cats; // [[id, name]]
  let cat = 'all', sortKey = store.get('mgSort', 'n');
  el.innerHTML = `${crumbs([[t('home'), '#'], [t('magic')]])}<div class="read" style="margin:0"><h1>${esc(t('magic'))}</h1><div class="prose lede">${mg.intro || ''}</div></div>
  <div class="toolbar"><label class="filter">${ICON.search}<input id="mf" type="search" placeholder="${esc(t('filterChars'))}" autocomplete="off"></label></div>
  <div class="chips scroll" id="mc">${[['all', t('all')], ...cats].map(([id, n]) => `<button class="chip" type="button" data-c="${esc(id)}" aria-pressed="${id === 'all'}">${esc(n)}<span class="n">${id === 'all' ? mg.rows.length : mg.rows.filter(x => x.cat === id).length}</span></button>`).join('')}</div>
  <div id="mbody" style="margin-top:1rem"></div>
  <div class="read prose" style="margin:2rem 0 0">${mg.outro || ''}</div>`;
  const body = $('#mbody', el), input = $('#mf', el);
  const catName = Object.fromEntries(cats);
  const draw = () => {
    const q = input.value.trim().toLowerCase();
    let rows = mg.rows.filter(x => (cat === 'all' || x.cat === cat) && (!q || x.q.includes(q)));
    if (sortKey === 'cat') rows = rows.slice().sort((a, b) => (a.cat > b.cat ? 1 : a.cat < b.cat ? -1 : 0));
    if (!rows.length) { body.innerHTML = `<div class="empty">${esc(t('none'))}</div>`; return; }
    body.innerHTML = `<div class="tbl mg-table-wrap"><table class="mg-table"><thead><tr><th><button class="sort-btn" data-s="n">${esc(t('who'))}</button></th><th>${esc(t('wish'))}</th><th>${esc(t('mg'))}</th><th><button class="sort-btn" data-s="cat">${esc(t('type'))}</button></th></tr></thead><tbody>${rows.map(x => `<tr><td>${ent(x.id) ? `<span class="gem" ${gemStyle(ent(x.id).c)}></span>` : ''}${entLink(x.id)}</td><td>${x.w}</td><td>${x.m}</td><td><span class="badge">${esc(catName[x.cat] || '')}</span></td></tr>`).join('')}</tbody></table></div>
    <div class="mg-cards">${rows.map(x => `<div class="mg-card"><div class="who">${ent(x.id) ? `<span class="gem" ${gemStyle(ent(x.id).c)}></span>` : ''}${entLink(x.id)} <span class="badge">${esc(catName[x.cat] || '')}</span></div><dl><dt>${esc(t('wish'))}</dt><dd>${x.w}</dd><dt>${esc(t('mg'))}</dt><dd>${x.m}</dd></dl></div>`).join('')}</div>`;
    enhance(body);
  };
  let tmr; input.addEventListener('input', () => { clearTimeout(tmr); tmr = setTimeout(draw, 100); });
  el.addEventListener('click', ev => {
    const b = ev.target.closest('#mc [data-c]'); if (b) { cat = b.dataset.c; $$('#mc .chip', el).forEach(x => x.setAttribute('aria-pressed', x === b)); draw(); }
    const s = ev.target.closest('[data-s]'); if (s) { sortKey = s.dataset.s; store.set('mgSort', sortKey); draw(); }
  });
  draw();
  return el;
};

// stories index
VIEWS.stories = async () => {
  S.route.title = t('stories');
  const st = await load('stories');
  const el = h('div', { class: 'read' });
  el.innerHTML = `${crumbs([[t('home'), '#'], [t('stories')]])}<h1>${esc(t('stories'))}</h1><div class="prose lede">${st.intro || ''}</div>
  <div class="toolbar"><label class="filter">${ICON.search}<input id="sf" type="search" placeholder="${esc(t('search'))}" autocomplete="off"></label></div>
  <div class="chips scroll" id="sg">${[['all', t('all')], ...st.groups.map(g => [g.id, g.t])].map(([id, n]) => `<button class="chip" type="button" data-g="${esc(id)}" aria-pressed="${id === 'all'}">${esc(n)}</button>`).join('')}</div><div id="slist"></div>`;
  const list = $('#slist', el), input = $('#sf', el); let g = 'all';
  const draw = () => {
    const q = input.value.trim().toLowerCase();
    list.innerHTML = st.groups.filter(x => g === 'all' || x.id === g).map(gr => {
      const items = gr.items.filter(x => !q || x.q.includes(q));
      if (!items.length) return '';
      return `<div class="st-group"><div class="group-h">${esc(gr.t)} · ${items.length}</div><div class="st-list">${items.map(x => `<a class="art-card" href="#s-${esc(x.id)}" style="padding:.7rem .9rem"><h3 style="font-size:1.04rem">${esc(x.t)}</h3><p style="font-size:.84rem;font-family:var(--f-ui);color:var(--muted)">${esc(x.w || '')}</p></a>`).join('')}</div></div>`;
    }).join('') || `<div class="empty">${esc(t('none'))}</div>`;
  };
  let tmr; input.addEventListener('input', () => { clearTimeout(tmr); tmr = setTimeout(draw, 100); });
  $('#sg', el).addEventListener('click', ev => { const b = ev.target.closest('[data-g]'); if (!b) return; g = b.dataset.g; $$('#sg .chip', el).forEach(x => x.setAttribute('aria-pressed', x === b)); draw(); });
  draw();
  return el;
};
VIEWS.story = async (r) => {
  const st = await load('stories');
  let item = null, grp = null, flat = [];
  for (const g of st.groups) for (const x of g.items) { flat.push(x); if (x.id === r.id) { item = x; grp = g; } }
  if (!item) return VIEWS.notfound(r);
  S.route.title = item.t;
  const i = flat.indexOf(item);
  const prev = flat[i - 1], next = flat[i + 1];
  const el = h('div', { class: 'read' });
  el.innerHTML = `${crumbs([[t('home'), '#'], [t('stories'), '#stories'], [grp.t], [item.t]])}<div class="eyebrow">${esc(grp.t)}</div><h1>${esc(item.t)}</h1>
  <p style="font-family:var(--f-ui);color:var(--muted);font-size:.9rem">${esc(item.w || '')} ${item.c ? `<span class="badge">${esc(st.canonName[item.c] || item.c)}</span>` : ''}</p>
  <div class="prose">${item.h}</div>
  ${item.who && item.who.length ? `<h3>${esc(t('related'))}</h3><p class="seealso">${item.who.map(id => entLink(id)).join(' · ')}</p>` : ''}
  <div class="pager">${prev ? `<a href="#s-${esc(prev.id)}"><small>${esc(t('back'))}</small><span class="n">${esc(prev.t)}</span></a>` : '<span></span>'}${next ? `<a href="#s-${esc(next.id)}"><small>${esc(t('next'))}</small><span class="n">${esc(next.t)}</span></a>` : '<span></span>'}</div>`;
  return el;
};

// glossary (all non-character entities + terms)
VIEWS.glossary = async () => {
  S.route.title = t('glossary');
  const gl = await load('glossary');
  const el = h('div', { class: 'read' });
  const kinds = gl.kinds;
  let k = store.get('glKind', 'all');
  el.innerHTML = `${crumbs([[t('home'), '#'], [t('glossary')]])}<h1>${esc(t('glossary'))}</h1><div class="prose lede">${gl.intro || ''}</div>
  <div class="toolbar"><label class="filter">${ICON.search}<input id="gf" type="search" placeholder="${esc(t('search'))}" autocomplete="off"></label></div>
  <div class="chips scroll" id="gk">${[['all', t('all')], ...kinds].map(([id, n]) => `<button class="chip" type="button" data-k="${esc(id)}" aria-pressed="${id === k}">${esc(n)}<span class="n">${id === 'all' ? gl.items.length : gl.items.filter(x => x.k === id).length}</span></button>`).join('')}</div><div class="gl" id="glist"></div>`;
  const list = $('#glist', el), input = $('#gf', el);
  const draw = () => {
    const q = input.value.trim().toLowerCase();
    const items = gl.items.filter(x => (k === 'all' || x.k === k) && (!q || x.q.includes(q)));
    list.innerHTML = items.map(x => `<div class="gl-item"><div class="t">${x.id ? `<a class="e" href="#${esc(x.id)}" data-e="${esc(x.id)}">${esc(x.t)}</a>` : esc(x.t)}<span class="jp">${esc(x.j || '')}</span></div><p class="d">${x.h}</p></div>`).join('') || `<div class="empty">${esc(t('none'))}</div>`;
    enhance(list);
  };
  let tmr; input.addEventListener('input', () => { clearTimeout(tmr); tmr = setTimeout(draw, 100); });
  $('#gk', el).addEventListener('click', ev => { const b = ev.target.closest('[data-k]'); if (!b) return; k = b.dataset.k; store.set('glKind', k); $$('#gk .chip', el).forEach(x => x.setAttribute('aria-pressed', x === b)); draw(); });
  draw();
  return el;
};

// full graph
VIEWS.graph = async () => {
  S.route.title = t('graph');
  const g = await load('graph');
  const el = h('div', { class: 'wide' });
  el.innerHTML = `${crumbs([[t('home'), '#'], [t('graph')]])}<h1>${esc(t('graph'))}</h1><p class="lede" style="max-width:40em">${g.intro || ''}</p>
  <div class="toolbar"><label class="filter">${ICON.search}<input id="gq" type="search" placeholder="${esc(t('filterChars'))}" autocomplete="off"></label></div>
  <div class="graph-box"><canvas id="gcv"></canvas><div class="graph-hint">${esc(g.hint || '')}</div><div class="graph-legend">${g.groups.map(x => `<span><i style="background:${esc(x.c)}"></i>${esc(x.t)}</span>`).join('')}</div></div>`;
  setTimeout(() => bigGraph($('#gcv', el), g, $('#gq', el)));
  return el;
};

// search results page
VIEWS.search = async (r) => {
  const q = r.q || '';
  S.route.title = q;
  const el = h('div', { class: 'read srch-page' });
  el.innerHTML = `${crumbs([[t('home'), '#'], ['“' + q + '”']])}<h1 style="font-size:var(--step-3)">「${esc(q)}」${esc(t('resultsFor'))}</h1><div id="sr"><div class="skeleton"></div><div class="skeleton"></div></div>`;
  fullText(q, 400).then(res => {
    const box = $('#sr', el);
    if (!res.length) { box.innerHTML = `<div class="empty">${esc(t('none'))}</div>`; return; }
    box.innerHTML = `<p style="font-family:var(--f-ui);color:var(--muted)">${res.length}</p><ul class="list-plain">${res.map(x => `<li><a href="${esc(x.href)}">${esc(x.title)}</a> <span class="badge">${esc(x.kind)}</span><div class="snip">${x.snip}</div></li>`).join('')}</ul>`;
  });
  return el;
};

VIEWS.notfound = async () => { const el = h('div', { class: 'read empty' }); el.innerHTML = `<h1>404</h1><p>${esc(t('none'))}</p><p><a class="chip" href="#">${esc(t('home'))}</a></p>`; return el; };

// ---------- enhancement: entity link previews + footnotes ----------
function enhance(root) {
  // mark links to unknown ids
  $$('a.e[data-e]', root).forEach(a => { const e = ent(a.dataset.e); if (e) { a.classList.add('k-' + e.k); if (e.c) a.style.setProperty('--g', e.c); } });
}
let popEl = null, popTimer = null, popFor = null;
function ensurePop() { if (!popEl) { popEl = h('div', { class: 'pop', role: 'tooltip' }); document.body.append(popEl); popEl.addEventListener('mouseenter', () => clearTimeout(popTimer)); popEl.addEventListener('mouseleave', () => schedClose()); } return popEl; }
function placePop(anchor) {
  const r = anchor.getBoundingClientRect(); const p = popEl; const pw = p.offsetWidth, ph = p.offsetHeight;
  let x = Math.min(Math.max(12, r.left + r.width / 2 - pw / 2), innerWidth - pw - 12);
  let y = r.bottom + 8; if (y + ph > innerHeight - 12) y = Math.max(12, r.top - ph - 8);
  p.style.left = x + 'px'; p.style.top = y + 'px';
}
function showEntPop(a) {
  const e = ent(a.dataset.e); if (!e) return;
  const p = ensurePop(); popFor = a;
  p.innerHTML = `<h4>${e.k === 'character' || e.k === 'npc' ? `<span class="gem" ${gemStyle(e.c)}></span>` : ''}${esc(e.n)}</h4><div class="jp">${esc(e.j)}${S.meta.groupName[e.g] ? ' · ' + esc(S.meta.groupName[e.g]) : ' · ' + esc(S.meta.kindName[e.k] || '')}</div><p>${esc(e.s)}</p><a class="go" href="#${esc(e.id)}">${esc(t('open'))} →</a>`;
  p.classList.add('on'); placePop(a);
}
function showSrcPop(sup) {
  const p = ensurePop(); popFor = sup;
  const src = sup.dataset.src || ''; const q = sup.dataset.q || '';
  const sid = sup.dataset.s;
  p.innerHTML = `<div class="src-t">${esc(t('src'))}</div><div>${sid ? `<a class="e" href="#s-${esc(sid)}">${esc(src)}</a>` : esc(src)}</div>${q ? `<div class="src-q" lang="ja">${esc(q)}</div>` : ''}`;
  p.classList.add('on'); placePop(sup);
}
function schedClose() { clearTimeout(popTimer); popTimer = setTimeout(closePop, 160); }
function closePop() { if (popEl) popEl.classList.remove('on'); popFor = null; }
document.addEventListener('mouseover', (ev) => {
  if (!isFine) return;
  const a = ev.target.closest('a.e[data-e], a.cc[data-e]');
  if (a && a !== popFor && !a.classList.contains('cc')) { clearTimeout(popTimer); popTimer = setTimeout(() => showEntPop(a), 260); }
});
document.addEventListener('mouseout', (ev) => { if (!isFine) return; const a = ev.target.closest('a.e[data-e]'); if (a) { clearTimeout(popTimer); if (popFor === a) schedClose(); } });
document.addEventListener('click', (ev) => {
  const sup = ev.target.closest('sup.fn');
  if (sup) { ev.preventDefault(); if (popFor === sup) closePop(); else showSrcPop(sup); return; }
  const cp = ev.target.closest('[data-copy]');
  if (cp) { const url = location.href.split('#')[0] + '#' + cp.dataset.copy; navigator.clipboard?.writeText(url).then(() => toast(t('copy')), () => toast(url)); return; }
  if (popEl && !ev.target.closest('.pop')) closePop();
});
addEventListener('scroll', () => { if (popFor && popFor.tagName === 'A') closePop(); }, { passive: true });

function toast(msg) { let el = $('.toast'); if (!el) { el = h('div', { class: 'toast', role: 'status' }); document.body.append(el); } el.textContent = msg; el.classList.add('on'); clearTimeout(el._t); el._t = setTimeout(() => el.classList.remove('on'), 1600); }

// ---------- search ----------
function norm(s) { return String(s || '').toLowerCase().replace(/[\s·・＝=\-（）()「」『』]/g, ''); }
// katakana → hiragana so either kana form matches
function kana(s) { return s.replace(/[ァ-ヶ]/g, c => String.fromCharCode(c.charCodeAt(0) - 0x60)); }
function scoreEnt(e, q) {
  const fields = [[e.n, 100], [e.j, 90], [e.a, 70], [e.s, 15]];
  let best = 0;
  for (const [f, w] of fields) {
    const v = kana(norm(f)); if (!v) continue;
    const i = v.indexOf(q);
    if (i === 0) best = Math.max(best, w + 20 - Math.min(v.length, 20) / 2);
    else if (i > 0) best = Math.max(best, w - 10 - i / 4);
    else if (w >= 70 && subseq(v, q)) best = Math.max(best, w - 40);
  }
  return best;
}
function subseq(v, q) { let j = 0; for (let i = 0; i < v.length && j < q.length; i++) if (v[i] === q[j]) j++; return j === q.length && q.length > 1; }
let ftIndex = null;
async function buildFT() {
  if (ftIndex && ftIndex.lang === S.lang) return ftIndex.docs;
  const docs = [];
  const strip = (s) => String(s || '').replace(/<[^>]+>/g, '');
  const m = S.meta;
  const shards = [...new Set(Object.values(m.shard))];
  const arts = [...new Set(Object.values(m.arts).map(a => a.f))];
  const [sh, ar, tl, st, gl] = await Promise.all([Promise.all(shards.map(s => load(s))), Promise.all(arts.map(s => load(s))), load('timeline'), load('stories'), load('glossary')]);
  sh.forEach(obj => { for (const id in obj) { const p = obj[id]; const e = ent(id); if (!e) continue; (p.secs || []).forEach(s => docs.push({ href: `#${id.startsWith('e-') ? 'e-' + id.slice(2) + '--' : id + '-'}${s.id}`, title: `${e.n} · ${s.t}`, kind: m.kindName[e.k] || '', text: strip(s.h) })); } });
  ar.forEach(obj => { for (const id in obj) { const a = obj[id]; (a.secs || []).forEach(s => docs.push({ href: `#a-${id}--${s.id}`, title: `${a.t} · ${s.t}`, kind: t(m.arts[id]?.cat || 'world'), text: strip(s.h) })); if (a.intro) docs.push({ href: `#a-${id}`, title: a.t, kind: t(m.arts[id]?.cat || 'world'), text: strip(a.intro) }); } });
  tl.ev.forEach(x => docs.push({ href: `#era-${x.e}`, title: `${t('timeline')} · ${x.w}`, kind: t('timeline'), text: strip(x.h) }));
  st.groups.forEach(g => g.items.forEach(x => docs.push({ href: `#s-${x.id}`, title: x.t, kind: t('stories'), text: strip(x.h) })));
  gl.items.forEach(x => { if (!x.id) docs.push({ href: '#glossary', title: x.t, kind: t('glossary'), text: strip(x.h) }); });
  docs.forEach(d => { d.low = d.text.toLowerCase(); });
  ftIndex = { lang: S.lang, docs };
  return docs;
}
async function fullText(q, limit = 50) {
  q = q.trim().toLowerCase(); if (!q) return [];
  const docs = await buildFT();
  const terms = q.split(/\s+/).filter(Boolean);
  const out = [];
  for (const d of docs) {
    if (!terms.every(w => d.low.includes(w) || d.title.toLowerCase().includes(w))) continue;
    const i = d.low.indexOf(terms[0]);
    const a = Math.max(0, i - 40), b = Math.min(d.text.length, (i < 0 ? 0 : i) + 90);
    let snip = esc(d.text.slice(a, b));
    for (const w of terms) snip = snip.replace(new RegExp(w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi'), m => `<mark>${m}</mark>`);
    out.push({ ...d, snip: (a > 0 ? '…' : '') + snip + (b < d.text.length ? '…' : ''), score: (d.title.toLowerCase().includes(terms[0]) ? 10 : 0) + terms.reduce((n, w) => n + d.low.split(w).length - 1, 0) });
    if (out.length > limit * 4) break;
  }
  return out.sort((x, y) => y.score - x.score).slice(0, limit);
}

let pal = null;
function openPalette(initial = '') {
  if (pal) { pal.input.focus(); return; }
  const scrim = h('div', { class: 'scrim' });
  const box = h('div', { class: 'palette', role: 'dialog', 'aria-modal': 'true', 'aria-label': t('search') });
  box.innerHTML = `<div class="palette-in">${ICON.search}<input id="pal-q" type="search" placeholder="${esc(t('search'))}" autocomplete="off" spellcheck="false"><kbd>Esc</kbd></div>
  <div class="palette-modes" id="pal-m"><button class="chip" data-m="name" aria-pressed="true">${esc(t('names'))}</button><button class="chip" data-m="ft" aria-pressed="false">${esc(t('fulltext'))}</button></div>
  <div class="results" id="pal-r" role="listbox"></div>
  <div class="palette-foot"><span><kbd>↑</kbd><kbd>↓</kbd> ${esc(t('sel'))}</span><span><kbd>Enter</kbd> ${esc(t('openK'))}</span><span><kbd>Tab</kbd> ${esc(t('modeK'))}</span></div>`;
  document.body.append(scrim, box);
  requestAnimationFrame(() => scrim.classList.add('on'));
  const input = $('#pal-q', box), res = $('#pal-r', box);
  let mode = 'name', sel = 0, items = [], seq = 0;
  pal = { box, scrim, input };
  const close = () => { scrim.remove(); box.remove(); pal = null; document.removeEventListener('keydown', key, true); };
  const go = (href) => { close(); if (location.hash === href) render(); else location.hash = href; };
  const paint = () => {
    if (!items.length) { res.innerHTML = input.value.trim() ? `<div class="empty" style="padding:1.5rem">${esc(t('none'))}</div>` : recent(); return; }
    let lastG = null;
    res.innerHTML = items.map((x, i) => { const g = x.g && x.g !== lastG ? `<div class="res-g">${esc(x.g)}</div>` : ''; lastG = x.g || lastG; return g + `<a class="res" role="option" href="${esc(x.href)}" data-i="${i}" aria-selected="${i === sel}">${x.gem ? `<span class="gem" ${gemStyle(x.gem)}></span>` : ''}<span style="min-width:0;flex:1"><span class="t">${esc(x.title)}</span> <span class="sub" style="display:inline">${esc(x.jp || '')}</span><span class="sub">${x.sub || ''}</span></span><span class="kind">${esc(x.kind || '')}</span></a>`; }).join('');
    const cur = $(`[data-i="${sel}"]`, res); cur && cur.scrollIntoView({ block: 'nearest' });
  };
  const recent = () => { const r = store.get('recent', []).map(id => ent(id)).filter(Boolean); if (!r.length) return `<div class="empty" style="padding:1.5rem">${esc(t('tip'))}</div>`; items = r.map(e => ({ href: '#' + e.id, title: e.n, jp: e.j, sub: esc(e.s), gem: e.c, kind: S.meta.kindName[e.k] })); const html = items.map((x, i) => `<a class="res" href="${esc(x.href)}" data-i="${i}" aria-selected="${i === sel}">${x.gem ? `<span class="gem" ${gemStyle(x.gem)}></span>` : ''}<span style="min-width:0;flex:1"><span class="t">${esc(x.title)}</span> <span class="sub" style="display:inline">${esc(x.jp)}</span><span class="sub">${x.sub}</span></span><span class="kind">${esc(x.kind || '')}</span></a>`).join(''); return html; };
  const run = async () => {
    const my = ++seq; const raw = input.value; const q = kana(norm(raw)); sel = 0;
    if (!q) { items = []; paint(); return; }
    if (mode === 'name') {
      const scored = [];
      for (const e of S.ents.values()) { const s = scoreEnt(e, q); if (s > 0) scored.push([s, e]); }
      scored.sort((a, b) => b[0] - a[0]);
      items = scored.slice(0, 40).map(([, e]) => ({ href: '#' + e.id, title: e.n, jp: e.j, sub: esc(e.s), gem: (e.k === 'character' || e.k === 'npc') ? e.c : null, kind: S.meta.kindName[e.k] || '' }));
      // articles
      for (const [slug, a] of Object.entries(S.meta.arts)) { if (kana(norm(a.t)).includes(q)) items.push({ href: '#a-' + slug, title: a.t, sub: esc(a.s || ''), kind: t(a.cat) }); }
      if (!items.length) { mode = 'ft'; syncMode(); return run(); }
      paint();
    } else {
      res.innerHTML = `<div class="skeleton" style="margin:1rem"></div>`;
      const r = await fullText(raw, 60); if (my !== seq) return;
      items = r.map(x => ({ href: x.href, title: x.title, sub: x.snip, kind: x.kind }));
      paint();
    }
  };
  const syncMode = () => $$('#pal-m .chip', box).forEach(b => b.setAttribute('aria-pressed', b.dataset.m === mode));
  let tmr; input.addEventListener('input', () => { clearTimeout(tmr); tmr = setTimeout(run, mode === 'ft' ? 180 : 40); });
  $('#pal-m', box).addEventListener('click', ev => { const b = ev.target.closest('[data-m]'); if (!b) return; mode = b.dataset.m; syncMode(); run(); input.focus(); });
  res.addEventListener('click', ev => { const a = ev.target.closest('.res'); if (!a) return; ev.preventDefault(); go(a.getAttribute('href')); });
  res.addEventListener('mousemove', ev => { const a = ev.target.closest('.res'); if (!a) return; const i = +a.dataset.i; if (i !== sel) { sel = i; $$('.res', res).forEach(x => x.setAttribute('aria-selected', +x.dataset.i === sel)); } });
  scrim.addEventListener('click', close);
  const key = (ev) => {
    if (ev.key === 'Escape') { ev.preventDefault(); close(); }
    else if (ev.key === 'ArrowDown') { ev.preventDefault(); sel = Math.min(items.length - 1, sel + 1); paint(); }
    else if (ev.key === 'ArrowUp') { ev.preventDefault(); sel = Math.max(0, sel - 1); paint(); }
    else if (ev.key === 'Tab') { ev.preventDefault(); mode = mode === 'name' ? 'ft' : 'name'; syncMode(); run(); }
    else if (ev.key === 'Enter') { ev.preventDefault(); if (items[sel]) go(items[sel].href); else if (input.value.trim()) go('#q-' + encodeURIComponent(input.value.trim())); }
  };
  document.addEventListener('keydown', key, true);
  input.value = initial; input.focus(); run();
  if (!initial) paint();
  idle(() => buildFT().catch(() => {}));
}

// ---------- graphs (canvas force layout, no library) ----------
function css(v) { return getComputedStyle(document.documentElement).getPropertyValue(v).trim(); }
function forceSim(nodes, links, w, hgt, { iters = 300, charge = 900, dist = 70, center = .02 } = {}) {
  const idx = new Map(nodes.map((n, i) => [n.id, i]));
  nodes.forEach((n, i) => { if (n.x == null) { const a = i * 2.399963; const r = 10 * Math.sqrt(i + 1); n.x = w / 2 + r * Math.cos(a); n.y = hgt / 2 + r * Math.sin(a); } n.vx = 0; n.vy = 0; });
  const L = links.map(l => [idx.get(l.a), idx.get(l.b), l.w || 1]).filter(l => l[0] != null && l[1] != null);
  const step = (alpha) => {
    for (let i = 0; i < nodes.length; i++) { const a = nodes[i]; for (let j = i + 1; j < nodes.length; j++) { const b = nodes[j]; let dx = b.x - a.x, dy = b.y - a.y; let d2 = dx * dx + dy * dy || .01; if (d2 > 160000) continue; const f = charge * alpha / d2; const d = Math.sqrt(d2); dx /= d; dy /= d; a.vx -= dx * f; a.vy -= dy * f; b.vx += dx * f; b.vy += dy * f; } }
    for (const [i, j, wt] of L) { const a = nodes[i], b = nodes[j]; let dx = b.x - a.x, dy = b.y - a.y; const d = Math.sqrt(dx * dx + dy * dy) || .01; const f = (d - dist) * .06 * alpha * Math.min(2, wt); dx /= d; dy /= d; a.vx += dx * f; a.vy += dy * f; b.vx -= dx * f; b.vy -= dy * f; }
    for (const n of nodes) { if (n.fixed) { n.vx = n.vy = 0; continue; } n.vx += (w / 2 - n.x) * center * alpha; n.vy += (hgt / 2 - n.y) * center * alpha; n.x += n.vx; n.y += n.vy; n.vx *= .6; n.vy *= .6; }
  };
  return { step, L, run(k = iters) { for (let i = 0; i < k; i++) step(1 - i / k); } };
}
function egoGraph(cv, id, rels) {
  const dpr = devicePixelRatio || 1; const W = cv.clientWidth, H = cv.clientHeight; cv.width = W * dpr; cv.height = H * dpr;
  const ctx = cv.getContext('2d'); ctx.scale(dpr, dpr);
  const me = ent(id);
  const nodes = [{ id, n: me.n, c: me.c, fixed: true, x: W / 2, y: H / 2 }];
  const seen = new Set([id]);
  rels.forEach(r => { if (!seen.has(r.to) && ent(r.to)) { seen.add(r.to); const e = ent(r.to); nodes.push({ id: r.to, n: e.n, c: e.c, ty: r.ty }); } });
  const links = nodes.slice(1).map(n => ({ a: id, b: n.id }));
  const sim = forceSim(nodes, links, W, H, { dist: Math.min(W, H) * .36, charge: 1400 }); sim.run(260);
  const pad = 40; nodes.forEach(n => { n.x = Math.max(pad, Math.min(W - pad, n.x)); n.y = Math.max(pad - 14, Math.min(H - pad, n.y)); });
  const draw = (hover) => {
    ctx.clearRect(0, 0, W, H);
    ctx.strokeStyle = css('--line-2'); ctx.lineWidth = 1;
    nodes.slice(1).forEach(n => { ctx.beginPath(); ctx.moveTo(W / 2, H / 2); ctx.lineTo(n.x, n.y); ctx.stroke(); });
    ctx.font = `500 12px ${css('--f-ui')}`; ctx.textAlign = 'center';
    nodes.slice(1).forEach(n => { const mx = (W / 2 + n.x) / 2, my = (H / 2 + n.y) / 2; ctx.fillStyle = css('--muted'); ctx.fillText(n.ty || '', mx, my - 3); });
    nodes.forEach((n, i) => { const r = i === 0 ? 9 : 6; ctx.beginPath(); ctx.arc(n.x, n.y, r + (hover === n ? 2 : 0), 0, 7); ctx.fillStyle = n.c || css('--accent'); ctx.fill(); ctx.fillStyle = css('--ink'); ctx.font = `${i === 0 ? 700 : 500} ${i === 0 ? 14 : 13}px ${css('--f-ui')}`; ctx.fillText(n.n, n.x, n.y + r + 15); });
  };
  draw();
  const hit = (ev) => { const r = cv.getBoundingClientRect(); const x = ev.clientX - r.left, y = ev.clientY - r.top; return nodes.find(n => (n.x - x) ** 2 + (n.y - y) ** 2 < 220); };
  cv.addEventListener('mousemove', ev => { const n = hit(ev); cv.style.cursor = n && n.id !== id ? 'pointer' : 'default'; draw(n); });
  cv.addEventListener('click', ev => { const n = hit(ev); if (n && n.id !== id) location.hash = n.id; });
}
function bigGraph(cv, g, input) {
  const dpr = devicePixelRatio || 1;
  const resize = () => { cv.width = cv.clientWidth * dpr; cv.height = cv.clientHeight * dpr; };
  resize();
  const W = cv.clientWidth, H = cv.clientHeight;
  const ctx = cv.getContext('2d');
  const nodes = g.nodes.map(n => ({ ...n, e: ent(n.id) })).filter(n => n.e);
  const gcol = Object.fromEntries(g.groups.map(x => [x.id, x.c]));
  const sim = forceSim(nodes, g.links, W, H, { dist: 55, charge: 520, center: .012 });
  let view = { x: 0, y: 0, k: 1 }, focus = null, hover = null, q = '';
  const adj = new Map(); g.links.forEach(l => { (adj.get(l.a) || adj.set(l.a, new Set()).get(l.a)).add(l.b); (adj.get(l.b) || adj.set(l.b, new Set()).get(l.b)).add(l.a); });
  const deg = (id) => (adj.get(id)?.size || 0);
  const radius = (n) => 3 + Math.sqrt(deg(n.id)) * 1.6;
  const draw = () => {
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    ctx.translate(view.x, view.y); ctx.scale(view.k, view.k);
    const act = focus || hover; const nb = act ? adj.get(act.id) || new Set() : null;
    const ql = q.toLowerCase();
    const idx = new Map(nodes.map((n, i) => [n.id, n]));
    ctx.lineWidth = 1 / view.k;
    for (const l of g.links) { const a = idx.get(l.a), b = idx.get(l.b); if (!a || !b) continue; const on = act && (l.a === act.id || l.b === act.id); ctx.strokeStyle = on ? css('--accent') : css('--line-2'); ctx.globalAlpha = act && !on ? .15 : on ? .9 : .5; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke(); }
    ctx.globalAlpha = 1;
    for (const n of nodes) {
      const dim = (act && n !== act && !nb.has(n.id)) || (ql && !(n.e.n + n.e.j + n.e.a).toLowerCase().includes(ql));
      ctx.globalAlpha = dim ? .18 : 1;
      ctx.beginPath(); ctx.arc(n.x, n.y, radius(n), 0, 7); ctx.fillStyle = n.e.c || gcol[n.g] || css('--accent'); ctx.fill();
      ctx.strokeStyle = gcol[n.g] || css('--line-2'); ctx.lineWidth = 1.6 / view.k; ctx.stroke();
      if (!dim && (view.k > 1.3 || deg(n.id) > 6 || n === act || (nb && nb.has(n.id)) || ql)) { ctx.fillStyle = css('--ink'); ctx.font = `${n === act ? 700 : 500} ${12 / Math.max(1, view.k * .8)}px ${css('--f-ui')}`; ctx.textAlign = 'center'; ctx.fillText(n.e.n, n.x, n.y + radius(n) + 12 / Math.max(1, view.k * .8)); }
    }
    ctx.globalAlpha = 1;
  };
  let k = 0; const total = 320;
  const tick = () => { for (let i = 0; i < 4 && k < total; i++, k++) sim.step(1 - k / total); draw(); if (k < total) requestAnimationFrame(tick); };
  requestAnimationFrame(tick);
  const toWorld = (ev) => { const r = cv.getBoundingClientRect(); return { x: (ev.clientX - r.left - view.x) / view.k, y: (ev.clientY - r.top - view.y) / view.k }; };
  const hit = (ev) => { const p = toWorld(ev); let best = null, bd = 1e9; for (const n of nodes) { const d = (n.x - p.x) ** 2 + (n.y - p.y) ** 2; const r = radius(n) + 6 / view.k; if (d < r * r && d < bd) { bd = d; best = n; } } return best; };
  let drag = null, moved = false; const pts = new Map(); let pinch = null;
  cv.addEventListener('pointerdown', ev => { cv.setPointerCapture(ev.pointerId); pts.set(ev.pointerId, { x: ev.clientX, y: ev.clientY }); moved = false; if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch = { d: Math.hypot(a.x - b.x, a.y - b.y), k: view.k }; drag = null; } else drag = { x: ev.clientX, y: ev.clientY, vx: view.x, vy: view.y }; });
  cv.addEventListener('pointermove', ev => {
    if (pts.has(ev.pointerId)) pts.set(ev.pointerId, { x: ev.clientX, y: ev.clientY });
    if (pinch && pts.size === 2) { const [a, b] = [...pts.values()]; const d = Math.hypot(a.x - b.x, a.y - b.y); const nk = Math.max(.3, Math.min(5, pinch.k * d / pinch.d)); const r = cv.getBoundingClientRect(); const cx = (a.x + b.x) / 2 - r.left, cy = (a.y + b.y) / 2 - r.top; view.x = cx - (cx - view.x) * nk / view.k; view.y = cy - (cy - view.y) * nk / view.k; view.k = nk; moved = true; draw(); return; }
    if (drag) { const dx = ev.clientX - drag.x, dy = ev.clientY - drag.y; if (Math.abs(dx) + Math.abs(dy) > 3) moved = true; view.x = drag.vx + dx; view.y = drag.vy + dy; draw(); return; }
    const n = hit(ev); if (n !== hover) { hover = n; cv.style.cursor = n ? 'pointer' : 'grab'; draw(); }
  });
  const up = (ev) => { pts.delete(ev.pointerId); if (pts.size < 2) pinch = null; if (drag && !moved) { const n = hit(ev); if (n) { if (focus === n) location.hash = n.id; else { focus = n; draw(); toast(n.e.n + '：再點一次開啟'); } } else { focus = null; draw(); } } drag = null; };
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
  cv.addEventListener('wheel', ev => { ev.preventDefault(); const r = cv.getBoundingClientRect(); const cx = ev.clientX - r.left, cy = ev.clientY - r.top; const nk = Math.max(.3, Math.min(5, view.k * Math.exp(-ev.deltaY * .0015))); view.x = cx - (cx - view.x) * nk / view.k; view.y = cy - (cy - view.y) * nk / view.k; view.k = nk; draw(); }, { passive: false });
  input.addEventListener('input', () => { q = input.value.trim(); draw(); });
}

// ---------- keyboard ----------
document.addEventListener('keydown', (ev) => {
  if (pal) return;
  const tag = (ev.target.tagName || '').toLowerCase();
  const typing = tag === 'input' || tag === 'textarea' || ev.target.isContentEditable;
  if ((ev.key === 'k' && (ev.metaKey || ev.ctrlKey)) || (!typing && ev.key === '/')) { ev.preventDefault(); openPalette(); }
  else if (!typing && ev.key === 'Escape') closePop();
  else if (!typing && !ev.metaKey && !ev.ctrlKey && !ev.altKey) {
  }
});

// remember recently viewed entities for the palette
addEventListener('hashchange', () => { const r = parseHash(); if (r.v === 'ent' && ent(r.id)) { const rec = store.get('recent', []).filter(x => x !== r.id); rec.unshift(r.id); store.set('recent', rec.slice(0, 8)); } });

// ---------- boot ----------
async function boot() {
  shell();
  const main = h('main', { id: 'main' }); $('.bar').after(main);
  const foot = h('footer', { class: 'foot' }); main.after(foot);
  try { await loadMeta(); } catch (e) { main.innerHTML = `<div class="read empty"><p>資料載入失敗（${esc(e.message)}）。</p></div>`; return; }
  foot.innerHTML = S.meta.foot || '';
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  addEventListener('hashchange', onHash);
  S.lastHash = location.hash;
  await render();
  afterRender = null;
  const r = parseHash(); if (r.sec) document.getElementById('sec-' + r.sec)?.scrollIntoView();
  // warm the other script and common shards so switching is instant
  idle(() => { loadMeta(S.lang === 'hant' ? 'hans' : 'hant').catch(() => {}); ['timeline', 'home', 'glossary'].forEach(n => load(n).catch(() => {})); });
}
boot();
})();
