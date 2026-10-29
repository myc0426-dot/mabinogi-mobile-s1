(() => {
  const $ = s => document.querySelector(s);
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const TYPE = {official:'官方轉載',media:'媒體',community:'社群整理',fanwiki:'粉絲 Wiki',unverified:'官方(未能讀取)'};
  let D, cat = '', q = '', type = '';

  fetch('data.json').then(r => r.json()).then(d => { D = d; init(); }).catch(e => {
    $('#list').innerHTML = '<p class="empty">無法載入 data.json,請用本機伺服器開啟(例:python3 -m http.server)。</p>';
  });

  function init() {
    const m = D.meta, c = m.confirmation;
    $('#subtitle').textContent = m.subtitle;
    $('#compiled').textContent = m.compiledDate;
    $('#disclaimer').textContent = m.disclaimer;
    $('#cf-what').textContent = c.what; $('#cf-date').textContent = c.date;
    $('#cf-range').textContent = c.seasonRange; $('#cf-basis').textContent = c.basis;
    $('#count-all').textContent = D.items.length; $('#count-src').textContent = D.sources.length;
    D.src = Object.fromEntries(D.sources.map(s => [s.id, s]));
    $('#unconfirmed').innerHTML = D.unconfirmed.map(u => `<li>${esc(u)}</li>`).join('');
    $('#sources').innerHTML = D.sources.map(s => `<li id="src-${s.id}"><span class="badge ${s.type}">${TYPE[s.type]}</span>${esc(s.title)}(${esc(s.date)})<br><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.url)}</a></li>`).join('');
    $('#q').addEventListener('input', e => { q = e.target.value.trim().toLowerCase(); render(); });
    $('#type').addEventListener('change', e => { type = e.target.value; render(); });
    render();
  }

  function match(it) {
    if (cat && it.cat !== cat) return false;
    if (type === 'unconfirmed' && !it.unconfirmed) return false;
    if (type && type !== 'unconfirmed' && !it.sources.some(s => D.src[s].type === type)) return false;
    if (!q) return true;
    const hay = [it.title, it.summary, it.ko, it.note, ...(it.details||[]), JSON.stringify(it.table||''), ...it.sources.map(s => D.src[s].title)].join(' ').toLowerCase();
    return q.split(/\s+/).every(w => hay.includes(w));
  }
  const hl = s => { let t = esc(s); if (!q) return t; q.split(/\s+/).filter(Boolean).forEach(w => { t = t.replace(new RegExp(w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'gi'), m => `<mark>${m}</mark>`); }); return t; };

  function card(it) {
    const tbl = it.table ? `<details><summary>表格</summary><table><tr>${it.table.head.map(h=>`<th>${esc(h)}</th>`).join('')}</tr>${it.table.rows.map(r=>`<tr>${r.map(c=>`<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</table></details>` : '';
    const det = it.details.length ? `<ul>${it.details.map(d=>`<li>${hl(d)}</li>`).join('')}</ul>` : '';
    const srcs = it.sources.map(id => { const s = D.src[id]; return `<div><span class="badge ${s.type}">${TYPE[s.type]}</span><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a> <span class="date">(${esc(s.date)})</span></div>`; }).join('');
    return `<article class="item${it.unconfirmed?' unc':''}" id="${it.id}">
      <div class="top">${it.unconfirmed?'<span class="badge unc">未確認</span>':''}<span class="date">📅 ${esc(it.date || '日期未確認')}</span></div>
      <h3>${hl(it.title)}</h3>
      ${it.ko ? `<div class="ko">韓文原名/關鍵字:${hl(it.ko)}</div>` : ''}
      <p>${hl(it.summary)}</p>${det}${tbl}
      ${it.note ? `<div class="note">${esc(it.note)}</div>` : ''}
      <div class="srcs">來源:${srcs}</div></article>`;
  }

  function render() {
    const shown = D.items.filter(match);
    const counts = {}; D.items.filter(it => { const c = cat; cat = ''; const r = match(it); cat = c; return r; }).forEach(it => counts[it.cat] = (counts[it.cat]||0)+1);
    const all = Object.values(counts).reduce((a,b)=>a+b,0);
    $('#cats').innerHTML = `<button data-c="" class="${cat?'':'on'}">全部<span class="n">${all}</span></button>` +
      D.categories.map(c => `<button data-c="${c.id}" class="${cat===c.id?'on':''}">${c.icon} ${esc(c.name)}<span class="n">${counts[c.id]||0}</span></button>`).join('');
    $('#cats').querySelectorAll('button').forEach(b => b.onclick = () => { cat = b.dataset.c; render(); });
    $('#result-info').textContent = `顯示 ${shown.length} / ${D.items.length} 項` + (q ? `(關鍵字:「${q}」)` : '');
    const html = D.categories.map(c => {
      const its = shown.filter(i => i.cat === c.id);
      if (!its.length) return '';
      return `<section id="cat-${c.id}"><div class="cat-head"><h2>${c.icon} ${esc(c.name)}</h2><p>${esc(c.desc)}</p></div><div class="grid">${its.map(card).join('')}</div></section>`;
    }).join('');
    $('#list').innerHTML = html || '<p class="empty">找不到符合的項目,換個關鍵字試試。</p>';
  }
})();
