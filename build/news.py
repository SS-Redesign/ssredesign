import json,os,re,datetime,html
from lib import esc
from sitecfg import *
from pages import save
NEWS=json.load(open(os.path.join(os.path.dirname(__file__),'news.json')))
def fdate(d):
    x=datetime.date.fromisoformat(d);return f'{x.day} {x.strftime("%B %Y")}'
def parts(n):
    t=n['full']; tags=re.findall(r'#\w+',t)
    body=re.sub(r'#\w+','',t)
    body=re.sub(r'\b(?:PrepSchool BoardingSchool IndependentEducation LearningThroughPlay SchoolLife)\b','',body)
    paras=[re.sub(r'[ \t]+',' ',p).strip() for p in re.split(r'\n\s*\n',body) if p.strip()]
    paras=[p.replace('\n','<br>') for p in paras]
    return paras,tags
def link_at(s):
    s=esc(s).replace('&lt;br&gt;','<br>')
    return re.sub(r'@([\w.]+?)(?=[\s.,]|$)',lambda m:f'<a href="https://www.instagram.com/{m.group(1)}/" rel="noopener">@{m.group(1)}</a>',s)
def excerpt(n,k=130):
    paras,_=parts(n);t=re.sub(r'\s+',' ',re.sub(r'<br>',' ',paras[0]))
    t=re.sub(r'@(\S+)',r'\1',t)
    return t if len(t)<=k else t[:k].rsplit(' ',1)[0]+'…'
def card(n):
    badge='<span class="badge">'+('Video' if n['kind']=='video' else 'Photos' if n['kind']=='carousel' else '')+'</span>' if n['kind']!='image' else ''
    return f'<a class="path news-card" href="news-{n["code"]}.html"><span class="news-fig"><img class="news-img" src="{n["img"]}" alt="" width="900" height="900" loading="lazy">{badge}</span><span class="path-t"><span class="note">{fdate(n["date"])}</span><h3>{esc(n["title"])}</h3><p>{esc(excerpt(n))}</p><span class="textlink">Read more &rarr;</span></span></a>'
def grid(items): return '<div class="path-grid news-grid">'+''.join(card(n) for n in items)+'</div>'
SRC='https://www.instagram.com/sunningdalesch/'
body=('<p>The latest from around the school, taken from the school’s Instagram account. Open any story to read it in full, or follow the link to see the original post.</p>'
 +grid(NEWS)+
 '<div class="news-follow"><h2>Follow Sunningdale</h2><p>More photographs and film from school life are on our social channels.</p><div class="contact-row">'
 f'<a class="btn btn-brass" href="{SRC}" rel="noopener">Instagram</a><a class="btn btn-outline" href="https://en-gb.facebook.com/SunningdaleSchool/" rel="noopener">Facebook</a><a class="btn btn-outline" href="https://twitter.com/sunningdalesch?lang=en" rel="noopener">X</a><a class="btn btn-outline" href="{LIVE}news/" rel="noopener">School news page</a></div>'
 '<p class="note">Looking for school clothing? Visit the <a href="merchandise.html">School Merchandise</a> page.</p></div>')
save('news',shell('news','News',body,'news','','Stories, results and photographs from around the school.',aside=False,wide=True))
for i,n in enumerate(NEWS):
    paras,tags=parts(n)
    prev=NEWS[i+1] if i+1<len(NEWS) else None; nxt=NEWS[i-1] if i>0 else None
    nav=''.join(f'<a class="{c}" href="news-{x["code"]}.html"><span class="note">{l}</span><strong>{esc(x["title"])}</strong></a>' for c,l,x in (('pn-prev','&larr; Earlier',prev),('pn-next','Later &rarr;',nxt)) if x)
    watch='Watch on Instagram' if n['kind']=='video' else 'View on Instagram'
    b=(f'<div class="post"><figure class="post-fig"><img src="{n["img"]}" alt="{esc(n["title"])}" width="900" height="900"></figure><div class="post-text">'
       +''.join(f'<p>{link_at(p)}</p>' for p in paras)
       +('<ul class="tags">'+''.join(f'<li>{t}</li>' for t in tags)+'</ul>' if tags else '')
       +f'<div class="contact-row"><a class="btn btn-brass" href="{n["link"]}" rel="noopener">{watch}</a><a class="btn btn-outline" href="news.html">All news</a></div>'
       +f'<p class="note">Originally posted on the school’s <a href="{SRC}" rel="noopener">Instagram account</a> on {fdate(n["date"])}.</p></div></div>'
       +f'<nav class="post-nav" aria-label="More news">{nav}</nav>')
    save('news-'+n['code'],shell('news-'+n['code'],n['title'],b,'news',excerpt(n,150),fdate(n['date'])+(' · Video' if n['kind']=='video' else ''),aside=False,wide=True))
