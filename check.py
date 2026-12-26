#!/usr/bin/env python3
"""Check generated pages, internal navigation and production assets."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET
import re

ROOT=Path(__file__).resolve().parent
DOMAIN='nimble-rivet.github.io'
GAMES={'clinklock':'ClinkLock 0.14.1','shelltown':'Shell Town 0.2.0','foldhome':'Fold Home 0.1.0','ribbonrush':'Ribbon Rush 0.2.0','dewgarden':'Dew Garden 0.1.0','catnap':'Cat Nap 0.1.0 (1)','stampfactory':'Stamp Factory 0.1.0','nesties':'Nesties 0.1.0 (1)'}
GAME_PAGES={slug:{lang:('' if lang=='ru' else lang+'-')+f'privacy-{slug}.html'
           for lang in ('ru','en','fr','de','es')} for slug in GAMES}

class Page(HTMLParser):
 def __init__(self,text):
  super().__init__(convert_charrefs=True)
  self.ids=set();self.duplicate_ids=[];self.refs=[];self.h1=0;self.lang=None;self.images=[];self.runtime_scripts=[]
  self.canonical=[];self.alternates={};self.languages={};self.current=[]
  self.feed(text)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get('id'):
   if a['id'] in self.ids:self.duplicate_ids.append(a['id'])
   self.ids.add(a['id'])
  if tag=='html':self.lang=a.get('lang')
  if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a.get('href'))
  if tag=='link' and a.get('rel')=='alternate':self.alternates[a.get('hreflang')]=a.get('href')
  if tag=='a' and 'hreflang' in a:
   self.languages[a['hreflang']]=a.get('href')
   if a.get('aria-current')=='page':self.current.append(a['hreflang'])
  if tag=='h1':self.h1+=1
  if tag=='img':self.images.append(a)
  if tag=='script' and a.get('type')!='application/ld+json':self.runtime_scripts.append(a)
  for k in ('href','src'):
   if k in a:self.refs.append(a[k])

def target(url,page):
 u=urlsplit(url)
 if u.scheme in ('mailto','tel','data'):return None,None
 if u.netloc and u.netloc!=DOMAIN:return None,None
 path=unquote(u.path)
 p=ROOT/path.lstrip('/') if path.startswith('/') else page.parent/path if path else page
 if p.is_dir():p=p/'index.html'
 return p,u.fragment

def main():
 pages={p:Page(p.read_text()) for p in ROOT.rglob('*.html') if '.git' not in p.parts}
 errors=[];checked=0
 for p,page in pages.items():
  label=str(p.relative_to(ROOT))
  if page.h1!=1:errors.append(f'{label}: expected one h1, got {page.h1}')
  if page.lang not in ('ru','en') and all(pageset.get(page.lang)!=label for pageset in GAME_PAGES.values()):errors.append(f'{label}: missing or incorrect language')
  if page.duplicate_ids:errors.append(f'{label}: duplicate IDs {page.duplicate_ids}')
  if page.runtime_scripts:errors.append(f'{label}: unexpected runtime JavaScript')
  for im in page.images:
   if 'alt' not in im:errors.append(f'{label}: image without alt')
  for ref in page.refs:
   dest,anchor=target(ref,p)
   if dest is None:continue
   checked+=1
   if not dest.exists():errors.append(f'{label}: missing {ref}')
   elif anchor and dest in pages and anchor not in pages[dest].ids:errors.append(f'{label}: missing fragment {ref}')
 sitemap=[]
 for item in ET.parse(ROOT/'sitemap.xml').getroot():
  url=item.find('{http://www.sitemaps.org/schemas/sitemap/0.9}loc').text
  sitemap.append(url)
  dest,_=target(url,ROOT/'index.html')
  if not dest or not dest.exists():errors.append(f'sitemap: missing {url}')
 css=(ROOT/'style.css').read_text()
 for value in re.findall(r'url\([\'\"]?([^\)\'\"]+)',css):
  if not (ROOT/value).is_file():errors.append(f'CSS asset missing: {value}')
 for lang in ('ru','en'):
  for app in ('retendly','listback','matcholio','site'):
   p=ROOT/(('en-' if lang=='en' else '')+'privacy-'+app+'.html')
   source=p.read_text()
   for required in ('Nimble Rivet','nimblerivet@gmail.com'):
    if required not in source:errors.append(f'{p.relative_to(ROOT)}: missing {required}')
 bilingual={'paintscanner':'PaintScanner','scoopstory':'Scoop Story 0.2.0','dinodig':'Dino Dig 0.2.0'}
 for slug,product in bilingual.items():
  links={'ru':f'/privacy-{slug}.html','en':f'/en-privacy-{slug}.html'}
  urls={lang:'https://'+DOMAIN+link for lang,link in links.items()}
  for lang,link in links.items():
   path=ROOT/link.lstrip('/')
   page=pages.get(path)
   if page is None:
    errors.append(f'Missing policy {link}')
    continue
   if page.lang!=lang or page.current!=[lang] or page.languages!=links:
    errors.append(f'{link}: incorrect language selection or switch')
   if page.canonical!=[urls[lang]] or page.alternates!={**urls,'x-default':urls['ru']}:
    errors.append(f'{link}: incorrect canonical or translation link')
   index=ROOT/('privacy.html' if lang=='ru' else 'en-privacy.html')
   if index not in pages or link not in pages[index].refs:errors.append(f'{link}: missing privacy index link')
   if sitemap.count(urls[lang])!=1:errors.append(f'{link}: missing or duplicate sitemap link')
   article=path.read_text().split('<article')[-1].split('</article>')[0]
   for required in (product,'Nimble Rivet','mailto:nimblerivet@gmail.com'):
    if required not in article:errors.append(f'{link}: missing {required}')
 rail={'ru':'/privacy-railyard.html','en':'/en-privacy-railyard.html'}
 rail_urls={lang:'https://'+DOMAIN+link for lang,link in rail.items()}
 for lang,link in rail.items():
  path=ROOT/link.lstrip('/')
  page=pages.get(path)
  if page is None:
   errors.append(f'Missing policy {link}')
   continue
  if page.lang!=lang or page.current!=[lang] or page.languages!=rail:
   errors.append(f'{link}: incorrect language selection or switch')
  if page.canonical!=[rail_urls[lang]] or page.alternates!={**rail_urls,'x-default':rail_urls['ru']}:
   errors.append(f'{link}: incorrect canonical or translation link')
  index=ROOT/('privacy.html' if lang=='ru' else 'en-privacy.html')
  if index not in pages or link not in pages[index].refs:errors.append(f'{link}: missing privacy index link')
  if sitemap.count(rail_urls[lang])!=1:errors.append(f'{link}: missing or duplicate sitemap link')
  article=path.read_text().split('<article')[-1].split('</article>')[0]
  for required in ('Rail Yard','Nimble Rivet','mailto:nimblerivet@gmail.com'):
   if required not in article:errors.append(f'{link}: missing {required}')
 for slug,names in GAME_PAGES.items():
  switches={lang:'/'+name for lang,name in names.items()}
  alternates={lang:'https://'+DOMAIN+link for lang,link in switches.items()}
  alternates['x-default']=alternates['ru']
  for lang,name in names.items():
   path=ROOT/name
   if path not in pages:
    errors.append(f'Missing policy {name}')
    continue
   page=pages[path]
   if page.lang!=lang or page.current!=[lang]:errors.append(f'{name}: incorrect language selection')
   if page.canonical!=[alternates[lang]]:errors.append(f'{name}: incorrect canonical URL')
   if page.alternates!=alternates or page.languages!=switches:errors.append(f'{name}: wrong translation links')
   if sitemap.count(alternates[lang])!=1:errors.append(f'{name}: missing or duplicate sitemap link')
   if lang in ('ru','en'):
    index=ROOT/('privacy.html' if lang=='ru' else 'en-privacy.html')
    if index not in pages or switches[lang] not in pages[index].refs:errors.append(f'{name}: missing privacy index link')
   article=path.read_text().split('<article')[-1].split('</article>')[0]
   for required in (GAMES[slug],'Nimble Rivet','mailto:nimblerivet@gmail.com'):
    if required not in article:errors.append(f'{name}: missing {required}')
 if len(pages)!=13+2*len(bilingual)+len(rail)+sum(map(len,GAME_PAGES.values())):errors.append(f'Expected {13+2*len(bilingual)+len(rail)+sum(map(len,GAME_PAGES.values()))} HTML pages; got {len(pages)}')
 if errors:raise SystemExit('\n'.join(errors))
 print(f'PASS: {len(pages)} pages; {checked} internal links/assets; sitemap, image descriptions, policies, language attributes and headings.')

if __name__=='__main__':main()
