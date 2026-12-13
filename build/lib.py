import re,html,os
import os as _os
_H=_os.path.dirname(_os.path.abspath(__file__));_P=_os.path.dirname(_H)
OUTDIR=_os.environ.get('SS_OUT') or (_P+'/' if _os.path.exists(_P+'/style.css') else _P+'/site/')
C=_H+'/content/'
def rd(n): return open(C+n+'.md').read()
def esc(s): return html.escape(s,quote=False)
def inline(s):
    s=esc(s)
    s=re.sub(r'\*\*\s*(.+?)\s*\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'__(.+?)__',r'<strong>\1</strong>',s)
    s=re.sub(r'\b([\w.+-]+@[\w-]+(?:\.[\w-]+)+)',r'<a href="mailto:\1">\1</a>',s)
    return s
FIX=[('Sunnindgale','Sunningdale'),('the the','the'),('Destionations','Destinations'),('200 then','2000, then'),('a boys so','a boy so'),('They love building','They love building'),('There a very few','There are very few'),('knows each boys','knows each boy'),('The learn spreadsheet','They learn spreadsheet'),('who are keen','who are keen'),('those are keen','those who are keen'),('need to right level','need the right level'),('our even our own','or even our own'),('may be a that','may be that')]
def fix(s):
    for a,b in FIX: s=s.replace(a,b)
    return s
def md(t,skip_h1=True):
    t=fix(t); out=[]; lines=t.split('\n'); i=0; para=[]; lst=[]
    def fp():
        nonlocal para
        if para: out.append('<p>'+inline(' '.join(para))+'</p>'); para=[]
    def fl():
        nonlocal lst
        if lst: out.append('<ul>'+''.join('<li>'+inline(x)+'</li>' for x in lst)+'</ul>'); lst=[]
    while i<len(lines):
        l=lines[i].rstrip()
        if not l.strip(): fp();fl();i+=1;continue
        m=re.match(r'(#{1,4})\s+(.*)',l)
        if m:
            fp();fl();n=len(m.group(1))
            if n==1 and skip_h1: i+=1;continue
            lv={1:'h2',2:'h3',3:'h4',4:'h4'}[n]
            out.append(f'<{lv}>{inline(m.group(2))}</{lv}>');i+=1;continue
        if l.startswith('- '): fp();lst.append(l[2:]);i+=1;continue
        if l.startswith('|'):
            fp();fl();rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                if not re.match(r'\|[-|]+\|?$',lines[i].strip()): rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i+=1
            out.append('<div class="tablewrap"><table>'+'<thead><tr>'+''.join(f'<th>{inline(c)}</th>' for c in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{inline(c)}</td>' for c in r)+'</tr>' for r in rows[1:])+'</tbody></table></div>');continue
        para.append(l.strip());i+=1
    fp();fl();return '\n'.join(out)
