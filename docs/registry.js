// Filtering works entirely in the browser. No search data leaves the page.
function prepare(d, text) {
  d.index=[text,d.text,...Object.values(d).flat()].join(' ').toLowerCase();
  return d;
}
function matches(d, params, skip) {
  for (const [key,value] of params) {
    if (!value || key===skip || key==='sort') continue;
    if (key==='q') {
      if (!value.toLowerCase().trim().split(/\s+/).every(w=>d.index.includes(w))) return false;
    } else if (Array.isArray(d[key]) && !d[key].includes(value)) return false;
  }
  return true;
}
function compare(a,b,sort) {
  const byID=a.id.localeCompare(b.id,'en',{numeric:true});
  if(sort==='start')return b.start.localeCompare(a.start)||byID;
  if(sort==='oldest')return a.start.localeCompare(b.start)||byID;
  if(sort==='updated')return b.updated.localeCompare(a.updated)||byID;
  return byID;
}
function init(){
  const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)];
  if(!$('.directory')){
    if(location.search)for(const a of all('.back')){
      a.href='cases.html'+location.search;
      a.textContent='← Back to results';
    }
    if(location.search)for(const a of all('.case-path')){
      a.href='cases.html'+location.search;
      a.textContent='Cases (your results)';
    }
    return;
  }
  const box=$('.find input'), order=$('#sort'), fields=all('[data-key]'), list=$('#entries');
  const items=all('.entry').map(el=>({el,d:prepare(JSON.parse(el.dataset.record),el.textContent)}));
  const offline=!!document.getElementById('cases.html');
  const base=offline?'#cases.html':'cases.html';
  
  function update(save=true){
    const params=new URLSearchParams();
    if(box.value.trim())params.set('q',box.value.trim());
    for(const f of fields)if(f.value)params.set(f.dataset.key,f.value);
    if(order.value!=='id')params.set('sort',order.value);
    const path=base+(params.size?'?'+params:'');
    
    if(!offline)for(const a of all('.entry a[href^="AC-"]')){
      a.href=a.getAttribute('href').split('?')[0]+(params.size?'?'+params:'');
    }
    if(save){try{history.replaceState(null,'',path)}catch{}}
    for(const link of all('.back')){
      link.href=path;
      link.textContent=params.size?'← Back to results':'← All cases';
    }
    for(const link of all('.case-path')){
      link.href=path;
      link.textContent=params.size?'Cases (your results)':'Cases';
    }
    const badges=$('.chosen');
    badges.replaceChildren();
    for(const f of fields){
      const k=f.dataset.key;
      const counts=new Map();
      for(const {d} of items)if(matches(d,params,k)){
        for(const v of d[k])counts.set(v,(counts.get(v)||0)+1);
      }
      for(const op of f.options)if(op.value){
        const n=counts.get(op.value)||0;
        op.textContent=op.value+' ('+n+')';
        op.disabled=n===0&&!op.selected;
      }
      if(f.value){
        const b=document.createElement('button');
        b.type='button';b.textContent=f.value+' ×';b.setAttribute('aria-label','Remove '+f.value);
        b.onclick=()=>{f.value='';update();box.focus()};badges.append(b);
      }
    }
    let n=0;
    items.sort((a,b)=>compare(a.d,b.d,order.value));
    for(const {el,d} of items){
      el.hidden=!matches(d,params);list.append(el);if(!el.hidden)n++;
    }
    $('output').textContent=n===items.length?n+' cases':n+' of '+items.length+' cases';
    $('#empty').hidden=n>0;
    $('#clear').disabled=!params.size;
  }
  function restore(query){
    const params=new URLSearchParams(query);
    box.value=params.get('q')||'';
    order.value=params.get('sort')||'id';if(!order.value)order.value='id';
    for(const f of fields)f.value=params.get(f.dataset.key)||'';
    if(all('.extra select').some(el=>el.value))$('details').open=true;
    update(false);
  }
  function route(){
    const [dest,query]=location.hash.slice(1).split('?');
    const target=document.getElementById(dest);
    const page=target?.closest('main>section')||document.getElementById('cases.html');
    for(const el of all('main>section'))el.hidden=el!==page;
    if(page.id==='cases.html') restore(query||'');
    document.title=page.querySelector('h1').textContent+' — Alvorada';
    if(target?.matches('li'))target.scrollIntoView();else window.scrollTo(0,0);
  }
  function reset(){box.value='';for(const f of fields)f.value='';order.value='id';update();box.focus()}
  $('#clear').onclick=$('#empty button').onclick=reset;
  box.oninput=()=>update();
  for(const f of [...fields,order])f.onchange=()=>update();
  if(offline){window.addEventListener('hashchange',route);route()}
  else {restore(location.search);window.addEventListener('pageshow',()=>restore(location.search))}
}
if(typeof document!=='undefined')init();
