import re,os,json
from lib import *
from sitecfg import *
from lib import OUTDIR as OUT
EXTRA={'art':[('art-gallery/lemon.jpg','Pupil artwork: lemon'),('art-gallery/art-1.jpg','Pupil artwork'),('art-gallery/spaceship.jpg','Pupil artwork: spaceship'),('art-gallery/beach.jpg','Pupil artwork: beach'),('art-gallery/sunningdale-school.jpg','Pupil artwork: Sunningdale School'),('images/Sunningdale-Prep-School-098.jpg','Art at Sunningdale')],
'london-bus':[('1713438277165-fb12a902-35ae-4d9f-aeed-a1353ff9cc23_1.jpg','The Sunningdale London bus')],
'history':[('images/history.png','Sunningdale School through the years')],
'leavers-destinations':[('Boys-Destinations-page-001-scaled-e1686229854438.jpg','Where Sunningdale boys have gone on to')],
'safeguarding':[('Sunningdale-Poster-724x1024.jpg','Safeguarding poster')],
'staff-vacancies':[('School-Map-copy.png','Map of the school grounds')],
'departments':[('images/science-1.jpg','Science'),('images/science-2.jpg','Science'),('images/reptiles1.jpg','The school reptiles'),('images/reptiles2.jpg','The school reptiles')]}
def save(slug,html):
    ex=EXTRA.get(slug)
    if ex:
        figs=''.join(fig(n,a) for n,a in ex)
        figs=f'<div class="figs figs-{min(len(ex),3)}">{figs}</div>'
        html=html.replace('</article>',figs+'</article>',1)
    open(OUT+slug+'.html','w').write(html)
def split_h2(t):
    """first '## ' heading -> lede, rest body"""
    t=fix(t); m=re.search(r'^## (.+)$',t,re.M)
    if m and m.start()<40:
        lede=m.group(1); rest=t[:m.start()]+t[m.end():]
        return lede,rest
    return '',t
def simple(slug,group,desc=''):
    lede,rest=split_h2(rd(slug))
    if not lede:
        t=fix(rest); m=re.search(r'\n\n([^#\n|\-][^\n]*?[.!?])(?:\s|$)',t)
        if m: lede=m.group(1); rest=t.replace(lede,'',1).replace('\n\n \n','\n\n')
        rest=re.sub(r'\n\n\s+','\n\n',rest)
    save(slug,shell(slug,TITLE[slug],md(rest),group,desc,inline(lede)))
SIMPLE=['life-at-sunningdale','pastoral-care','sport','la-vacquerie','academic-life','ict','art','music','drama','catering','history','headmasters-welcome','boarding','london-bus','school-policies']
# ---- generic
for s in ['life-at-sunningdale','pastoral-care','sport','la-vacquerie','academic-life','ict','art','music','drama','catering','history','london-bus']:
    simple(s,group_of(s))
# headmaster's welcome: personal
lede,rest=split_h2(rd('headmasters-welcome'))
body=md(rest)+'<p class="sign">Tom Dawson<span>Headmaster</span></p>'
save('headmasters-welcome',shell('headmasters-welcome','Headmaster’s Welcome',body,'about','',inline(lede)))
# about us: aims & six qualities
t=fix(rd('about-us'))
lede,rest=split_h2(t)
q=['Kindness','Honesty','Courage','Resilience','Self-discipline','Zest for life']
rest=re.sub(r'We encourage the boys to develop six key qualities:\n\n(?:- .*\n\n?)+','@@Q@@\n\n',rest)
qh='<h3>Six key qualities</h3><p>We encourage the boys to develop six key qualities. We believe these qualities set the foundation for a happy and successful life.</p><ul class="qualities">'+''.join(f'<li><span>{i+1}</span>{x}</li>' for i,x in enumerate(q))+'</ul>'
rest=rest.replace('We believe that these qualities set the foundation for a happy and successful life.','')
b=md(rest).replace('<p>@@Q@@</p>',qh)
facts='<dl class="facts"><div><dt>110</dt><dd>boys</dd></div><div><dt>1874</dt><dd>founded</dd></div><div><dt>25</dt><dd>acres of grounds</dd></div><div><dt>45</dt><dd>minutes from London</dd></div></dl>'
save('about-us',shell('about-us','About Us',facts+b,'about','',inline(lede)))
# boarding
b=fix(rd('boarding')); parts=re.split(r'^# ',b,flags=re.M)[1:]
body=''.join(f'<h2>{p.partition(chr(10))[0].strip()}</h2>'+md(p.partition("\n")[2]) for p in parts)
save('boarding',shell('boarding','Boarding',body,'life','','Full and weekly boarding for boys aged 7 to 13, with weekends packed with things to do.'))
# daily routine
rows=[l for l in rd('daily-routine').split('\n') if re.match(r'\|\d{4}\|',l)]
tl=''
for r in rows:
    tm,act=r.strip('|').split('|'); tm=tm[:2]+':'+tm[2:]
    tl+=f'<li><time>{tm}</time><span>{inline(act)}</span></li>'
save('daily-routine',shell('daily-routine','Daily Routine','<p>A typical day at Sunningdale, from the morning bell to evening prayers.</p><ol class="timeline">'+tl+'</ol>','life','','A busy but balanced school day.'))
# termly events
t=rd('termly-events'); intro=t.split('\n\n')[1]
cols=[];
for l in t.split('\n'):
    l=l.strip()
    if not l.startswith('|') or l.startswith('|--'): continue
    x=l.strip('|').strip()
    if x.endswith(' Term'): cols.append((x,[]))
    elif cols: cols[-1][1].append(x)
cards=''.join(f'<section><h2>{n}</h2><ul class="zebra">'+''.join(f'<li>{inline(x)}</li>' for x in items)+'</ul></section>' for n,items in cols)
save('termly-events',shell('termly-events','Termly Events','<p>'+inline(intro)+'</p><div class="term-cols">'+cards+'</div>','life','','The highlights of the school year, term by term.',aside=False,wide=True))
# term dates (taken from the school calendar)
import datetime
def fd(k):
    d=datetime.date(int(k[:4]),int(k[4:6]),int(k[6:]));return d.strftime('%A ')+str(d.day)+d.strftime(' %B')
def rng(a,b): return fd(a)+' to '+fd(b)
cal_ev=json.load(open(os.path.join(os.path.dirname(__file__),'events.json')))['calendar']
def first(pfx,after,before=None):
    for k,t in cal_ev:
        if t.startswith(pfx) and k>=after and (before is None or k<=before): return k
def span(pfx_b,pfx_e,after,before):
    return [(k0,k1) for k0 in [k for k,t in cal_ev if t.startswith(pfx_b) and after<=k<=before] for k1 in [min(k for k,t in cal_ev if t.startswith(pfx_e) and k>k0)]]
def term(name,tb,te):
    rows=[('Term',rng(tb,te),'0')]
    for lab,pb,pe in (('Weekend','Weekend Begins','Weekend Ends'),('Long leave','Long Leave Begins','Long Leave Ends')):
        for x,y in span(pb,pe,tb,te): rows.append((lab,rng(x,y),x))
    rows.sort(key=lambda r:r[2])
    return f'<h2>{name}</h2><dl class="rows">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b,_ in rows)+'</dl>'
tb1=first('Term Begins','20270101','20270201'); te1=first('Term Ends','20270201','20270401')
tb2=first('Term Begins','20270401','20270501'); te2=first('Term Ends','20270601','20270801')
mich='<h2>Michaelmas Term 2026</h2><dl class="rows"><div><dt>Term ends</dt><dd>'+fd('20261216')+'</dd></div></dl>'
body='<p>Term dates for the 2026/27 school year, taken from the school calendar. Exeat weekends and long leaves are listed under each term.</p>'+mich+term('Lent Term 2027',tb1,te1)+term('Summer Term 2027',tb2,te2)+'<p class="note">Times for each weekend and long leave are on the <a href="calendar.html">school calendar</a>. Please check with the school office for the latest dates.</p>'
save('term-dates',shell('term-dates','Term Dates',body,'news','','Terms, exeat weekends and long leaves.'))
# leavers
t=fix(rd('leavers-destinations')); lede,rest=split_h2(t)
rest=re.sub(r'Over the last five years.*?\(5%\)\.','@@C@@',rest,flags=re.S)
data=[('Eton',15),('Sherborne',14),('Charterhouse',11),('Harrow',10),('Stowe',9),('Winchester',5)]
chart='<h3>Most popular senior schools</h3><p class="note">Over the last five years, the most popular schools for our boys have been:</p><ul class="bars">'+''.join(f'<li><span class="bar-l">{n}</span><span class="bar-t"><i style="width:{v/15*100:.0f}%"></i></span><span class="bar-v">{v}%</span></li>' for n,v in data)+'</ul>'
rest=re.sub(r'Over the last five years[^\n]*','@@C@@',rest)
body=md(rest).replace('<p>@@C@@</p>',chart)
save('leavers-destinations',shell('leavers-destinations','Leavers’ Destinations',body,'adm','',inline(lede)))
# admissions welcome
t=fix(rd('admissions-welcome'))
body='''<p>Welcome to Sunningdale. We are the country’s leading family-run, boys’ boarding prep school and extremely proud of it! The school has been in the hands of the Dawson family since 1967 and we are celebrating our 150th anniversary in 2024.</p>
<p>Although most of the boys board, we do have a number of day places available each year. Please get in touch for further details.</p>
<p>I hope this website gives you an insight into what life at Sunningdale is like but please come and see for yourself. We offer individual visits on Thursday and Saturday mornings in term time. Please email <a href="mailto:admissions@sunningdaleschool.co.uk">admissions@sunningdaleschool.co.uk</a>. In addition, we hold Small Group Open Mornings (up to six families) each term on a Saturday. <a href="open-mornings.html">Please book here</a> to avoid disappointment.</p>
<p>Either way, you will have a full tour of the school, meet the staff and get the opportunity to see for yourself what a fabulous educational experience Sunningdale could be for your son.</p>
<div class="contact-row"><a class="btn btn-brass" href="open-mornings.html">Book an open morning</a><a class="btn btn-outline" href="mailto:admissions@sunningdaleschool.co.uk">admissions@sunningdaleschool.co.uk</a><a class="btn btn-outline" href="tel:01344620159">Tel: 01344 620159</a></div>'''
save('admissions-welcome',shell('admissions-welcome','Admissions Welcome',body,'adm','','Day, weekly and full boarding places for boys aged 7 to 13.'))
# admissions process: steps
t=fix(rd('admissions-process'))
intro="We are very aware that choosing a prep school may be one of the most important decisions you make for your children. We want to make that process as easy as possible. Below is an outline of what you can expect. If you have any questions, please do not hesitate to contact us on 01344 620159, or via email at admissions@sunningdaleschool.co.uk"
sec=re.findall(r'(?:^## (Visits)|^\*\*(Registration|Offers|Acceptance|Entry at Year 5 or above|Admissions Criteria)\*\*)\n\n((?:(?!^## |^\*\*[A-Z]).*\n?)+)',t,re.M)
steps='<ol class="steps">'
n=0
for a,b,tx in sec:
    n+=1; steps+=f'<li><span class="step-n">{n}</span><div><h2>{a or b}</h2>{md(tx)}</div></li>'
steps+='</ol>'
save('admissions-process',shell('admissions-process','Admissions Process','<p class="intro">'+inline(intro)+'</p>'+steps,'adm','','What to expect, from your first visit to a confirmed place.'))
# FAQ accordion
t=fix(rd('faqs')); blocks=[b for b in t.split('\n\n')[1:]]
acc=''
for i in range(0,len(blocks)-1,2):
    acc+=f'<details{" open" if i==0 else ""}><summary>{inline(blocks[i])}</summary><div>{inline(blocks[i+1])}</div></details>'
save('faqs',shell('faqs','Frequently Asked Questions','<p>Answers to the questions prospective parents ask us most.</p><div class="accordion">'+acc+'</div>','adm','','Questions from prospective parents.'))
# fees
def T(l,*v): 
    labs=['Boarding, UK','Boarding, international','Day, UK','Day, international']
    return f'<tr><th scope="row">{l}</th>'+''.join(f'<td data-label="{labs[i]}">{x}</td>' for i,x in enumerate(v))+'</tr>'
charges=[('School fees protection','£130.00 (boarding), £100 (day) per term'),('Instrument and singing lessons','£37.50 per 40 minute lesson'),('Instrument hire','£25 per instrument (including piano) per term'),('Extra English lessons','£37.50 per 40 minute lesson'),('Learning support lessons','£37.50 per 40 minute session'),('London minibus','£20 per trip'),('Mandarin, Spanish lessons','£37.50 per 40 minute lesson'),('Personal accident insurance (compulsory)','£5.50 per term'),('School counsellor','£25 per 20 minute session')]
fees='''<p>Details of the termly fee are outlined below. We make every effort to keep our fees as affordable as possible and as much as possible is included in the termly fee.</p>
<h2>Fee schedule</h2><p class="note">These are the fees as published by the school for the 2025/26 academic year, exclusive of VAT. Please contact the Bursar to confirm the current fees.</p>
<div class="tablewrap"><table class="fees"><thead><tr><th>Termly fees</th><th>Boarding, UK</th><th>Boarding, international</th><th>Day, UK</th><th>Day, international</th></tr></thead><tbody>'''+T('Termly fee','£11,290','£12,790','£8,820','£10,320')+T('Deposit <small>(held until the end of the final term)</small>','£750','£750','£750','£750')+'''</tbody></table></div>
<h2>Additional charges</h2>
<dl class="rows">'''+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in charges)+'''</dl>
<h2>Discounts</h2><p>We offer sibling discounts of 7.5% for the second son and 15% for the third. If any parent wishes to pay the fees for their child’s entire career at Sunningdale, they would be eligible for a reduction.</p>
<h3>Armed Forces fee discount</h3><p>From September 2025, the amount payable for pupils funded by the Continuation of Education Allowance (CEA), will be the CEA allowance plus 10% of the full boarding fee, inclusive of VAT.</p>
<p>If you have any questions about the fees, please contact the Bursar: <a href="mailto:bursary@sunningdaleschool.org.uk">bursary@sunningdaleschool.org.uk</a></p>'''
save('fees',shell('fees','Fees',fees,'adm','','Clear termly fees, with as much as possible included.'))
# open mornings + forms
def form(fields,action_subject,btn,extra=''):
    f='<form class="form" data-subject="'+action_subject+'" novalidate>'
    for lab,name,typ,req in fields:
        r=' required' if req else ''
        if typ=='textarea': f+=f'<label>{lab}{" *" if req else ""}<textarea name="{name}" rows="5"{r}></textarea></label>'
        else: f+=f'<label>{lab}{" *" if req else ""}<input type="{typ}" name="{name}"{r}></label>'
    f+=extra+f'<button class="btn btn-brass" type="submit">{btn}</button><p class="form-note" role="status">Submitting opens your email app with this message addressed to the school office.</p></form>'
    return f
om='<p>If you would like to attend one of our small group open mornings, please complete the form below. We limit numbers for these events to six families so that you can get the most out of your visit.</p><p>If you would prefer to have an individual tour with the Headmaster, please call our Admissions Registrar, Mrs Susannah Knight on <a href="tel:01344620159">01344 620159</a>.</p><h2>Request a place</h2>'+form([('Name','name','text',1),('Email','email','email',1),('Telephone','tel','tel',1),('Your son’s age and expected year of entry','son','text',0),('Message','msg','textarea',0)],'Open morning request','Request a place')
save('open-mornings',shell('open-mornings','Small Group Open Mornings',om,'adm','','Up to six families at a time, each term on a Saturday.'))
cu='<div class="contact-cards"><div><h2>Visit</h2><address>Sunningdale School<br>Sunningdale, Berkshire<br>SL5 9PY</address><a href="https://goo.gl/maps/4yx6L2AhoJy" rel="noopener">View on map</a></div><div><h2>Call</h2><p><a href="tel:01344620159">01344 620159</a></p></div><div><h2>Email</h2><p><a href="mailto:admissions@sunningdaleschool.co.uk">admissions@sunningdaleschool.co.uk</a></p></div></div><p>45 minutes from London, 20 minutes from Heathrow and 15 minutes from the M3, M4 and M25 motorways.</p><h2>Send us a message</h2><p>Alternatively, please complete this form and we will get in touch as soon as possible.</p>'+form([('Name','name','text',1),('Email','email','email',1),('Telephone','tel','tel',1),('Message','msg','textarea',0)],'Website enquiry','Send message')
save('contact-us',shell('contact-us','Contact Us',cu,'contact','','We would love to hear from you.',aside=False,wide=True))
# old boys
countries=['United Kingdom','Ireland','France','Spain','Switzerland','United States','Hong Kong','Singapore','Australia','South Africa','Other']
ob=md(fix(rd('old-boys').split('Name *')[0]) or '')+'<p>Old Sunningdalians: keep in touch with the school and your contemporaries. We store the details of Old Boys on our database. We do not divulge such information to any third party without prior permission.</p>'
ob+=form([('Name','name','text',1),('From (year)','from','text',0),('To (year)','to','text',0),('Address','addr','text',1),('Email','email','email',1)],'Old Boys update','Send details','<fieldset class="checks"><label class="check"><input type="checkbox" name="nonews"> I do not wish to receive the Sunningdale E-Newsletter and School Notes</label><label class="check"><input type="checkbox" name="noevents"> I do not wish to be contacted by Sunningdale School with information regarding Old Boys events</label><label class="check"><input type="checkbox" name="remove"> Please remove me from the database</label></fieldset>')
save('old-boys',shell('old-boys','Old Boys',ob,'about','','Staying in touch with Old Sunningdalians.'))
# what others say
t=fix(rd('what-others-say')); pairs=re.findall(r'(.+?)\n\n\*\*(.+?)\*\*',t.split('\n\n',1)[1],re.S)
q=''.join(f'<figure class="quote{" quote-lg" if i==0 else ""}"><blockquote>{inline(a.strip())}</blockquote><figcaption>{inline(b.strip())}</figcaption></figure>' for i,(a,b) in enumerate(pairs))
save('what-others-say',shell('what-others-say','What Others Say','<div class="quote-grid">'+q+'</div>','about','','In the words of parents and visitors.',wide=True))
# staff
t=fix(rd('staff')); groups=re.split(r'^# ',t,flags=re.M)
def cardparse(blk):
    h,_,rest=blk.partition('\n'); name=h.strip(); paras=[p.strip() for p in rest.split('\n\n') if p.strip()]
    role='';bio='';hob=''
    for p in paras:
        m=re.match(r'\*\*(.+?)\s*:?\s*\*\*\s*:?\s*(.*)',p,re.S)
        if m and m.group(1).lower().startswith('hobbies'): hob=m.group(2).strip(' :')
        elif m and not role: role=m.group(1).strip(' :'); bio=m.group(2).strip(' :')
        elif not role and len(p)<70: role=p
        else: bio+=(' ' if bio else '')+p
    bio=re.sub(r'^[\s:*|]+','',bio)
    return name,role,bio,hob
def staffcard(n,r,b,h,feat=False):
    ini=''.join(w[0] for w in n.split()[:2])
    src=STAFFIMG.get(n.strip())
    im=f'<img src="{UP+src}" alt="{n}" loading="lazy" onerror="this.remove()">' if src else ''
    role_html=f'<span class="role">{inline(r)}</span>' if r else ''
    title=f'<span class="staff-title"><strong>{n}</strong>{role_html}</span>'
    visual=f'<span class="staff-initials" aria-hidden="true">{ini}</span>{im}{title}'
    if b or h:
        visual+='<span class="staff-chevron" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 10 10"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></span>'
        more=(f'<p>{inline(b)}</p>' if b else '')+(f'<p class="hobbies"><strong>Hobbies</strong> {inline(h)}</p>' if h else '')
        return f'<article class="staff-card"><details class="staff-profile"><summary class="staff-photo">{visual}</summary><div class="staff-more"><div class="staff-more-inner">{more}</div></div></details></article>'
    return f'<article class="staff-card"><div class="staff-photo staff-photo-static">{visual}</div></article>'
body=''
groups=[g for g in groups if g.strip()]
for gi,g in enumerate(groups):
    if gi==0:
        g=g.partition('\n')[2]
        blks=re.split(r'^## ',g,flags=re.M)[1:]; body+='<h2>Teaching staff</h2><div class="people">'+''.join(staffcard(*cardparse(b)) for b in blks)+'</div>'
    else:
        h,_,rest=g.partition('\n'); blks=re.split(r'^## ',rest,flags=re.M)[1:]
        body+=f'<h2>{h.strip()}</h2><div class="people">'+''.join(staffcard(*cardparse(b)) for b in blks)+'</div>'
save('staff',shell('staff','Staff',body,'about','','The people who teach, house and look after the boys.',aside=False,wide=True))
# departments
t=fix(rd('departments')); intro_part,_,subj=t.partition('# The Subjects We Teach')
li,ri=split_h2(intro_part.replace('### The boys are taught by subject specialists throughout the school.',''))
blocks=re.split(r'^(?:### |\*\*)AIMS',subj,flags=re.M)[1:]
names=['Classics','English','Mathematics','French','Theology, Philosophy & Religion','History','Geography','Science']
bl=['### AIMS'+b if not b.startswith('**') else b for b in blocks]
bl=['### AIMS'+b for b in blocks]
sci=''
m=re.search(r'\nSunningdale boasts a thriving.*?(?=\n###|\Z)',bl[6],re.S)
if m: sci=m.group(0); bl[6]=bl[6].replace(sci,'')
bl[7]=sci+'\n\n'+bl[7]
acc=''.join(f'<details id="{re.sub("[^a-z]","",n.lower())}"{" open" if i==0 else ""}><summary>{n}</summary><div class="dept-body">{md(b)}</div></details>' for i,(n,b) in enumerate(zip(names,bl)))
chips='<ul class="chips">'+''.join(f'<li><a href="#{re.sub("[^a-z]","",n.lower())}">{n}</a></li>' for n in names)+'</ul>'
others='<h2>More departments</h2><div class="mini-cards">'+''.join(f'<a href="{s}.html"><strong>{TITLE[s]}</strong><span>View department</span></a>' for s in ['ict','design-technology','art','music','drama','learning-support'])+'</div>'
save('departments',shell('departments','Departments','<p class="intro">'+inline('The boys are taught by subject specialists throughout the school.')+'</p>'+md(ri)+'<h2>The subjects we teach</h2>'+chips+'<div class="accordion">'+acc+'</div>'+others,'acad','',inline(li)))
# design technology
t=fix(rd('design-technology')); ps=t.split('\n')[2:]
save('design-technology',shell('design-technology','Design Technology',md('\n\n'.join(p for p in ps if p.strip())),'acad','','Making, designing and evaluating, from first projects to independent ideas.'))
# learning support
t=fix(rd('learning-support')).replace('Please click on this link to view the\n\n**Learning Support Policy**','')
body=md(t)+'<p><a class="btn btn-outline" href="school-policies.html">Learning Support Policy</a></p>'
save('learning-support',shell('learning-support','Learning Support',body,'acad','','Individual programmes within small classes.'))
# safeguarding
t=fix(rd('safeguarding')); t=t.replace('__Key Details__','')
save('safeguarding',shell('safeguarding','Safeguarding',md(t.replace('__Policy Statement__','## Policy statement').replace('__Aims__','## Aims')),'info','','The safety and well-being of every boy is of paramount importance.'))
# inspection
body='''<p>For all ISI reports on Sunningdale School, please <a href="https://www.isi.net" rel="noopener">visit the Independent Schools Inspectorate</a>.</p>
<h2>ISI 2018 report</h2><p>Comments from the ISI Inspection Report, November 2018. The Educational Quality Inspection is divided into two parts. We were graded as excellent, the highest grade available, in both areas.</p>
<div class="verdicts"><figure class="verdict"><span>Excellent</span><blockquote>The quality of pupils’ academic and other achievements is excellent.</blockquote></figure><figure class="verdict"><span>Excellent</span><blockquote>The quality of the pupils’ personal development is excellent.</blockquote></figure></div>'''
t=fix(rd('inspection-report'))
for h in ['Academic','Pastoral','Extra-curricular']:
    m=re.search(r'\*\*'+h+r'\*\*\n\n((?:- .*\n\n?)+)',t)
    body+=f'<h3>{h}</h3><ul>'+''.join(f'<li>{inline(x[2:])}</li>' for x in m.group(1).strip().split('\n') if x.startswith('- '))+'</ul>'
body+='<h2>Inspection reports to download</h2><ul><li><a href="'+UP+'Sunningdale-School-PMI-Report-v5-2024-03-04-2.pdf" rel="noopener">Sunningdale School PMI Report, February 2024 (PDF)</a></li><li><a href="'+UP+'ISI-Regulatory-Compliance-2023.pdf" rel="noopener">Regulatory Compliance Inspection, 2023 (PDF)</a></li></ul>'
save('inspection-report',shell('inspection-report','Inspection Report',body,'info','','Graded excellent in both areas of the Educational Quality Inspection.'))
save('staff-vacancies',shell('staff-vacancies','Staff Vacancies','<p class="callout">There are currently no vacancies.</p><p>If you would like to hear about future opportunities, please <a href="contact-us.html">get in touch</a>.</p>','info','','Join the Sunningdale team.'))
pol='<p>To download, please click on the file name below.</p><ul class="docs"><li><a href="'+LIVE+'school-policies/" rel="noopener"><strong>Educational and welfare provision</strong><span>Download from the school</span></a></li><li><a href="'+LIVE+'school-policies/" rel="noopener"><strong>Statement of Boarding Principles and Practice</strong><span>Download from the school</span></a></li></ul>'
save('school-policies',shell('school-policies','School Policies',pol,'info','','Policies and statements.'))
# privacy
t=fix(rd('privacy-policy')); lede=re.search(r'^# .*\n\n(.*)',t).group(1) if False else ''
save('privacy-policy',shell('privacy-policy','Cookies, Privacy and Data Protection',md(t),'info','','Find out more about cookies and how you can control them.'))
# news
news='''<p>School news and updates appear here.</p><article class="news-item"><p class="note">Latest news</p><h2><a href="merchandise.html">Sunningdale School Merchandise</a></h2><p>If you would like to order any items, please visit our online shop.</p><a class="btn btn-outline btn-sm" href="merchandise.html">Read more</a></article>'''
save('news',shell('news','News',news,'news','','Updates from around the school.'))
save('school-notes',shell('school-notes','School Notes','<p>If you are an Old Sunningdalian or a former parent and you would like a copy of the School Notes from a previous term, please <a href="contact-us.html">get in touch with us</a>.</p>','news','','The termly record of school life.'))
save('merchandise',shell('merchandise','School Merchandise','<p>If you would like to order any items, please visit our online shop.</p><p><a class="btn btn-brass" href="'+LIVE+'news/sunningdale-school-merchandise/" rel="noopener">Sunningdale School Online Shop</a></p>','news','','Sunningdale School clothing and gifts.'))
# calendars
EV=json.load(open(os.path.join(os.path.dirname(__file__),'events.json')))
def cal(slug,title,kind):
    data=json.dumps(EV['calendar' if kind=='events' else 'fixtures'],ensure_ascii=False).replace('</','<\\/')
    note='Term dates are on the <a href="term-dates.html">Term Dates</a> page.' if kind=='events' else 'Matches are home (h) or away (a). Fixtures marked * are subject to confirmation; please check with the school office.'
    body=f'<div class="calendar" data-kind="{kind}"><div class="cal-bar"><button type="button" class="cal-prev" aria-label="Previous month">&larr;</button><label class="sr" for="cal-sel-{kind}">Choose month</label><select class="cal-sel" id="cal-sel-{kind}"></select><button type="button" class="cal-next" aria-label="Next month">&rarr;</button></div><div class="cal-grid" role="grid" aria-live="polite"></div><ul class="cal-list"></ul><p class="cal-empty" hidden>No entries this month.</p><script type="application/json" class="cal-data">{data}</script></div><p class="note">{note} For anything not listed, please <a href="contact-us.html">contact the school office</a>.</p>'
    save(slug,shell(slug,title,body,'news','',('Dates for parents and boys through the year.' if kind=='events' else 'Matches and fixtures for every team.'),aside=False,wide=True))
cal('calendar','School Calendar','events')
fx='';cur=None
for k,t in EV['fixtures']:
    m=datetime.date(int(k[:4]),int(k[4:6]),1).strftime('%B %Y')
    if m!=cur:
        fx+=('</dl>' if cur else '')+f'<h2>{m}</h2><dl class="rows">';cur=m
    fx+=f'<div><dt>{fd(k)}</dt><dd>{inline(t)}</dd></div>'
fx+='</dl><p class="note">Matches are home (h) or away (a). Fixtures marked * are subject to confirmation; please check with the school office.</p>'
save('fixture-list',shell('fixture-list','Fixture List',fx,'news','','Matches and fixtures for every team.'))
