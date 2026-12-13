document.documentElement.classList.add('js');
(function(){
var btn=document.querySelector('.menu-btn'),nav=document.getElementById('nav');
btn&&btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
document.querySelectorAll('.sub-toggle').forEach(function(b){b.addEventListener('click',function(e){var li=b.parentNode,o=!li.classList.contains('open');document.querySelectorAll('.has-sub.open').forEach(function(x){x.classList.remove('open');x.firstChild.setAttribute('aria-expanded','false')});if(o){li.classList.add('open');b.setAttribute('aria-expanded','true')}e.stopPropagation()})});
document.addEventListener('click',function(e){if(!e.target.closest('.has-sub'))document.querySelectorAll('.has-sub.open').forEach(function(x){x.classList.remove('open')})});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){document.querySelectorAll('.has-sub.open').forEach(function(x){x.classList.remove('open')})}});
document.querySelectorAll('.to-top').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();window.scrollTo({top:0,behavior:'smooth'})})});
var y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
// forms -> mailto
document.querySelectorAll('form.form').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var ok=true,body=[];
f.querySelectorAll('input,textarea').forEach(function(i){i.removeAttribute('aria-invalid');if(i.required&&!i.value.trim()){i.setAttribute('aria-invalid','true');ok=false}
if(i.type==='email'&&i.value&&!/^\S+@\S+\.\S+$/.test(i.value)){i.setAttribute('aria-invalid','true');ok=false}
if(i.type==='checkbox'){if(i.checked)body.push(i.parentNode.textContent.trim())}else if(i.value){body.push(i.closest('label').firstChild.textContent.replace(' *','')+': '+i.value)}});
var n=f.querySelector('.form-note');if(!ok){n.textContent='Please complete the highlighted fields.';f.querySelector('[aria-invalid]').focus();return}
location.href='mailto:admissions@sunningdaleschool.co.uk?subject='+encodeURIComponent(f.dataset.subject)+'&body='+encodeURIComponent(body.join('\n'));n.textContent='Thank you. Your email app should now open with your message ready to send.'})});
// calendar
var mons=['January','February','March','April','May','June','July','August','September','October','November','December'],dows=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
function evs(el){try{return JSON.parse(el.querySelector('.cal-data').textContent).map(function(x){var t=x[1].replace(/&amp;/g,'&');return{d:new Date(+x[0].slice(0,4),+x[0].slice(4,6)-1,+x[0].slice(6,8)),k:x[0],t:t,term:/^Term (Begins|Ends)/.test(t),leave:/^(Long Leave|Weekend)/.test(t)}})}catch(e){return[]}}
function td(el,tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;el.appendChild(e);return e}
var c=document.querySelector('.calendar');
if(c){var E=evs(c),now=new Date(),first=new Date(2026,11,1),N=12,idx=(now.getFullYear()-first.getFullYear())*12+now.getMonth()-first.getMonth();idx=Math.max(0,Math.min(N-1,idx));
var g=c.querySelector('.cal-grid'),lst=c.querySelector('.cal-list'),sel=c.querySelector('.cal-sel'),em=c.querySelector('.cal-empty'),kind=c.dataset.kind;
for(var i=0;i<N;i++){var m=new Date(2026,11+i,1);var o=td(sel,'option',null,mons[m.getMonth()]+' '+m.getFullYear());o.value=i}
function draw(){var m=new Date(2026,11+idx,1),y=m.getFullYear(),mo=m.getMonth();sel.value=idx;g.innerHTML='';lst.innerHTML='';
dows.forEach(function(x){td(g,'div','cal-dow',x.slice(0,3))});
var lead=(m.getDay()+6)%7,days=new Date(y,mo+1,0).getDate(),cells=Math.ceil((lead+days)/7)*7,cnt=0;
for(var i=0;i<cells;i++){var dn=i-lead+1,cell=td(g,'div','cal-day'+(dn<1||dn>days?' out':'')+(Math.floor(i/7)%2?' wk':''));
if(dn>=1&&dn<=days){var dt=new Date(y,mo,dn),isT=dt.toDateString()===now.toDateString();if(isT)cell.classList.add('today');td(cell,'b',null,dn);
var day=E.filter(function(e){return e.d.getTime()===dt.getTime()});
day.forEach(function(e){cnt++;td(cell,'span','cal-ev'+(e.term?' term':e.leave?' leave':''),e.t);var li=td(lst,'li',e.term?'term':'');td(li,'b',null,dows[(dt.getDay()+6)%7]+' '+dn+' '+mons[mo]);td(li,'span',null,e.t)})}}
em.hidden=cnt>0;em.textContent='No '+(kind==='events'?'events':'fixtures')+' are listed for '+mons[mo]+' '+y+'.';
c.querySelector('.cal-prev').disabled=idx===0;c.querySelector('.cal-next').disabled=idx===N-1}
c.querySelector('.cal-prev').onclick=function(){if(idx>0){idx--;draw()}};c.querySelector('.cal-next').onclick=function(){if(idx<N-1){idx++;draw()}};sel.onchange=function(){idx=+sel.value;draw()};draw()}
// upcoming (home)
var up=document.querySelector('.upcoming');if(up){var UE=evs(up),t0=new Date();t0.setHours(0,0,0,0);var nx=UE.filter(function(e){return e.d>=t0&&!/^(Weekend|Long Leave)/.test(e.t)}).slice(0,5),ul=up.querySelector('.upcoming-list');
if(!nx.length)nx=UE.filter(function(e){return e.d>=t0}).slice(0,5);
nx.forEach(function(e){var li=td(ul,'li');var dd=td(li,'b',null,e.d.getDate()+' '+mons[e.d.getMonth()].slice(0,3));td(li,'span',null,e.t)});if(!nx.length)up.querySelector('.upcoming-list').remove()}
// hide photo placeholders if a remote photo cannot be loaded
document.querySelectorAll('.ph').forEach(function(el){var m=/url\(["']?([^"')]+)/.exec(el.getAttribute('style')||'');if(!m)return;var i=new Image();i.onload=function(){el.classList.add('ok')};i.onerror=function(){el.classList.add('noimg')};i.src=m[1]});
setTimeout(function(){var g=document.querySelector('.gallery');if(g&&g.querySelectorAll('.ok').length<3)g.hidden=true},2500);
})();

(function(){var v=document.querySelector('.hero-video');if(!v)return;if(!window.matchMedia('(min-width:921px)').matches||window.matchMedia('(prefers-reduced-motion:reduce)').matches)return;v.src=v.dataset.src;v.addEventListener('playing',function(){v.classList.add('on')});v.play&&v.play().catch(function(){})})();

/* ---- motion, hero slideshow, search, collapsing ---- */
(function(){
var RM=window.matchMedia('(prefers-reduced-motion:reduce)').matches,$=function(s,r){return[].slice.call((r||document).querySelectorAll(s))};
var EASE='cubic-bezier(.2,.7,.2,1)';
// smooth collapse / expand
function slide(el,open,done){if(RM||!el.animate){done&&done();return}
var h=el.getBoundingClientRect().height,oldOverflow=el.style.overflow,oldBox=el.style.boxSizing;
el.style.boxSizing='border-box';el.style.overflow='hidden';
var a=el.animate([{height:(open?0:h)+'px',opacity:open?0:1},{height:(open?h:0)+'px',opacity:open?1:0}],{duration:360,easing:EASE});
var finished=false;function finish(){if(finished)return;finished=true;el.style.overflow=oldOverflow;el.style.boxSizing=oldBox;done&&done()}
a.onfinish=finish;a.oncancel=finish}
$('details').forEach(function(d){var s=d.querySelector('summary'),c=d.querySelector('summary ~ *');if(!s||!c)return;
if(d.classList.contains('person')){
 var panel=c;
 function animateStaff(open){
  if(d.dataset.animating)return;
  d.dataset.animating='1';
  if(RM||!panel.animate){
   if(!open)d.open=false;else d.open=true;
   delete d.dataset.animating;return;
  }
  panel.style.boxSizing='border-box';
  panel.style.overflow='hidden';
  panel.style.willChange='height,opacity,transform';
  var from,to;
  if(open){
   d.open=true;
   panel.style.height='auto';
   panel.style.opacity='0';
   to=panel.getBoundingClientRect().height;
   panel.style.height='0px';
   panel.offsetHeight;
   from=0;
  }else{
   from=panel.getBoundingClientRect().height;
   panel.style.height=from+'px';
   panel.offsetHeight;
   to=0;
  }
  var animation=panel.animate(
   [{height:from+'px',opacity:open?0:1,transform:open?'translateY(-9px)':'translateY(0)'},
    {height:to+'px',opacity:open?1:0,transform:open?'translateY(0)':'translateY(-9px)'}],
   {duration:420,easing:EASE}
  );
  var finished=false;
  function finish(){
   if(finished)return;finished=true;
   if(!open)d.open=false;
   panel.style.height='';panel.style.opacity='';panel.style.overflow='';
   panel.style.boxSizing='';panel.style.willChange='';
   delete d.dataset.animating;
  }
  animation.onfinish=finish;
  animation.oncancel=finish;
 }
 s.addEventListener('click',function(e){
  e.preventDefault();
  animateStaff(!d.open);
 });
 return;
}
s.addEventListener('click',function(e){e.preventDefault();if(d.dataset.busy)return;d.dataset.busy=1;
if(!d.open){d.open=true;slide(c,true,function(){delete d.dataset.busy})}else{slide(c,false,function(){d.open=false;delete d.dataset.busy})}})});
// header shadow once scrolled
var hd=document.querySelector('.site-header');
// parallax: hero photo moves slower than the page, gallery tiles drift at different speeds
var heroes=$('.hero,.page-hero'),tiles=$('.gallery .g'),tick=false;
function par(){tick=false;var y=window.pageYOffset;if(hd)hd.classList.toggle('stuck',y>8);
if(RM)return;heroes.forEach(function(h){var H=h.offsetHeight;if(y<H+200)h.style.setProperty('--py',(Math.min(y,H)*.18).toFixed(1)+'px')});
var vh=window.innerHeight;tiles.forEach(function(t,i){var r=t.getBoundingClientRect();if(r.bottom<-80||r.top>vh+80)return;var c=r.top+r.height/2-vh/2;t.style.translate='0 '+(c*(i%2?-.06:.05)).toFixed(1)+'px'})}
window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(par)}},{passive:true});par();
// reveal on scroll (in and out)
if('IntersectionObserver' in window&&!RM){
var sel='.prose>*,.sec-head,.split>:not(.prose),.path,.qualities li,.bars li,.proof,.upcoming-list li,.person,.quote,.verdict,.rows>div,.zebra li,.fig,.contact-cards>div,.term-cols>section,.mini-cards a,.docs a,.steps li,.timeline li,.cta-in>*,.foot-grid>*,.factbar dl>div,.facts>div,.accordion details,.cal-bar,.tablewrap,.form,.news-item,.post-fig,.post-text>*,.post-nav a,.news-follow';
var els=$(sel).filter(function(e){return!e.closest('.hero,.page-hero,.nav,.search')});
var io=new IntersectionObserver(function(es){es.forEach(function(en){en.target.classList.toggle('in',en.isIntersecting)})},{rootMargin:'-5% 0px -5% 0px'});
els.forEach(function(e){var sib=e.parentNode.children,i=[].indexOf.call(sib,e);e.classList.add('rv');e.style.setProperty('--d',Math.min(i,6)*.07+'s');io.observe(e)})}
// home hero slideshow
var hero=document.querySelector('.hero'),slides=hero?$('.slide',hero):[];
if(hero&&slides.length){var dots=hero.querySelector('.hero-dots'),cur=0,timer,live=[];
var loaded=0;slides.forEach(function(sl){var m=/url\(["']?([^"')]+)/.exec(sl.getAttribute('style')||'');var im=new Image();im.onload=function(){live.push(sl);ready()};im.onerror=function(){sl.remove();ready()};loaded++;im.src=m[1]});
var seen=0;function ready(){if(++seen<slides.length)return;live=slides.filter(function(s){return s.parentNode});if(!live.length)return;live.forEach(function(s,i){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Show photograph '+(i+1));b.onclick=function(){go(i,true)};dots.appendChild(b)});go(0);if(live.length<2){dots.hidden=true;return}start()}
function go(i,user){cur=(i+live.length)%live.length;live.forEach(function(s,k){s.classList.toggle('on',k===cur)});$('button',dots).forEach(function(b,k){b.setAttribute('aria-current',k===cur)});if(user)start()}
function start(){clearInterval(timer);if(RM)return;timer=setInterval(function(){if(!document.hidden)go(cur+1)},6500)}
var x0=null;hero.addEventListener('pointerdown',function(e){if(e.target.closest('a,button'))return;x0=e.clientX});
hero.addEventListener('pointerup',function(e){if(x0==null)return;var dx=e.clientX-x0;x0=null;if(Math.abs(dx)>40)go(cur+(dx<0?1:-1),true)});
hero.addEventListener('pointercancel',function(){x0=null});
hero.addEventListener('keydown',function(e){if(e.key==='ArrowRight')go(cur+1,true);if(e.key==='ArrowLeft')go(cur-1,true)})}
// search
var box=document.getElementById('search'),inp=document.getElementById('q'),res=box&&box.querySelector('.search-res'),data=null,opener=null;
function load(cb){if(data)return cb();fetch('search-index.json').then(function(r){return r.json()}).then(function(d){data=d;cb()}).catch(function(){data=[];cb()})}
function esc(t){var d=document.createElement('div');d.textContent=t;return d.innerHTML}
function find(){var q=inp.value.trim().toLowerCase();res.innerHTML='';if(q.length<2)return;var ws=q.split(/\s+/);
var hits=data.map(function(p){var t=p.t.toLowerCase(),x=(p.l+' '+p.x).toLowerCase(),sc=0;ws.forEach(function(w){if(t.indexOf(w)>-1)sc+=6;if(p.g.toLowerCase().indexOf(w)>-1)sc+=1;if(x.indexOf(w)>-1)sc+=2});return{p:p,sc:sc}}).filter(function(h){return h.sc>0}).sort(function(a,b){return b.sc-a.sc}).slice(0,8);
if(!hits.length){res.innerHTML='<li class="none">No pages found for “'+esc(inp.value.trim())+'”.</li>';return}
hits.forEach(function(h){var p=h.p,i=p.x.toLowerCase().indexOf(ws[0]),sn=p.l||p.x.slice(Math.max(0,i-40),Math.max(0,i-40)+110);var li=document.createElement('li');li.innerHTML='<a href="'+p.u+'"><strong>'+esc(p.t)+'</strong><small>'+esc((p.g?p.g+' · ':'')+sn)+'</small></a>';res.appendChild(li)})}
function openS(){if(!box)return;opener=document.activeElement;box.hidden=false;requestAnimationFrame(function(){box.classList.add('open')});document.body.style.overflow='hidden';load(function(){inp.focus()})}
function closeS(){box.classList.remove('open');document.body.style.overflow='';setTimeout(function(){box.hidden=true},260);opener&&opener.focus()}
if(box){$('.search-btn').forEach(function(b){b.addEventListener('click',openS)});inp.addEventListener('input',function(){load(find)});box.querySelector('form').addEventListener('submit',function(e){e.preventDefault();var a=res.querySelector('a');if(a)location.href=a.getAttribute('href')});
box.querySelector('.search-close').addEventListener('click',closeS);box.addEventListener('click',function(e){if(e.target===box)closeS()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&box.classList.contains('open'))closeS();if(e.key==='/'&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)&&!box.classList.contains('open')){e.preventDefault();openS()}})}
})();
