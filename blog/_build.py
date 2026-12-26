# Збирає блог у рамці запису контакту. Ліва колонка, вкладки й права колонка беруться з index.html під час збірки,
# тож головна лишається єдиним джерелом; у самій головній між маркерами <!--blog-…--> оновлюються список постів і лічильник.
# blog/posts.json (метадані) + blog/_src/<slug>.html (тіло) → blog/<slug>/index.html, blog/index.html, sitemap.xml.
# Запуск: python3 blog/_build.py            (файли з підкресленням GitHub Pages не публікує)
#         python3 blog/_build.py --mock DIR  — макет у DIR, без змін у репозиторії
import json,os,re,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOCK=sys.argv[sys.argv.index('--mock')+1] if '--mock' in sys.argv else None
BODY_DIR=os.environ.get('BODY_DIR') or f'{ROOT}/blog/_src'
SITE='https://maryberezhna.github.io/mariia-shutiak-site/'
MAIL='maryberezhna@gmail.com'
CALL='https://www.upwork.com/services/consultation/development-it-mariia-1794333999071603911'
HASH={'ov':'overview','pr':'activities','wf':'workflows','bl':'blog'}
BLOG_LEDE='What the platform does not do, what we built instead, and what I would do on day one.'

def esc(s): return s.replace('&','&amp;').replace('"','&quot;')
def meta(p): return f'{p["date"]} · {p["read"]}'

posts=json.load(open(f'{ROOT}/blog/posts.json'))
for p in posts:
    p['body']=open(f'{BODY_DIR}/{p["slug"]}.html').read().strip('\n')
    words=len(re.sub(r'<[^>]+>','',p['body']).split()); p['read']=f'{max(1,round(words/200))} min read'

def cards(rel):
    return ''.join(f'<a class="post" href="{rel}blog/{p["slug"]}/"><h2>{p["title"]}</h2><p>{p["summary"]}</p><span>{meta(p)}</span></a>' for p in posts)
def card_list(rel,current=None):
    return ''.join(f'<a class="bl{" on" if p["slug"]==current else ""}" href="{rel}blog/{p["slug"]}/"><b>{p["title"]}</b><span>{meta(p)}</span></a>' for p in posts)

# --- головна: вкладка Blog, її панель і картка праворуч ---
idx=open(f'{ROOT}/index.html').read()
n=len(posts)
tab=f'<button data-t="bl">Blog <span class="cnt">{n}</span></button>'
if 'data-t="bl"' in idx: idx=re.sub(r'<button data-t="bl">.*?</button>',tab,idx)
else: idx=re.sub(r'(<div class="ctabs"[^>]*>.*?)</div>',lambda m:m.group(1)+tab+'</div>',idx,count=1)
pane=f'''        <div class="pane" data-t="bl" hidden>
          <section class="panel blk"><div class="blk-h"><h2>Blog</h2><p>{BLOG_LEDE}</p></div><div class="list"><!--blog-pane-->{cards("")}<!--/blog-pane--></div></section>
        </div>
'''
if '<!--blog-pane-->' in idx: idx=re.sub(r'<!--blog-pane-->.*?<!--/blog-pane-->',lambda m:f'<!--blog-pane-->{cards("")}<!--/blog-pane-->',idx,flags=re.S)
else: idx=idx.replace('      </div>\n\n      <div class="col-r">',pane+'      </div>\n\n      <div class="col-r">',1)
card=f'''<details class="panel as" open><summary><h2>Blog</h2></summary>
          <!--blog-card-->{card_list("")}<!--/blog-card-->
          <a class="lnk" href="blog/" style="display:inline-block;text-decoration:none">All posts</a>
        </details>'''
if '<!--blog-card-->' in idx: idx=re.sub(r'<!--blog-card-->.*?<!--/blog-card-->',lambda m:f'<!--blog-card-->{card_list("")}<!--/blog-card-->',idx,flags=re.S)
else: idx=re.sub(r'<details class="panel as" open id="blog" data-blog hidden>.*?</details>',lambda m:card,idx,flags=re.S)
idx=re.sub(r"  fetch\('blog/posts\.json'\).*?\n",'',idx)
if "blog:'bl'" not in idx:
    idx=re.sub(r"(tabOf=\{[^}]*)\}",r"\1,blog:'bl'}",idx,count=1)
    idx=re.sub(r"(hashOf=\{[^}]*)\}",r"\1,bl:'blog'}",idx,count=1)
# посилання Blog у шапці більше не чекає на posts.json
idx=idx.replace('<a class="t" href="blog/" data-blog hidden>Blog</a>','<a class="t" href="blog/">Blog</a>')

# --- рамка для сторінок блогу: з уже оновленої головної ---
def block(cls):
    return re.search(rf'      <div class="{cls}">\n.*?\n      </div>\n',idx,re.S).group(0)
def relink(html,rel):
    html=re.sub(r'(href|src)="(?!https?:|mailto:|#|//)',rf'\1="{rel}',html)
    return html.replace('href="#',f'href="{rel}#')
def left(rel):
    h=relink(block('col-l'),rel)
    return h.replace('<h1>Mariia Shutiak</h1>',f'<a href="{rel}" style="text-decoration:none;color:inherit"><h1>Mariia Shutiak</h1></a>')
def right(rel,current=None):
    h=relink(block('col-r'),rel)
    return re.sub(r'<!--blog-card-->.*?<!--/blog-card-->',lambda m:card_list(rel,current),h,flags=re.S)
def tabs(rel):
    t=re.search(r'<div class="ctabs"[^>]*>.*?</div>',idx).group(0)
    t=re.sub(r'<button(?: class="on")? data-t="(\w+)">',lambda m:f'<a class="on" href="{rel}blog/">' if m.group(1)=='bl' else f'<a href="{rel}#{HASH[m.group(1)]}">',t)
    return t.replace('</button>','</a>')
head_tpl=re.search(r'<link rel="preconnect".*?<link rel="stylesheet" href="site.css">',idx,re.S).group(0)

def shell(rel,title,desc,canonical,ogtype,ld,center,current=None):
    css=head_tpl.replace('href="site.css"',f'href="{rel}site.css"')
    if MOCK: css+='\n<style>'+open(os.path.join(MOCK,'extra.css')).read()+'</style>'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{ogtype}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}mariia.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
{css}
</head>
<body class="blog">
<header class="top"><a class="logo" href="{rel}"><i>MS</i>Mariia Shutiak</a><span class="sp"></span><a class="t" href="{rel}blog/">Blog</a><a class="t" href="{rel}cv.pdf" download="Mariia_Shutiak_CV.pdf" data-cv hidden>Export CV</a></header>
<div class="shell">
  <main class="main">
    <div class="rec">
{left(rel)}
      <div class="col-c">
        {tabs(rel)}
        <div class="pane">
{center}
        </div>
      </div>

{right(rel,current)}
    </div>
    <div class="foot"><span>© 2026 Mariia Shutiak</span><span>Not affiliated with HubSpot, Inc.</span></div>
  </main>
</div>
<a class="mcta" href="{CALL}">Book a 30-min call →</a>
<script>
(()=>{{
  const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
  const MAIL='{MAIL}';
  if(matchMedia('(max-width:900px)').matches){{$$('.col-l details.key,.col-r details').forEach(d=>d.open=false)}}
  const cl=$('.col-l'),stick=()=>{{cl.style.top=Math.min(22,innerHeight-cl.offsetHeight-16)+'px'}};stick();addEventListener('resize',stick);if('ResizeObserver' in window)new ResizeObserver(stick).observe(cl);
  fetch('{rel}cv.pdf',{{method:'HEAD'}}).then(r=>{{if(r.ok)$$('[data-cv]').forEach(e=>e.hidden=false)}}).catch(()=>{{}});
  const ask=$('#ask');if(ask)ask.addEventListener('submit',e=>{{e.preventDefault();const q=$('#ask input').value.trim();location.href='mailto:'+MAIL+(q?'?subject='+encodeURIComponent(q):'')}});
}})();
</script>
</body>
</html>
'''

def out(path,html):
    full=os.path.join(MOCK or ROOT,path); os.makedirs(os.path.dirname(full),exist_ok=True); open(full,'w').write(html)

if MOCK:
    home=idx.replace('href="site.css"',f'href="file://{ROOT}/site.css"').replace('</head>','<style>'+open(os.path.join(MOCK,'extra.css')).read()+'</style>\n</head>')
    home=re.sub(r'(href|src)="(?!https?:|mailto:|#|//|file:)',rf'\1="file://{ROOT}/',home)
    out('home.html',home); REL=f'file://{ROOT}/'
else:
    open(f'{ROOT}/index.html','w').write(idx); REL=None

for p in posts:
    rel=REL or '../../'; url=f'{SITE}blog/{p["slug"]}/'
    ld={"@context":"https://schema.org","@type":"BlogPosting","headline":p['title'],"description":p['summary'],"datePublished":p['iso'],"dateModified":p.get('modified',p['iso']),"inLanguage":"en","url":url,"mainEntityOfPage":url,"image":SITE+"mariia.png","author":{"@type":"Person","@id":SITE+"#mariia","name":"Mariia Shutiak","url":SITE},"publisher":{"@type":"Person","name":"Mariia Shutiak"}}
    center=f'''          <article class="post-page">
            <div class="crumb2"><a href="{rel}blog/">← All posts</a><span>{meta(p)}</span></div>
            <div class="art">
              <h1>{p['title']}</h1>
              <p class="lede">{p['summary']}</p>
              <div class="body">
{p['body']}
              </div>
              <div class="art-end"><p>Have the same problem in your portal? Tell me what is not working, and we will look at it on a 30-minute call.</p><a class="btn btn-primary" href="{CALL}" target="_blank" rel="noopener">Book a call</a></div>
            </div>
          </article>'''
    out(f'blog/{p["slug"]}/index.html',shell(rel,f'{p["title"]} — Mariia Shutiak',esc(p['summary']),url,'article',ld,center,p['slug']))

rel=REL or '../'
ld={"@context":"https://schema.org","@type":"Blog","name":"Mariia Shutiak — notes from HubSpot projects","url":SITE+"blog/","author":{"@type":"Person","@id":SITE+"#mariia","name":"Mariia Shutiak"},"blogPost":[{"@type":"BlogPosting","headline":p["title"],"url":SITE+"blog/"+p["slug"]+"/","datePublished":p["iso"],"description":p["summary"]} for p in posts]}
center=f'''          <section class="post-page">
            <div class="crumb2"><a href="{rel}">← Mariia Shutiak</a><span>Blog · {n} post{"s" if n!=1 else ""}</span></div>
            <div class="bh"><h1>Notes from HubSpot projects</h1><p>{BLOG_LEDE}</p></div>
            <div class="list">{cards(rel)}</div>
          </section>'''
out('blog/index.html',shell(rel,'Blog — Mariia Shutiak, HubSpot consultant','Notes from HubSpot projects: '+BLOG_LEDE[0].lower()+BLOG_LEDE[1:],SITE+'blog/','website',ld,center))

if not MOCK:
    for p in posts: p.pop('body',None)
    json.dump(posts,open(f'{ROOT}/blog/posts.json','w'),ensure_ascii=False,indent=1)
    last=max(p["iso"] for p in posts)
    sm=f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{SITE}</loc><lastmod>{last}</lastmod></url>\n  <url><loc>{SITE}blog/</loc><lastmod>{last}</lastmod></url>\n'
    for p in posts: sm+=f'  <url><loc>{SITE}blog/{p["slug"]}/</loc><lastmod>{p.get("modified",p["iso"])}</lastmod></url>\n'
    open(f'{ROOT}/sitemap.xml','w').write(sm+'</urlset>\n')
print('built',n,'post(s)',('→ '+MOCK) if MOCK else '')
