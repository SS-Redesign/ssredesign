import re
UP='https://www.sunningdaleschool.co.uk/wp-content/uploads/'
def photo(n): return UP+n+'.jpg'
PH={'home':'DJI_0203-1-scaled','about':'DJI_0222-scaled','adm':'SunningdaleMay26MP_023-scaled','life':'SunningdaleMay26MP_081-scaled','acad':'SunningdaleMay26MP_112-scaled','news':'SunningdaleMay26MP_165-scaled','info':'SunningdaleMay26MP_040-scaled','contact':'DJI_0229-scaled'}
HERO={'about-us':'untitled-860-scaled','admissions-process':'DJI_0228-scaled','admissions-welcome':'SunningdaleMay26MP_091-scaled','art':'untitled-845-2-scaled','calendar':'untitled-1024-2-scaled','catering':'Sunningdale-School-243','contact-us':'Sunningdale-School-311','daily-routine':'untitled-770-2-scaled','departments':'untitled-156-3-Edit-scaled','design-technology':'Sunningdale-School-288-scaled','drama':'IMG_4964-2-scaled','faqs':'untitled-146-2-scaled','fees':'untitled-648-2-Edit-scaled','fixture-list':'untitled-1341-scaled','history':'untitled-88-2-scaled','ict':'untitled-367-2-scaled','inspection-report':'images/school_grounds2-1','la-vacquerie':'images/la-vacquerie','learning-support':'untitled-292-2-scaled','life-at-sunningdale':'untitled-1648-Edit-scaled','london-bus':'1710412027990-0437b31d-3f0a-45fa-aa0d-0937fb42e5d0uk_20240312_103119_1','news':'Sunningdale-School-193-1','old-boys':'untitled-119-scaled','open-mornings':'Sunningdale-School-151','privacy-policy':'DJI_0007','safeguarding':'DSCF7988-3-scaled.jpeg','school-notes':'Sunningdale-School-191','school-policies':'images/Sunningdale-Prep-School-222','term-dates':'untitled-569-scaled','termly-events':'untitled-1287-2-scaled',
'academic-life':'SunningdaleMay26MP_112-scaled','boarding':'SunningdaleMay26MP_081-scaled','music':'SunningdaleMay26MP_162-scaled','pastoral-care':'SunningdaleMay26MP_126-scaled','sport':'SunningdaleMay26MP_066-scaled','headmasters-welcome':'SunningdaleMay26MP_040-scaled','staff':'DJI_0222-scaled','what-others-say':'SunningdaleMay26MP_192-scaled','staff-vacancies':'DJI_0229-scaled','merchandise':'SunningdaleMay26MP_001-scaled'}
VIDEO={'headmasters-welcome':'WelcomeV3.mp4','pastoral-care':'08-Sunningdale-Pastoral-Care-v1a.mp4','music':'05-Sunningdale-Music-v1a.mp4','sport':'03-Sunningdale-Sport-V2.mp4','academic-life':'02-Sunningdale-Academic-v2c.mp4','boarding':'04-Sunningdale-Boarding-v1.mp4'}
LOGO=UP+'Sunningdale-School-On-Dark-Blue.png'
def img(n): return UP+(n if re.search(r'\.(jpe?g|png)$',n) else n+'.jpg')
def brand(full=False):
    if full:
        return '<a class="brand brand-full" href="index.html" aria-label="Sunningdale School, home"><img class="logo-full" src="assets/logo-full.png" alt="Sunningdale School" width="120" height="142"></a>'
    return '<a class="brand" href="index.html" aria-label="Sunningdale School, home"><img class="logo-mark" src="assets/logo-mark.png" alt="Sunningdale School" width="32" height="60"></a>'
GALLERY=['SunningdaleMay26MP_126-scaled','SunningdaleMay26MP_162-scaled','SunningdaleMay26MP_192-scaled','SunningdaleMay26MP_066-scaled','SunningdaleMay26MP_001-scaled','SunningdaleMay26MP_040-scaled']
# slug, title, group, md source (or None for custom), lede
GROUPS=[
('about','About',[ 'about-us','headmasters-welcome','staff','what-others-say','history','old-boys']),
('adm','Admissions',['admissions-welcome','open-mornings','admissions-process','faqs','fees','leavers-destinations','london-bus']),
('life','School Life',['life-at-sunningdale','daily-routine','boarding','pastoral-care','sport','termly-events','la-vacquerie','catering']),
('acad','Academic Life',['academic-life','departments','ict','design-technology','art','music','drama','learning-support']),
('news','News & Dates',['news','school-notes','merchandise','calendar','fixture-list','term-dates']),
('info','School Information',['safeguarding','inspection-report','staff-vacancies','school-policies','privacy-policy']),
('contact','Contact',['contact-us']),
]
TITLE={'about-us':'About Us','headmasters-welcome':'Headmaster’s Welcome','staff':'Staff','what-others-say':'What Others Say','history':'History','old-boys':'Old Boys',
'admissions-welcome':'Admissions Welcome','open-mornings':'Open Mornings','admissions-process':'Admissions Process','faqs':'Frequently Asked Questions','fees':'Fees','leavers-destinations':'Leavers’ Destinations','london-bus':'London Bus',
'life-at-sunningdale':'Life at Sunningdale','daily-routine':'Daily Routine','boarding':'Boarding','pastoral-care':'Pastoral Care','sport':'Sport','termly-events':'Termly Events','la-vacquerie':'La Vacquerie','catering':'Catering',
'academic-life':'Academic Life','departments':'Departments','ict':'ICT','design-technology':'Design Technology','art':'Art','music':'Music','drama':'Drama','learning-support':'Learning Support',
'news':'News','school-notes':'School Notes','merchandise':'School Merchandise','calendar':'School Calendar','fixture-list':'Fixture List','term-dates':'Term Dates',
'safeguarding':'Safeguarding','inspection-report':'Inspection Report','staff-vacancies':'Staff Vacancies','school-policies':'School Policies','privacy-policy':'Cookies, Privacy and Data Protection','contact-us':'Contact Us'}
EYEBROW={g[0]:g[1] for g in GROUPS}
def group_of(slug):
    for k,n,ps in GROUPS:
        if slug in ps: return k
LIVE='https://www.sunningdaleschool.co.uk/'
def nav_html(cur=None):
    top=[g for g in GROUPS if g[0] not in('info','contact')]
    s=''
    for k,n,ps in top:
        items=''.join(f'<li><a href="{p}.html"{" aria-current=\"page\"" if p==cur else ""}>{TITLE[p]}</a></li>' for p in ps)
        s+=f'<li class="has-sub{" is-current" if cur in ps else ""}"><button class="sub-toggle" aria-expanded="false">{n}<svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></button><ul class="sub">{items}</ul></li>'
    s+=f'<li class="{"is-current" if cur=="contact-us" else ""}"><a class="toplink" href="contact-us.html">Contact</a></li>'
    return s
def shell(slug,title,body,group,desc='',hero_lede='',aside=True,wide=False):
    ph=photo(PH[group]) if group in PH else photo(PH['about'])
    peers=dict((k,ps) for k,n,ps in GROUPS)[group]
    side=''
    if aside and len(peers)>1:
        side='<aside class="side"><nav aria-label="In this section"><p class="side-h">'+EYEBROW[group]+'</p><ul>'+''.join(f'<li><a href="{p}.html"{" aria-current=\"page\"" if p==slug else ""}>{TITLE[p]}</a></li>' for p in peers)+'</ul></nav>'+'</aside>'
    crumbs=f'<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span>{EYEBROW[group]}</nav>'
    main=f'<div class="wrap layout{" layout-wide" if not side else ""}"><article class="prose{" prose-wide" if wide else ""}">{body}</article>{side}</div>'
    himg=img(HERO.get(slug,PH.get(group,PH['about'])))
    vid=f'<video class="hero-video" muted loop playsinline preload="none" data-src="{UP}{VIDEO[slug]}" aria-hidden="true"></video>' if slug in VIDEO else ''
    hero=f'<header class="page-hero" style="--img:url(\'{himg}\')">{vid}<div class="wrap page-hero-in">{crumbs}<h1>{title}</h1>{f"<p class=lede>{hero_lede}</p>" if hero_lede else ""}</div></header>'
    return page(title+' — Sunningdale School',desc,hero+'<main id="main">'+main+cta_band()+'</main>',cur=slug)
def cta_band():
    return '''<section class="cta-band"><div class="wrap cta-in"><div><h2>Come and see us</h2><p>The best way to get to know Sunningdale is to visit. We’ll show you round, introduce you to the staff and let you see the boys at work and play. We’d be delighted to meet you and your son.</p></div><div class="cta-actions"><a class="btn btn-brass" href="open-mornings.html">Book a visit</a><a class="btn btn-ghost" href="tel:01344620159">Call 01344 620159</a></div></div></section>'''
def page(title,desc,inner,cur=None,home=False):
    return f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc or 'Sunningdale is a small, family-run boys’ boarding prep school in Berkshire for boys aged 7 to 13.'}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,400&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="icon" href="assets/favicon.png"><link rel="apple-touch-icon" href="assets/favicon.png">
<link rel="stylesheet" href="style.css"></head><body{' class="home"' if home else ''}><span id="top"></span>
<a class="skip" href="#main">Skip to content</a>
<div class="utility"><div class="wrap util-in"><span class="util-l"><a href="tel:01344620159">01344 620159</a><a class="util-mail" href="mailto:admissions@sunningdaleschool.co.uk">admissions@sunningdaleschool.co.uk</a></span></div></div>
<header class="site-header"><div class="wrap head-in">{brand()}
<nav id="nav" class="nav" aria-label="Main"><ul class="nav-list">{nav_html(cur)}</ul><a class="btn btn-brass btn-sm nav-cta" href="open-mornings.html">Book a visit</a></nav><div class="tools"><button type="button" class="icon-btn search-btn" aria-label="Search the site" aria-haspopup="dialog"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg></button><a class="icon-btn" href="https://sunningdale.parents.isams.cloud/api/login/" rel="noopener" aria-label="Parent Area login" title="Parent Area"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.2-6.5 8-6.5s7 2 8 6.5"/></svg></a><button class="menu-btn" aria-expanded="false" aria-controls="nav"><span class="hamb" aria-hidden="true"></span><span class="sr">Menu</span></button></div></div></header>
{inner}
<div class="search" id="search" hidden><div class="search-box" role="dialog" aria-modal="true" aria-label="Search the site"><form role="search" class="search-form"><label class="sr" for="q">Search the site</label><input type="search" id="q" placeholder="Search the site" autocomplete="off"><button type="button" class="search-close" aria-label="Close search">&times;</button></form><ul class="search-res" aria-live="polite"></ul></div></div>
<footer class="site-footer"><div class="wrap foot-grid"><div class="foot-brand">{brand(True)}<p>A small, family-run boys’ boarding prep school for boys aged 7 to 13. Full boarding, weekly boarding and day places.</p>
<ul class="social"><li><a href="https://en-gb.facebook.com/SunningdaleSchool/" rel="noopener">Facebook</a></li><li><a href="https://twitter.com/sunningdalesch?lang=en" rel="noopener">X</a></li><li><a href="https://www.youtube.com/user/SunningdaleSchool1" rel="noopener">YouTube</a></li><li><a href="https://www.instagram.com/sunningdalesch/" rel="noopener">Instagram</a></li></ul></div>
<div><h2 class="foot-h">Get in touch</h2><address>Sunningdale School<br>Sunningdale, Berkshire<br>SL5 9PY<br><a href="tel:01344620159">01344 620159</a><br><a href="mailto:admissions@sunningdaleschool.co.uk">admissions@sunningdaleschool.co.uk</a><br><a href="https://goo.gl/maps/4yx6L2AhoJy" rel="noopener">View on map</a></address></div>
<div><h2 class="foot-h">Useful links</h2><ul><li><a href="contact-us.html">Contact Us</a></li><li><a href="fixture-list.html">Fixture List</a></li><li><a href="calendar.html">School Calendar</a></li><li><a href="term-dates.html">Term Dates</a></li><li><a href="news.html">News</a></li><li><a href="privacy-policy.html">Privacy Policy</a></li></ul></div>
<div><h2 class="foot-h">School information</h2><ul><li><a href="safeguarding.html">Safeguarding</a></li><li><a href="inspection-report.html">Inspection Report</a></li><li><a href="school-policies.html">School Policies</a></li><li><a href="staff-vacancies.html">Staff Vacancies</a></li><li><a href="https://www.isc.co.uk/schools/england/berkshire/sunningdale/sunningdale-school/" rel="noopener">Independent Schools Council</a></li><li><a href="https://www.goodschoolsguide.co.uk/schools/sunningdale-school-ascot#tab_review" rel="noopener">Good Schools Guide</a></li></ul></div></div>
<div class="foot-base-wrap"><div class="wrap foot-base"><span>&copy; <span id="yr">2026</span> Sunningdale School</span><a class="to-top" href="#top">Back to top</a></div></div></footer>
<script src="site.js"></script></body></html>'''

STAFFIMG={"Tom Dawson":"IMG-2657.jpg","Adrian Logue":"images/reptiles-2.jpg","Edmund Lovatt":"IMG_9907-2-scaled.jpg","Amy Dawson":"DSC_3685.jpg","Véronique Gregg":"DSC_3558.jpg","Elisabeth Dawson":"P1040692-1.jpg","Mark Guest":"DSC_3564-2.jpg","Lucy Spooner":"P1060170-2.jpg","Graham Wilson":"IMG-6587-1.jpg","Lynn Wilson":"IMG_4975.jpg","Dominic Devine":"IMG_4968.jpg","George Thomason":"IMG-6506-1.jpg","Erica Guest":"IMG-20230928-WA0002.jpg","Tom Wallace":"IMG_3184.jpg","Ben Darling":"IMG_3141.jpg","Zara Crockett":"IMG_6464-e1695021571201.jpeg","Susan Turnbull":"P1050412-2.jpg","Andrew Tidd":"IMG_9859-2.jpg","Sarah Pio":"DSC_3626-2.jpg"}
def fig(n,alt,cap=''):
    return f'<figure class="fig"><img src="{UP+n}" alt="{alt}" loading="lazy" onerror="this.parentNode.remove()">'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
