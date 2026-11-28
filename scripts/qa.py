import os,re,json,glob,sys
from urllib.parse import urljoin
from bs4 import BeautifulSoup
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAND=sys.argv[1] if len(sys.argv)>1 else 'Ceratec|Kharadi'   # brand regex: python3 scripts/qa.py "Name|Locality"
files=[f for f in glob.glob(ROOT+'/**/*.html',recursive=True) if '/scripts/' not in f]
bad=[];titles={};descs={}
CUR=['/index.html']
def exists(u):
    u=u.split('#')[0].split('?')[0]
    if not u or u.startswith(('http','mailto','tel','data')):return True
    if not u.startswith('/'):u=urljoin(CUR[0],u)       # relative links (UA, Serenia) resolve against the page
    p=os.path.join(ROOT,u.lstrip('/'))
    return os.path.exists(p) or os.path.exists(os.path.join(p,'index.html'))
for f in sorted(files):
    rel=f[len(ROOT):];CUR[0]=rel;s=BeautifulSoup(open(f,encoding='utf8').read(),'html.parser')
    t=s.title.string;_m=s.find('meta',{'name':'description'});d=_m['content'] if _m else ''
    if not _m and rel not in('/404.html','/thank-you/index.html'):bad.append((rel,'no description'))
    if len(t)>60:bad.append((rel,'title>60',len(t)))
    if len(d)>160:bad.append((rel,'desc>160',len(d)))
    titles.setdefault(t,[]).append(rel);descs.setdefault(d,[]).append(rel)
    h1=s.find_all('h1')
    if len(h1)!=1:bad.append((rel,'h1 count',len(h1)))
    elif not re.search(BRAND,h1[0].get_text()) :bad.append((rel,'h1 brand',h1[0].get_text()))
    if not s.find('link',{'rel':'canonical'}):bad.append((rel,'canonical'))
    if s.html.get('lang')!='en-IN':bad.append((rel,'lang'))
    for im in s.find_all('img'):
        a=im.get('alt')
        if a is None:bad.append((rel,'img no alt',im.get('src')))
        elif a and not re.search(BRAND,a) and im.get('id')!='lbImg':bad.append((rel,'alt lacks name',a))
        if im.get('id')!='lbImg' and not (im.get('width') and im.get('height')):bad.append((rel,'img no dims',im.get('src')))
        if im.get('src') and not exists(im['src']):bad.append((rel,'img missing',im['src']))
    for el in s.select('[data-alt]'):
        if not re.search(BRAND,el['data-alt']):bad.append((rel,'data-alt',el['data-alt']))
    for a in s.find_all(['a','link','script','source']):
        u=a.get('href') or a.get('src')
        if u and not exists(u):bad.append((rel,'broken',u))
    for sc in s.find_all('script',{'type':'application/ld+json'}):
        try:json.loads(sc.string)
        except Exception as e:bad.append((rel,'jsonld',str(e)))
    raw=open(f,encoding='utf8').read()
    for tag in ('div','section','main','article','aside','table','ul','ol','details','nav','header','footer','figure'):
        o=len(re.findall(r'<'+tag+r'[\s>]',raw));c=raw.count('</'+tag+'>')
        if o!=c:bad.append((rel,'unbalanced <'+tag+'>',f'{o} open / {c} close'))
    rob=s.find('meta',{'name':'robots'})['content']
    if rel in('/thank-you/index.html','/404.html') and 'noindex' not in rob:bad.append((rel,'should be noindex'))
    if rel not in('/thank-you/index.html','/404.html') and 'noindex' in rob:bad.append((rel,'unexpected noindex'))
    for v in s.find_all(['link','script']):
        u=v.get('href') or v.get('src') or ''
        if u.startswith('/') and u.split('?')[0].endswith(('.css','.js')) and '?v=' not in u and 'cdn' not in u:bad.append((rel,'no ?v',u))
for k,v in list(titles.items())+list(descs.items()):
    if len(v)>1:bad.append(('duplicate',k[:60],v))
# FAQ schema == visible
h=BeautifulSoup(open(ROOT+'/index.html',encoding='utf8').read(),'html.parser')
vis=[(d.summary.get_text().strip(),d.p.get_text().strip()) for d in h.select('div.faq details')]
for sc in h.find_all('script',{'type':'application/ld+json'}):
    j=json.loads(sc.string)
    for n in j.get('@graph',[]):
        if n.get('@type')=='FAQPage':
            sch=[(q['name'],q['acceptedAnswer']['text']) for q in n['mainEntity']]
            if sch!=vis:bad.append(('index','FAQ mismatch'))
# sitemap
sm=re.findall(r'<loc>(.*?)</loc>',open(ROOT+'/sitemap.xml').read())
for u in sm:
    if not exists(u.replace('https://ceratecentralpark.com','')):bad.append(('sitemap','missing',u))
idx=[f[len(ROOT):] for f in files if not any(x in f for x in('thank-you','404','sitemap/index'))]
print('pages',len(files),'indexable',len(idx),'sitemap urls',len(sm))
words={}
for f in files:
    s=BeautifulSoup(open(f,encoding='utf8').read(),'html.parser');m=s.find('main') or s.find('article') or s.body;words[f[len(ROOT):]]=len(m.get_text().split())
print({k.replace('/index.html',''):v for k,v in words.items()})
print('PROBLEMS:',len(bad))
for b in bad:print(b)
