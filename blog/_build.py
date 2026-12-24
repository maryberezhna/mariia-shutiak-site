# Збирає блог: blog/posts.json (метадані) + blog/_src/<slug>.html (тіло) → blog/<slug>/index.html і blog/index.html.
# Запуск: python3 blog/_build.py   (файли з підкресленням GitHub Pages не публікує)
import json,os,re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE='https://maryberezhna.github.io/mariia-shutiak-site/'
MAIL='maryberezhna@gmail.com'; LI='https://www.linkedin.com/in/mary-berezhna/'; GH='https://github.com/maryberezhna'
UP='https://www.upwork.com/freelancers/~017b0007e3aa6b8979'; CALL='https://www.upwork.com/services/consultation/development-it-mariia-1794333999071603911'
EXT='target="_blank" rel="me noopener"'
GHSVG='<svg class="fill" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.1.79-.25.79-.56v-2.17c-3.2.7-3.87-1.37-3.87-1.37-.52-1.33-1.28-1.68-1.28-1.68-1.04-.71.08-.7.08-.7 1.15.08 1.76 1.19 1.76 1.19 1.03 1.76 2.69 1.25 3.35.96.1-.75.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.68 0-1.26.45-2.28 1.19-3.09-.12-.29-.52-1.46.11-3.04 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.78 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.58.23 2.75.11 3.04.74.81 1.19 1.83 1.19 3.09 0 4.41-2.69 5.38-5.25 5.67.41.36.78 1.06.78 2.13v3.16c0 .31.21.67.8.56A11.5 11.5 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5z"/></svg>'
REVIEWS=[('She understands how things connect, spots what&#x27;s missing, and comes up with solutions that actually make work easier.','GlobalLedger, Switzerland'),
 ('Would really recommend Mariia for anyone looking for a HubSpot expert.','CEO, Netto.eco, Norway'),
 ('Maria is wonderful to work with. She is responsive, collaborative, flexible and knowledgeable. I will be using her services again for future projects. Thank you, Mariia.','Nagoya International School, Japan')]

def left(rel):
    return f'''      <div class="col-l">
        <section class="panel idc">
          <details class="menu"><summary>Actions ▾</summary><div class="menu-l"><a href="mailto:{MAIL}">Send email</a><a href="{LI}" {EXT}>Open LinkedIn</a><a href="{GH}" {EXT}>Open GitHub</a><a href="{UP}" {EXT}>Open Upwork profile</a><a href="{rel}">Open profile page</a></div></details>
          <div class="who">
            <div class="av"><img src="{rel}mariia-avatar.png" alt="Mariia Shutiak" width="240" height="240"></div>
            <div><a href="{rel}" style="text-decoration:none;color:inherit"><h1 style="font-size:22px;font-weight:500;line-height:1.2">Mariia Shutiak</h1></a><div class="role">HubSpot consultant &amp; developer</div><a class="ml" href="mailto:{MAIL}">{MAIL}<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M19 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1h5"/></svg></a></div>
          </div>
          <div class="acts">
            <a class="act" href="mailto:{MAIL}"><span><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg></span>Email</a>
            <a class="act" href="{LI}" {EXT}><span><b>in</b></span>LinkedIn</a>
            <a class="act" href="{GH}" {EXT}><span>{GHSVG}</span>GitHub</a>
            <a class="act" href="{UP}" {EXT}><span><b>Up</b></span>Upwork</a>
            <a class="act" href="{CALL}" {EXT}><span><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg></span>Book a call</a>
          </div>
          <a class="btn btn-primary btn-lg cta-main" href="{CALL}">Book a 30-min call →</a>
          <p class="cta-note">On Upwork, 30 or 60 minutes · or just <a href="mailto:{MAIL}">email me</a></p>
        </section>
        <details class="panel key" open>
          <summary><h2>Key information</h2></summary>
          <dl>
            <div><dt>HubSpot</dt><dd><i class="dot"></i>Since 2017</dd></div>
            <div><dt>Track record</dt><dd>15 portals · 9 countries</dd></div>
            <div><dt>Upwork</dt><dd><a href="{UP}" {EXT}>Top 10% · 100% Job Success</a></dd></div>
            <div><dt>Location</dt><dd>Berlin from January 2027 · clients worldwide</dd></div>
            <div><dt>Languages</dt><dd>English, Ukrainian</dd></div>
          </dl>
        </details>
      </div>
'''

def right(rel, more_posts_json='[]'):
    revs=''.join(f'          <div class="rev"><span class="stars" aria-label="5 of 5 stars">★★★★★</span><q>{q}</q><small>{a}</small></div>\n' for q,a in REVIEWS)
    return f'''      <div class="col-r">
        <details class="panel as" open id="work"><summary><h2>Work with me</h2></summary>
          <a class="as-row" href="{CALL}" {EXT}><b class="lk">Book a 30-min call</b><span>On Upwork · 30 or 60 minutes</span></a>
          <a class="as-row" href="mailto:{MAIL}"><b class="lk">Email me</b><span>Tell me what is not working in your portal</span></a>
          <a class="as-row" href="{rel}#hire"><b class="lk">Hourly or a fixed project</b><span>On Upwork or under a direct contract</span></a>
        </details>
        <details class="panel as" open id="more" data-more hidden><summary><h2>More posts</h2></summary>
          <div id="more-list"></div>
        </details>
        <details class="panel as" open id="reviews"><summary><h2>Reviews</h2></summary>
{revs}          <a class="lnk" href="{rel}#reviews" style="display:inline-block;text-decoration:none">All 6 reviews</a>
        </details>
      </div>
'''

def shell(rel, title, desc, canonical, ogtype, ld, center, more_src=None, current=''):
    js_more=''
    if more_src:
        js_more=f"""  fetch('{more_src}').then(r=>r.ok?r.json():[]).then(ps=>{{ps=(Array.isArray(ps)?ps:[]).filter(p=>p.slug!=='{current}').slice(0,3);if(!ps.length)return;const l=$('#more-list');ps.forEach(p=>{{const a=document.createElement('a');a.className='bl';a.href='{rel}blog/'+p.slug+'/';const b=document.createElement('b');b.textContent=p.title;const sp=document.createElement('span');sp.textContent=p.date+(p.read?' · '+p.read:'');a.append(b,sp);l.append(a)}});$$('[data-more]').forEach(e=>e.hidden=false)}}).catch(()=>{{}});\n"""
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
<link rel="icon" href="{SITE}favicon.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="{SITE}apple-touch-icon.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lexend+Deca:wght@300;400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,500;8..60,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel}site.css">
</head>
<body class="blog">
<header class="top"><a class="logo" href="{rel}"><i>MS</i>Mariia Shutiak</a></header>
<div class="shell">
  <main class="main">
    <div class="rec">
{left(rel)}
      <div class="col-c">
{center}
      </div>

{right(rel)}
    </div>
    <div class="foot"><span>© 2026 Mariia Shutiak</span><span>Not affiliated with HubSpot, Inc.</span></div>
  </main>
</div>
<a class="mcta" href="{CALL}">Book a 30-min call →</a>
<script>
(()=>{{
  const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
  if(matchMedia('(max-width:900px)').matches){{$$('.col-l details.key,.col-r details').forEach(d=>d.open=false)}}
{js_more}  document.addEventListener('click',e=>{{const m=$('.menu');if(m&&m.open&&!m.contains(e.target))m.open=false}});
  const bar=$('.mcta'),main=$('.cta-main');
  if('IntersectionObserver' in window)new IntersectionObserver(([e])=>bar.classList.toggle('show',!e.isIntersecting&&e.boundingClientRect.top<0)).observe(main);
}})();
</script>
</body>
</html>
'''

def esc(s): return s.replace('&','&amp;').replace('"','&quot;')

posts=json.load(open(f'{ROOT}/blog/posts.json'))
for p in posts:
    body=open(f'{ROOT}/blog/_src/{p["slug"]}.html').read().strip('\n')
    words=len(re.sub(r'<[^>]+>','',body).split()); p['read']=f'{max(1,round(words/200))} min read'
    url=f'{SITE}blog/{p["slug"]}/'
    ld={"@context":"https://schema.org","@type":"BlogPosting","headline":p['title'],"description":p['summary'],"datePublished":p['iso'],"dateModified":p.get('modified',p['iso']),"inLanguage":"en","url":url,"mainEntityOfPage":url,"image":SITE+"mariia.png","author":{"@type":"Person","@id":SITE+"#mariia","name":"Mariia Shutiak","url":SITE},"publisher":{"@type":"Person","name":"Mariia Shutiak"}}
    center=f'''        <article class="panel">
          <div class="crumb2"><a href="../">← Blog</a><span>{p['date']} · {p['read']}</span></div>
          <div class="art">
            <h1>{p['title']}</h1>
            <p class="lede">{p['summary']}</p>
            <div class="body">
{body}
            </div>
            <div class="art-end"><p>Have the same problem in your portal? Tell me what is not working, and we will look at it on a 30-minute call.</p><a class="btn btn-primary" href="{CALL}">Book a call</a></div>
          </div>
        </article>'''
    os.makedirs(f'{ROOT}/blog/{p["slug"]}',exist_ok=True)
    open(f'{ROOT}/blog/{p["slug"]}/index.html','w').write(shell('../../',f'{p["title"]} — Mariia Shutiak',esc(p['summary']),url,'article',ld,center,'../posts.json',p['slug']))
json.dump(posts,open(f'{ROOT}/blog/posts.json','w'),ensure_ascii=False,indent=1)

cards=''.join(f'<a class="post" href="{p["slug"]}/"><h2>{p["title"]}</h2><p>{p["summary"]}</p><span>{p["date"]} · {p["read"]}</span></a>' for p in posts)
ld={"@context":"https://schema.org","@type":"Blog","name":"Mariia Shutiak — notes from HubSpot projects","url":SITE+"blog/","author":{"@type":"Person","@id":SITE+"#mariia","name":"Mariia Shutiak"},"blogPost":[{"@type":"BlogPosting","headline":p["title"],"url":SITE+"blog/"+p["slug"]+"/","datePublished":p["iso"],"description":p["summary"]} for p in posts]}
center=f'''        <section class="panel">
          <div class="crumb2"><a href="../">← Mariia Shutiak</a><span>Blog · {len(posts)} post{"s" if len(posts)!=1 else ""}</span></div>
          <div class="bh"><h1>Notes from HubSpot projects</h1><p>What the platform does not do, what we built instead, and what I would do on day one.</p></div>
          <div class="list">{cards}</div>
        </section>'''
open(f'{ROOT}/blog/index.html','w').write(shell('../','Blog — Mariia Shutiak, HubSpot consultant','Notes from HubSpot projects: what the platform does not do, what we built instead, and what I would do on day one.',SITE+'blog/','website',ld,center))

# sitemap
sm=f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{SITE}</loc><lastmod>{max(p["iso"] for p in posts)}</lastmod></url>\n  <url><loc>{SITE}blog/</loc><lastmod>{max(p["iso"] for p in posts)}</lastmod></url>\n'
for p in posts: sm+=f'  <url><loc>{SITE}blog/{p["slug"]}/</loc><lastmod>{p.get("modified",p["iso"])}</lastmod></url>\n'
open(f'{ROOT}/sitemap.xml','w').write(sm+'</urlset>\n')
print('built',len(posts),'post(s)')
