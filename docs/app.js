'use strict';
const $ = id => document.getElementById(id);
$('menu').onclick=()=> $('menu').setAttribute('aria-expanded',$('nav').classList.toggle('open'));
const matches=(s,q)=>q.toLowerCase().trim().split(/\s+/).every(w=>s.toLowerCase().includes(w));
const tally=n=>$('count').textContent=n ? n+' result'+(n===1?'':'s') : 'No matches. Try a different term.';
if($('filter')){
  const filter=()=>{
    let n=0;
    for(const x of $('rows').children){
      const mode=$('status')?.value || 'All';
      x.hidden=!matches(x.textContent,$('filter').value) || (mode!=='All'&&mode!==x.dataset.status);
      if(!x.hidden) n++;
    }
    tally(n);
  };
  $('filter').oninput=filter;
  if($('status')) $('status').onchange=filter;
  filter();
}
if($('query')){
  $('count').textContent='Loading the index…';
  fetch('../index.json').then(r=>r.json()).then(pages=>{
    const run=()=>{
      const q=$('query').value.trim();
      const results=pages.filter(([k,t,d,c,s])=>matches([t,d,c,s].join(' '),q))
        .sort((a,b)=>Number(matches(b[1],q))-Number(matches(a[1],q)));
      $('matches').replaceChildren();
      tally(results.length);
      for(const [k,t,d,c,s] of results){
        const a=document.createElement('a');
        a.className='row';
        a.href=c.startsWith('Source ·')?s:'../'+(k?k+'/':'');
        a.innerHTML='<small></small><span><strong></strong><span></span></span><b>↗</b>';
        a.querySelector('small').textContent=c;
        a.querySelector('strong').textContent=t;
        a.querySelector('span span').textContent=d;
        $('matches').append(a);
      }
    };
    $('query').oninput=run;
    run();
  }).catch(()=>$('count').textContent='Could not load the index. Browse the Library or reload the page.');
}
const g=$('gradient');
if(g){
  const fmt=x=>x.toLocaleString('en',{maximumSignificantDigits:5});
  const update=()=>{
    let rows=[],ratios=[];
    for(const f of g.querySelectorAll('fieldset')){
      const [d,c]=Array.from(f.querySelectorAll('input'),el=>el.valueAsNumber);
      if(!(d>0 && c>=0 && c<=d && Number.isFinite(d))){
        $('result').textContent='Enter positive exposure for each period and net loss averted between zero and exposure.';return;
      }
      const r=c/d;
      ratios.push(r);
      rows.push('<p>'+f.querySelector('legend').textContent+' · '+fmt(r*100)+'% coverage<meter max="1" value="'+r+'">'+fmt(r*100)+'%</meter>Residual loss '+fmt(d-c)+'</p>');
    }
    const [a,b]=ratios;
    const delta=Math.log(b)-Math.log(a);
    const note=!a||!b?'Undefined with zero coverage':fmt(delta)+' · Coverage '+(a===b?'held steady':b>a?'rose':'fell');
    $('result').innerHTML=rows.join('')+'<b>Gradient</b> &nbsp; '+note;
  };
  g.oninput=update;
  g.onreset=()=>requestAnimationFrame(update);
  update();
}
const diag=$('diagnostic');
if(diag){
  diag.onchange=diag.onreset=()=>$('result').replaceChildren();
  diag.onsubmit=e=>{
    e.preventDefault();
    const next=[];
    for(const f of diag.querySelectorAll('fieldset')){
      const v=f.querySelector(':checked').value;
      if(v!=='Demonstrated') next.push('<p><b>'+v+'</b> · '+f.dataset.action+'</p>');
    }
    $('result').innerHTML='<h3>Next steps</h3>'+(next.join('')||'You reported evidence for all six checks. Repeat under peak demand with a different reviewer and compare outcomes.');
    $('result').focus();
  };
}
