// Adds the Menu button used on small screens. Without this script all links stay visible.
(function(){
  const nav=document.querySelector('nav.idx');
  if(!nav)return;
  const button=document.createElement('button');
  button.type='button';
  button.className='menu-button';
  button.textContent='Menu';
  nav.id='site-menu';
  button.setAttribute('aria-controls','site-menu');
  const set=open=>button.setAttribute('aria-expanded',open);
  set(false);
  button.addEventListener('click',()=>set(button.getAttribute('aria-expanded')!=='true'));
  for(const el of [button,nav])el.addEventListener('keydown',event=>{
    if(event.key==='Escape'&&button.getAttribute('aria-expanded')==='true'&&button.offsetParent){set(false);button.focus()}
  });
  nav.before(button);
})();
