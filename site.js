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
