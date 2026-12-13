import pages,home,news
import re,json,html as H
from sitecfg import TITLE,GROUPS,EYEBROW,group_of
OUT='/home/user/workspace/site/'
idx=[]
from news import NEWS
for slug,t in [('index','Home')]+[(p,TITLE[p]) for g in GROUPS for p in g[2]]:
    h=open(OUT+slug+'.html').read()
    m=re.search(r'<article class="prose[^>]*>(.*?)</article>',h,re.S) or re.search(r'<main id="main">(.*?)</main>',h,re.S)
    x=re.sub(r'<script.*?</script>','',m.group(1),flags=re.S);x=H.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x))).strip()
    lm=re.search(r'class=lede>([^<]*)',h)
    idx.append({'u':slug+'.html','t':t,'g':EYEBROW.get(group_of(slug),'') if slug!='index' else '','l':H.unescape(lm.group(1)) if lm else '','x':x[:600]})
for n in NEWS: idx.append({'u':'news-'+n['code']+'.html','t':n['title'],'g':'News','l':'','x':n['full'][:600]})
json.dump(idx,open(OUT+'search-index.json','w'),ensure_ascii=False,separators=(',',':'))
