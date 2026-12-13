"""Turn fetched calendar / fixture page text (markdown tables) into events.json.
usage: python3 refresh_calendar.py calendar.txt fixtures.txt"""
import re,sys,json,datetime,os
MON={m:i for i,m in enumerate('January February March April May June July August September October November December'.split(),1)}
def parse(txt):
    out=[];ym=None
    for line in txt.splitlines():
        h=re.match(r'### (\w+) (\d{4})\s*$',line)
        if h and h.group(1) in MON: ym=(int(h.group(2)),MON[h.group(1)]);continue
        if not ym or not line.startswith('|') or line.startswith('|--') or line.startswith('|Monday|'): continue
        for cell in line.strip('|').split('|'):
            cell=cell.strip()
            m=re.match(r'^\w+ (\d+)(?:st|nd|rd|th) \w+ \d+(?: - (.*))?$',cell)
            if not m or not m.group(2): continue
            d=datetime.date(ym[0],ym[1],int(m.group(1))).strftime('%Y%m%d')
            for ev in re.split(r' - (?=\d{1,2}:\d{2} [ap]m – \d)',m.group(2)):
                ev=re.sub(r'^\d{1,2}:\d{2} [ap]m – \d{1,2}:\d{2} [ap]m\s*','',ev).strip()
                if ev: out.append([d,ev])
    return out
if __name__=='__main__':
    cal=parse(open(sys.argv[1]).read());fx=parse(open(sys.argv[2]).read())
    if len(cal)<5: sys.exit('calendar parse looks wrong ('+str(len(cal))+' events); keeping existing data')
    p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'events.json')
    json.dump({'calendar':cal,'fixtures':fx},open(p,'w'),ensure_ascii=False,indent=0)
    print('calendar',len(cal),'fixtures',len(fx))
