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
 const video=$('#video'),play=$('#play');
 let size=get('font',21);
 function resize(v){size=Math.max(17,Math.min(35,v));root.style.setProperty('--size',size+'px');$('#more').disabled=size>=35;$('#less').disabled=size<=17;save('font',size)}
 resize(size);$('#more').onclick=()=>resize(size+2);$('#less').onclick=()=>resize(size-2);
 const player=$('#recording'),dock=$('.dock'),external=$('.external');
 const stamps=Array.from(document.querySelectorAll('.row[data-sec]'));
 const source=player.dataset.src;
 const medium=player.tagName==='AUDIO'?'audio':'video';
 for(const alternate of document.querySelectorAll('.versions a:not([aria-current])')){
  alternate.addEventListener('click',e=>{
   if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
   const url=new URL(alternate.href);
   url.hash=video.hidden||player.ended?'':'t='+Math.floor(pending??player.currentTime);
   alternate.href=url.href;
   player.pause();
  });
 }
 $('.versions a[aria-current]')?.addEventListener('click',e=>e.preventDefault());
 let pending=null,selected=null,request=0;
 function mark(link){
  if(link===selected)return;
  selected?.classList.remove('selected');
  selected?.removeAttribute('aria-current');
  selected=link;
  link?.classList.add('selected');
  link?.setAttribute('aria-current','true');
 }
 function showPlayer(open){
  video.hidden=!open;
  play.querySelector('span').textContent=open?'Close '+medium:'Play song';
  play.querySelector('svg').style.display=open?'none':'';
  play.setAttribute('aria-expanded',String(open));
 }
 function seekWhenReady(){
  if(pending===null||player.readyState<1)return;
  const target=pending;
  player.currentTime=target;
  pending=null;
 }
 player.addEventListener('loadedmetadata',seekWhenReady);
 player.addEventListener('timeupdate',()=>{
  if(video.hidden||player.seeking||pending!==null)return;
  let active=null;
  for(const stamp of stamps){
   if(Number(stamp.dataset.sec)>player.currentTime+.04)break;
   active=stamp;
  }
  if(active!==selected){mark(active);if(active)reveal(active,true)}
 });
 player.addEventListener('error',()=>{
  if(!video.hidden)message('Unable to load the recording. Try the direct file link.');
 });
 function reveal(row,follow=false){
  requestAnimationFrame(()=>{
   if(video.hidden||selected!==row)return;
   const sticky=getComputedStyle(dock).position==='sticky';
   const top=sticky?dock.getBoundingClientRect().bottom+12:12;
   const bottom=(window.visualViewport?.height||innerHeight)-16;
   const rect=row.getBoundingClientRect();
   const space=Math.max(0,bottom-top-rect.height);
   // Leave room for the next line, without moving the page on every timeupdate.
   if(rect.top>=top&&rect.bottom<=bottom-Math.min(56,space/3))return;
   const target=top+Math.min(96,space*.22);
   const smooth=follow&&!matchMedia('(prefers-reduced-motion: reduce)').matches;
   window.scrollBy({top:rect.top-target,behavior:smooth?'smooth':'instant'});
  });
 }
 function refit(){if(selected&&!video.hidden)reveal(selected)}
 window.addEventListener('resize',refit);
 window.visualViewport?.addEventListener('resize',refit);
 $('#less').addEventListener('click',refit);
 $('#more').addEventListener('click',refit);
 function playFrom(seconds,link){
  const token=++request;
  showPlayer(true);
  mark(link);
  external.href=source+'#t='+seconds;
  external.setAttribute('aria-label','Open '+medium+' at '+(link?.querySelector('.stamp').textContent||Math.floor(seconds/60)+':'+String(seconds%60).padStart(2,'0')));
  pending=seconds;
  // Prepare a timestamp even when the browser asks for a separate play tap.
  player.preload='metadata';
  if(!player.hasAttribute('src')||player.error)player.src=source;
  seekWhenReady();
  // Call play during the tap for iOS, even when metadata is still loading.
  player.play().catch(error=>{
   if(token===request&&error.name!=='AbortError'&&!player.error)message('Press play on the player to continue.');
  });
  if(link)reveal(link);
 }
 play.onclick=()=>{
  if(video.hidden){playFrom(Number(player.dataset.start || 0),null);return}
  ++request;pending=null;player.pause();showPlayer(false);mark(null);
  external.href=source;external.setAttribute('aria-label','Open '+medium+' file');
 };
 for(const link of stamps){
  link.onclick=e=>{
   if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
   e.preventDefault();playFrom(Number(link.dataset.sec),link);
  };
 }
 function openTimestamp(){
  const match=location.hash.match(/^#t=(\d+)$/);
  if(!match)return;
  // Older PDFs can point to a time between two revised lyric cues.
  const seconds=Number(match[1]);
  if(seconds>=Number(player.dataset.duration))return;
  const link=stamps.filter(a=>Number(a.dataset.sec)<=seconds).pop();
  playFrom(seconds,link||null);
 }
 window.addEventListener('hashchange',openTimestamp);
 openTimestamp();
}
