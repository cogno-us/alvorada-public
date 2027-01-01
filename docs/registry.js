// Searching works entirely in the browser. No search data leaves the page.
const names={type:'Case type',sectors:'Sector',applications:'Application',topics:'Governance topic',organizations:'Organization',technologies:'Technology',geography:'Geography',evidence:'Evidence basis',year:'Event year',status:'Case status'};
function matches(d,params){
  for(const [key,value] of params){
    if(!value)continue;
    if(key==='q'){
      if(!value.toLowerCase().trim().split(/\s+/).every(w=>d.index.includes(w)))return false;
    }else if(names[key]&&!d[key].includes(value))return false;
  }
  return true;
}
function init(){
  const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)];
  function trail(path,filtered){
    for(const a of all('.back')){a.href=path;a.textContent=filtered?'← Back to results':'← All cases'}
    for(const a of all('.case-path')){a.href=path;a.textContent=filtered?'Cases (your results)':'Cases'}
  }
  if(!$('.directory')){
    if(location.search)trail('cases.html'+location.search,true);
    return;
  }
  const box=$('#find'), offline=!!document.getElementById('cases.html'), base=offline?'#cases.html':'cases.html';
  const items=all('.entry').map(el=>{
    const d=JSON.parse(el.dataset.record);
    d.index=[el.textContent,...Object.values(d).flat()].join(' ').toLowerCase();
    return {el,d};
  });
  const facet=a=>[...new URLSearchParams(a.getAttribute('href').split('?')[1])];
  let filters=new URLSearchParams(); // Set by the links in a case's information panel
  function update(save=true){
    const params=new URLSearchParams(filters);
    if(box.value.trim())params.set('q',box.value.trim());
    const query=params.size?'?'+params:'';
    if(!offline)for(const a of all('.entry h2 a'))a.href=a.getAttribute('href').split('?')[0]+query;
    if(save){try{history.replaceState(null,'',base+query)}catch{}}
    trail(base+query,params.size>0);
    // Topic chips stay in place and turn black. Other filters come from case pages and get a chip of their own.
    for(const a of all('.directory a.chip')){
      const on=facet(a).every(([key,value])=>filters.get(key)===value);
      on?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current');
    }
    $('.chosen').replaceChildren(...[...filters].filter(([key])=>key!=='topics').map(([key,value])=>{
      const b=document.createElement('button');
      b.type='button';b.className='chip strong';b.textContent=value+' ×';b.setAttribute('aria-label','Clear '+names[key].toLowerCase()+': '+value);
      b.onclick=()=>{filters.delete(key);update();box.focus()};
      return b;
    }));
    let n=0;
    for(const {el,d} of items){el.hidden=!matches(d,params);if(!el.hidden)n++}
    $('output').textContent=n===items.length?n+' cases, newest event first':n+' of '+items.length+' cases';
    $('#empty').hidden=n>0;
  }
  function restore(query){
    const params=new URLSearchParams(query);
    box.value=params.get('q')||'';
    filters=new URLSearchParams([...params].filter(([key,value])=>names[key]&&value));
    update(false);
  }
  function route(){
    const [dest,query]=location.hash.slice(1).split('?');
    const target=document.getElementById(dest);
    const page=target?.closest('main>section')||document.getElementById('cases.html');
    for(const el of all('main>section'))el.hidden=el!==page;
    if(page.id==='cases.html')restore(query||'');
    document.title=page.querySelector('h1').textContent+' — Alvorada';
    if(target?.matches('li'))target.scrollIntoView();else window.scrollTo(0,0);
  }
  box.oninput=()=>update();
  $('.directory').addEventListener('click',event=>{
    const a=event.target.closest('a.chip');
    if(!a||event.metaKey||event.ctrlKey||event.shiftKey)return;
    event.preventDefault();
    for(const [key,value] of facet(a))filters.get(key)===value?filters.delete(key):filters.set(key,value);
    update();
  });
  if(offline){window.addEventListener('hashchange',route);route()}
  else{restore(location.search);window.addEventListener('pageshow',()=>restore(location.search))}
}
if(typeof document!=='undefined')init();
