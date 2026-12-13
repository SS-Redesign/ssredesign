"""Refresh news.json + assets/news/*.jpg from the school's Instagram feed (the LightWidget the school site embeds).
usage: python3 refresh_news.py <assets_news_dir>   (needs curl and Pillow)"""
import re,sys,os,json,html,subprocess,datetime
HERE=os.path.dirname(os.path.abspath(__file__))
WIDGET='https://cdn.lightwidget.com/widgets/a228ee6a6a675796b45b30b3371f0046.html'
UA='Mozilla/5.0'
KEEP=36
def curl(url,out=None):
    a=['curl','-sL','-m','40','-A',UA]+(['-o',out] if out else [])+[url]
    r=subprocess.run(a,capture_output=True,text=(out is None))
    return r.stdout if out is None else r.returncode==0
def date_of(code):
    A='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';n=0
    for ch in code[:11]: n=n*64+A.index(ch)
    return datetime.datetime.fromtimestamp(((n>>23)+1314220021721)/1000,datetime.timezone.utc).date().isoformat()
def title_of(t):
    t=re.sub(r'#\S+|@\S+','',t);t=re.sub(r'\s+',' ',t).strip()
    s=re.split(r'(?<=[.!?])\s',t)[0].rstrip('.!?')
    if len(s)>60: s=s[:60].rsplit(' ',1)[0]+'…'
    return s or 'News from Sunningdale'
def caption(code):
    curl(f'https://www.instagram.com/p/{code}/embed/captioned/','/tmp/_emb.html')
    h=open('/tmp/_emb.html',errors='ignore').read()
    m=re.search(r'class="Caption">.*?</a><br /><br />(.*?)<div class="CaptionComments"',h,re.S) or re.search(r'class="Caption">.*?</a><br /><br />(.*?)</div>',h,re.S)
    if not m: return None
    t=re.sub(r'<br\s*/?>','\n',m.group(1));return html.unescape(re.sub(r'<[^>]+>','',t)).strip()
def main(imgdir):
    os.makedirs(imgdir,exist_ok=True)
    path=os.path.join(HERE,'news.json');old=json.load(open(path)) if os.path.exists(path) else []
    have={n['code']:n for n in old}
    page=curl(WIDGET) or ''
    found=[]
    for m in re.finditer(r'<a class="lightwidget__link[^>]*href="(https://www\.instagram\.com/(?:p|reel)/([\w-]+)/)"[^>]*>(.*?)</a>',page,re.S):
        link,code,inner=m.groups();im=re.search(r'<img[^>]*src="([^"]+)"[^>]*alt="([^"]*)"',inner,re.S) or re.search(r'<img[^>]*src="([^"]+)"',inner)
        kind='video' if 'wrapper--video' in inner else 'carousel' if 'wrapper--carousel' in inner else 'image'
        found.append((code,link,html.unescape(im.group(1)),kind,html.unescape(im.group(2)) if im and im.lastindex>1 else ''))
    if not found: print('no posts found in feed; keeping existing news');return 0
    new=0
    for code,link,src,kind,alt in found:
        if code in have: continue
        dst=os.path.join(imgdir,code+'.jpg');img=None
        if curl(src,'/tmp/_i.jpg'):
            try:
                from PIL import Image
                im=Image.open('/tmp/_i.jpg').convert('RGB');im.thumbnail((900,900));im.save(dst,'JPEG',quality=82,optimize=True);img='assets/news/'+code+'.jpg'
            except Exception as e: print('image failed',code,e)
        full=caption(code) or alt
        have[code]={'code':code,'date':date_of(code),'link':link,'kind':kind,'alt':alt,'img':img,'full':full,'title':title_of(full)};new+=1
    posts=sorted(have.values(),key=lambda n:n['date'],reverse=True)[:KEEP]
    posts=[p for p in posts if p.get('img')]
    json.dump(posts,open(path,'w'),ensure_ascii=False,indent=1)
    print('news posts',len(posts),'new',new);return new
if __name__=='__main__': main(sys.argv[1])
