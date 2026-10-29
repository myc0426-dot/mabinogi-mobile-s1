const TABS=[["rune","符文"],["gear","裝備/強化"],["craft","製作/加工"],["mat","材料/交換"],["skill","聖騎士/技能"],["drop","地城掉落"],["fashion","時裝/坐騎"]];
let DB,tab="rune";const $=s=>document.querySelector(s);
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
fetch("data.json").then(r=>r.json()).then(d=>{DB=d;init()}).catch(e=>{$("#list").innerHTML='<p class="empty">讀不到 data.json。請用 python3 -m http.server 開啟。</p>'});
function init(){
 const cnt=t=>DB.items.filter(i=>i.tab==t).length;
 $("#stats").innerHTML=TABS.map(([k,n])=>`<span>${n} ${cnt(k)}</span>`).join("");
 $("#tabs").innerHTML=TABS.map(([k,n])=>`<button data-t="${k}">${n} <small>${cnt(k)}</small></button>`).join("");
 $("#tabs").onclick=e=>{const b=e.target.closest("button");if(!b)return;tab=b.dataset.t;$("#fSlot").value=$("#fType").value="";fillFilters();render()};
 ["q","fCls","fSlot","fType","fUnc","fTr"].forEach(id=>$("#"+id).addEventListener("input",render));
 $("#timeline").innerHTML=DB.timeline.map(t=>`<li><time>${t.date}</time>${esc(t.text)}</li>`).join("");
 $("#sources").innerHTML=Object.values(DB.sources).map(s=>`<li><a href="${s.url}" target="_blank" rel="noopener">${esc(s.title)}</a>(${s.date})</li>`).join("");
 const h=location.hash.slice(1);if(TABS.some(t=>t[0]==h))tab=h;
 fillFilters();render();
}
function opts(sel,vals,label){const cur=sel.value;sel.innerHTML=`<option value="">${label}</option>`+[...vals].sort().map(v=>`<option>${esc(v)}</option>`).join("");if([...vals].includes(cur))sel.value=cur}
function fillFilters(){
 document.querySelectorAll("#tabs button").forEach(b=>b.classList.toggle("on",b.dataset.t==tab));location.hash=tab;
 const its=DB.items.filter(i=>i.tab==tab);
 opts($("#fCls"),new Set(its.flatMap(i=>i.cls)),"全部職業");
 opts($("#fSlot"),new Set(its.map(i=>i.slot)),"全部部位/設施");
 opts($("#fType"),new Set(its.map(i=>i.type)),"全部類型");
}
function render(){
 const q=$("#q").value.trim().toLowerCase(),c=$("#fCls").value,s=$("#fSlot").value,t=$("#fType").value,u=$("#fUnc").checked,r=$("#fTr").value;
 const its=DB.items.filter(i=>i.tab==tab&&(!c||i.cls.includes(c)||(c&&i.cls.includes("全職業")))&&(!s||i.slot==s)&&(!t||i.type==t)&&(!u||i.unconfirmed.length)&&(!r||(r=="tw"?!i.tw_pending:i.tw_pending))
  &&(!q||[i.name,i.name_ko,i.ko_text,i.effect,i.obtain,i.type,i.slot,...i.cls].join(" ").toLowerCase().includes(q)));
 $("#count").textContent=`${its.length} 筆`;
 $("#trstat").textContent=`全站 ${DB.items.length} 筆:台服官方譯名 ${DB.items.filter(i=>!i.tw_pending&&i.tr!="none").length}、台版譯名未定 ${DB.items.filter(i=>i.tw_pending).length}`;
 $("#list").innerHTML=its.length?its.map(card).join(""):'<p class="empty">沒有符合條件的項目</p>';
}
const TRB={tw:'<span class="t tw">台服官方譯名</span>',twlow:'<span class="t tw">沿用台服名</span>',pc:'<span class="t pend">台版譯名未定</span>',tbd:'<span class="t pend">台版譯名未定</span>'};
function card(i){
 const g=/神話/.test(i.grade)?"myth":/傳說/.test(i.grade)?"leg":"";
 const src=i.src.map(k=>DB.sources[k]).map(s=>`<a href="${s.url}" target="_blank" rel="noopener">${esc(s.title.split(":")[0])}</a>`).join("");
 return `<article class="card ${g}"><h3>${esc(i.name)}${i.name_ko?` <small class="ko" lang="ko">${esc(i.name_ko)}</small>`:""}</h3>
 <div class="trb">${TRB[i.tr]||""}</div>
 <div class="badges"><span class="b ${g?"g-"+g:""}">${esc(i.grade)}</span><span class="b">${esc(i.slot)}</span><span class="b">${esc(i.type)}</span>${i.cls.map(x=>`<span class="b cls">${esc(x)}</span>`).join("")}</div>
 <p class="eff">${esc(i.effect)}</p>
 <p class="obt"><b>取得:</b>${esc(i.obtain)}</p>
 ${i.tr_note&&i.tr_note.length?`<p class="trn">${i.tr_note.map(x=>`譯註:${esc(x)}`).join("<br>")}</p>`:""}
 ${i.unconfirmed.length?`<p class="obt">${i.unconfirmed.map(x=>`<span class="unc">未確認:${esc(x)}</span>`).join("")}</p>`:""}
 ${i.img?`<p class="src"><a href="${i.img}" target="_blank" rel="noopener">🖼 原站圖片連結</a></p>`:""}
 <div class="src">來源:${src}</div></article>`;
}
