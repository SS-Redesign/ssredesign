document.documentElement.classList.add('js');
(function(){
var btn=document.querySelector('.menu-btn'),nav=document.getElementById('nav');
btn&&btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
document.querySelectorAll('.sub-toggle').forEach(function(b){b.addEventListener('click',function(e){var li=b.parentNode,o=!li.classList.contains('open');document.querySelectorAll('.has-sub.open').forEach(function(x){x.classList.remove('open');x.firstChild.setAttribute('aria-expanded','false')});if(o){li.classList.add('open');b.setAttribute('aria-expanded','true')}e.stopPropagation()})});
document.addEventListener('click',function(e){if(!e.target.closest('.has-sub'))document.querySelectorAll('.has-sub.open').forEach(function(x){x.classList.remove('open')})});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){document.querySelectorAll('.has-sub.open').forEach(function(x){x.classList.remove('open')})}});
var y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
// forms -> mailto
document.querySelectorAll('form.form').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var ok=true,body=[];
f.querySelectorAll('input,textarea').forEach(function(i){i.removeAttribute('aria-invalid');if(i.required&&!i.value.trim()){i.setAttribute('aria-invalid','true');ok=false}
if(i.type==='email'&&i.value&&!/^\S+@\S+\.\S+$/.test(i.value)){i.setAttribute('aria-invalid','true');ok=false}
if(i.type==='checkbox'){if(i.checked)body.push(i.parentNode.textContent.trim())}else if(i.value){body.push(i.closest('label').firstChild.textContent.replace(' *','')+': '+i.value)}});
var n=f.querySelector('.form-note');if(!ok){n.textContent='Please complete the highlighted fields.';f.querySelector('[aria-invalid]').focus();return}
location.href='mailto:admissions@sunningdaleschool.co.uk?subject='+encodeURIComponent(f.dataset.subject)+'&body='+encodeURIComponent(body.join('\n'));n.textContent='Thank you. Your email app should now open with your message ready to send.'})});
// calendar
var c=document.querySelector('.calendar');if(c){var d=new Date();d.setDate(1);var g=c.querySelector('.cal-grid'),t=c.querySelector('.cal-title'),em=c.querySelector('.cal-empty');
var mons=['January','February','March','April','May','June','July','August','September','October','November','December'];
function draw(){t.textContent=mons[d.getMonth()]+' '+d.getFullYear();g.innerHTML='';['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].forEach(function(x){var e=document.createElement('div');e.className='cal-dow';e.textContent=x;g.appendChild(e)});
var first=(d.getDay()+6)%7,start=new Date(d.getFullYear(),d.getMonth(),1-first),days=new Date(d.getFullYear(),d.getMonth()+1,0).getDate(),cells=Math.ceil((first+days)/7)*7,now=new Date();
for(var i=0;i<cells;i++){var x=new Date(start);x.setDate(start.getDate()+i);var e=document.createElement('div');e.className='cal-day'+(x.getMonth()!==d.getMonth()?' out':'')+(x.toDateString()===now.toDateString()?' today':'');e.innerHTML='<b>'+x.getDate()+'</b>';g.appendChild(e)}
em.textContent='No '+(c.dataset.kind==='events'?'events':'fixtures')+' are published for '+mons[d.getMonth()]+' '+d.getFullYear()+'.'}
c.querySelector('.cal-prev').onclick=function(){d.setMonth(d.getMonth()-1);draw()};c.querySelector('.cal-next').onclick=function(){d.setMonth(d.getMonth()+1);draw()};c.querySelector('.cal-today').onclick=function(){d=new Date();d.setDate(1);draw()};draw()}
// hide photo placeholders if a remote photo cannot be loaded
document.querySelectorAll('.ph').forEach(function(el){var m=/url\(["']?([^"')]+)/.exec(el.getAttribute('style')||'');if(!m)return;var i=new Image();i.onload=function(){el.classList.add('ok')};i.onerror=function(){el.classList.add('noimg')};i.src=m[1]});
setTimeout(function(){var g=document.querySelector('.gallery');if(g&&g.querySelectorAll('.ok').length<3)g.hidden=true},2500);
})();

(function(){var v=document.querySelector('.hero-video');if(!v)return;if(!window.matchMedia('(min-width:921px)').matches||window.matchMedia('(prefers-reduced-motion:reduce)').matches)return;v.src=v.dataset.src;v.addEventListener('playing',function(){v.classList.add('on')});v.play&&v.play().catch(function(){})})();
