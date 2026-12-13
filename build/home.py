from sitecfg import *
from pages import save
def ph(n,cls='ph'): return f'<div class="{cls}" style="--img:url(\'{photo(n)}\')" role="presentation"></div>'
SLIDES=['DJI_0203-1-scaled','SunningdaleMay26MP_040-scaled','DJI_0229-scaled','SunningdaleMay26MP_066-scaled','DJI_0222-scaled']
slides=''.join(f'<div class="slide" style="--img:url(\'{photo(n)}\')"></div>' for n in SLIDES)
hero=f'''<section class="hero" aria-roledescription="carousel" aria-label="Photographs of the school"><div class="hero-slides">{slides}</div><div class="wrap hero-in"><div class="hero-copy"><p class="hero-kicker">A boys’ boarding prep school in Berkshire, for ages 7 to 13</p>
<h1>Small enough to know every boy. <em>Big enough to change his life.</em></h1>
<p class="hero-sub">Sunningdale is a small, family-run school within easy reach of London. We offer full boarding, weekly boarding and day places.</p>
<div class="hero-actions"><a class="btn btn-brass" href="open-mornings.html">Book a visit</a><a class="btn btn-outline" href="headmasters-welcome.html">Read the Headmaster’s welcome</a></div></div></div><div class="hero-dots" role="group" aria-label="Choose photograph"></div></section>'''
welcome='''<section class="section welcome"><div class="wrap split"><div><h2>Every boy becomes the best version of himself</h2></div><div class="prose">
<p>Sunningdale is a small, family-run boys’ boarding prep school in Berkshire, within easy reach of London. We offer full boarding, weekly boarding and day places for boys aged 7 to 13. We are proud to be a boys’ school.</p>
<p>Our size means we get to know each boy well, understand what interests him and see where he needs encouragement or a little more challenge. We’re ambitious for our boys and proud that they go on to some of the best senior schools in the country. Just as importantly, we want them to enjoy their childhood, with plenty of sport, outdoor adventure and time with their friends.</p>
<p>Find out more about life at Sunningdale, or book a visit and come and see the school in action. I’d be delighted to show you and your son around.</p>
<p class="sign">Tom Dawson<span>Headmaster</span></p>
<p><a class="textlink" href="headmasters-welcome.html">Read the Headmaster’s Welcome &rarr;</a></p></div></div></section>'''
cards=[('Admissions','admissions-welcome.html','adm','SunningdaleMay26MP_023-scaled','Visits, open mornings, registration and fees.'),
('Academic Life','academic-life.html','acad','SunningdaleMay26MP_112-scaled','Small classes, specialist teachers and a form system that adapts to each boy.'),
('Boarding','boarding.html','life','SunningdaleMay26MP_081-scaled','Busy weekends, friendly dorms and flexible weekly boarding.'),
('School Life','life-at-sunningdale.html','life','SunningdaleMay26MP_126-scaled','Sport, music, drama, art and plenty of time to be a boy.')]
pathways='<section class="section section-cream"><div class="wrap"><div class="sec-head"><h2>Have a look around</h2></div><div class="path-grid">'+''.join(f'<a class="path" href="{h}">{ph(img)}<div class="path-t"><h3>{t}</h3><p>{d}</p><span class="textlink">Discover &rarr;</span></div></a>' for t,h,g,img,d in cards)+'</div></div></section>'
quals=['Kindness','Honesty','Courage','Resilience','Self-discipline','Zest for life']
values='<section class="section values"><div class="wrap split"><div><h2>Finding each boy’s spark</h2><p>We aim to ignite a spark in each boy through curiosity, friendship and challenge, and to instil traditional values of good manners, hard work and kindness.</p><a class="btn btn-ghost" href="about-us.html">About the school</a></div><ul class="qualities qualities-dark">'+''.join(f'<li><span>{i+1}</span>{q}</li>' for i,q in enumerate(quals))+'</ul></div></section>'
data=[('Eton',15),('Sherborne',14),('Charterhouse',11),('Harrow',10),('Stowe',9),('Winchester',5)]
leavers='<section class="section"><div class="wrap split split-r"><div class="prose"><h2>On to some of the best schools in the country</h2><p>Over the last five years, the most popular schools for our boys have been:</p><ul class="bars">'+''.join(f'<li><span class="bar-l">{n}</span><span class="bar-t"><i style="width:{v/15*100:.0f}%"></i></span><span class="bar-v">{v}%</span></li>' for n,v in data)+'</ul><a class="textlink" href="leavers-destinations.html">How we guide each family &rarr;</a></div><div class="proof"><p class="note">ISI inspection, November 2018</p><p class="proof-big">Excellent</p><p>The highest grade available, in both academic achievement and personal development.</p><a class="textlink" href="inspection-report.html">Read the findings &rarr;</a><hr><blockquote>Sunningdale is unique and so very special. Phenomenal education combined with the ability under your care to preserve the sanctity of childhood.<cite>Parent</cite></blockquote><a class="textlink" href="what-others-say.html">More from parents &rarr;</a></div></div></section>'
gallery='<section class="gallery" aria-label="Photographs of school life"><div class="wrap gal-grid">'+''.join(ph(g,'ph g') for g in GALLERY)+'</div></section>'
import news as NW
newsec='<section class="section"><div class="wrap"><div class="sec-head"><h2>Latest news</h2><a class="textlink" href="news.html">All news &rarr;</a></div>'+NW.grid(NW.NEWS[:3])+'</div></section>'
dates='<section class="section section-cream"><div class="wrap"><div class="upcoming"><h2>Coming up</h2><ul class="upcoming-list" data-src="calendar"></ul><p><a class="textlink" href="calendar.html">Full calendar &rarr;</a> &nbsp; <a class="textlink" href="term-dates.html">Term dates &rarr;</a></p></div></div></section>'
import json,os
EVJ=json.dumps(json.load(open(os.path.join(os.path.dirname(__file__),'events.json')))['calendar'],ensure_ascii=False).replace('</','<\\/')
dates=dates.replace('</ul><p><a class="textlink" href="calendar.html">','</ul><script type="application/json" class="cal-data">'+EVJ+'</script><p><a class="textlink" href="calendar.html">')
inner='<main id="main">'+hero+welcome+pathways+values+leavers+gallery+newsec+dates+cta_band()+'</main>'
save('index',page('Sunningdale School — Boys’ boarding prep school in Berkshire','Sunningdale is a small, family-run boys’ boarding prep school in Berkshire for boys aged 7 to 13.',inner,home=True))
