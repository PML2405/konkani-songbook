'use strict';
const $=s=>document.querySelector(s), root=document.documentElement;
const get=(k,def)=>{try{return JSON.parse(localStorage.getItem('konkani:'+k))??def}catch{return def}};
const save=(k,v)=>{try{localStorage.setItem('konkani:'+k,JSON.stringify(v))}catch{}};
let tm;
function message(s){$('#msg').textContent=s;clearTimeout(tm);tm=setTimeout(()=>$('#msg').textContent='',2200)}
function setTheme(light){root.classList.toggle('light',light);$('#theme').setAttribute('aria-label',light?'Switch to dark mode':'Switch to light mode');$('meta[name=theme-color]').content=light?'#fdfaf2':'#091721';save('light',light)}
setTheme(get('light',false));
$('#theme').onclick=()=>setTheme(!root.classList.contains('light'));
$('#share').onclick=async()=>{
 const url=location.href;
 try{if(navigator.share){await navigator.share({title:document.title,url});return}
 await navigator.clipboard.writeText(url);message('Link copied')}
 catch(e){if(e.name!=='AbortError')prompt('Copy this link',url)}
};
let favourites=new Set(get('saved',[])),onlySaved=false;
const favs=[...document.querySelectorAll('.fav')];
function refresh(){
 for(const f of favs){
 const on=favourites.has(f.dataset.id);f.setAttribute('aria-pressed',String(on));
 const name=f.closest('li')?.querySelector('h3').textContent||$('h1').textContent;
 f.setAttribute('aria-label',on?'Remove '+name+' from favourites':'Save '+name+' to favourites');
 }
 if(!$('#list'))return;
 const search=$('#query').value.toLowerCase().trim();let count=0;
 for(const li of document.querySelectorAll('#list li')){
 li.hidden=!li.textContent.toLowerCase().includes(search)||(onlySaved&&!favourites.has(li.querySelector('.fav').dataset.id));
 if(!li.hidden)count++;
 }
 $('#all').setAttribute('aria-pressed',String(!onlySaved));$('#saved').setAttribute('aria-pressed',String(onlySaved));
 $('#count').textContent=count+(count===1?' song':' songs');
 $('#empty').hidden=count>0;$('#empty').textContent=onlySaved&&!favourites.size?'Tap the heart beside a song to save it here.':'No songs found. Try another title or singer.';
}
for(const f of favs)f.onclick=()=>{let id=f.dataset.id;
 if(favourites.has(id)){favourites.delete(id);message('Removed from favourites')}else{favourites.add(id);message('Saved on this device')}
 save('saved',[...favourites]);refresh()};
if($('#list')){
 $('#query').oninput=refresh;$('#all').onclick=()=>{onlySaved=false;refresh()};$('#saved').onclick=()=>{onlySaved=true;refresh()};
}
refresh();
addEventListener('pageshow',()=>{favourites=new Set(get('saved',[]));setTheme(get('light',false));refresh()});
if($('.reader')){
 const video=$('#video'),play=$('#play'),id=$('.reader').dataset.video;
 let size=get('font',21);
 function resize(v){size=Math.max(17,Math.min(35,v));root.style.setProperty('--size',size+'px');$('#more').disabled=size>=35;$('#less').disabled=size<=17;save('font',size)}
 resize(size);$('#more').onclick=()=>resize(size+2);$('#less').onclick=()=>resize(size-2);
 function toggle(start,link){
 const active=start!==null;
 video.replaceChildren();video.hidden=!active;
 play.querySelector('span').textContent=active?'Close video':'Play song';
 play.querySelector('svg').style.display=active?'none':'';
 play.setAttribute('aria-expanded',String(active));$('.row.selected')?.classList.remove('selected');
 if(active){
 const frame=document.createElement('iframe');frame.title=$('h1').textContent+' on YouTube';frame.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';frame.allowFullscreen=true;frame.referrerPolicy='strict-origin-when-cross-origin';
 frame.src='https://www.youtube-nocookie.com/embed/'+id+'?playsinline=1&rel=0&autoplay=1&start='+start;
 video.append(frame);$('.external').href='https://youtu.be/'+id+'?t='+start;
 if(link){const row=link.closest('.row');row.classList.add('selected');
 requestAnimationFrame(()=>{const dock=$('.dock');if(getComputedStyle(dock).position==='sticky')scrollBy(0,row.getBoundingClientRect().top-dock.getBoundingClientRect().bottom-14);else dock.scrollIntoView()})}
 }else $('.external').href='https://youtu.be/'+id;
 }
 play.onclick=()=>toggle(video.hidden?0:null);
 document.querySelectorAll('.stamp').forEach(link=>link.onclick=e=>{if(e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();toggle(Number(link.dataset.sec),link)});
}
