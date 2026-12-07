#!/usr/bin/env python3
"""Generate the static pages from the website's JSON data; Python 3 standard library only."""
from pathlib import Path
import json,html,re,urllib.parse,itertools
ROOT=Path(__file__).resolve().parent.parent
D=ROOT/'data'
def load(n):return json.loads((D/(n+'.json')).read_text())
def e(s):return html.escape(str(s),quote=True)
def link(u,t):return f'<a href="{e(u)}">{e(t)}</a>'
P=sorted(load('publications'),key=lambda x:-x['year']);S=load('students');R=load('projects');N=load('news');A=load('activities')
NAV=[('index.html','Home'),('research.html','Research'),('publications.html','Publications'),('students.html','Students'),('activities.html','Activities'),('news.html','News')]
SCH='https://scholar.google.ca/citations?user=eRcqOkcAAAAJ&hl=en';OLD='https://sites.google.com/view/perryxi/'
def page(file,title,body,desc):
 nav=''.join(f'<a href="{u}"'+(' aria-current="page"' if u==file else '')+f'>{t}</a>' for u,t in NAV)
 (ROOT/file).write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(desc)}"><title>{e(title)} | Pengcheng Xi</title><link rel="stylesheet" href="css/site.css"><link rel="icon" href="images/favicon/favicon.ico"><script defer src="js/filter.js"></script></head><body><a class="skip" href="#main">Skip to content</a><header class="top"><div class="wrap header"><a class="brand" href="index.html">Pengcheng Xi</a><nav aria-label="Main navigation">{nav}</nav></div></header><main class="wrap" id="main">{body}</main><footer class="wrap foot"><p>Pengcheng Xi · Personal academic website · Ottawa, Canada</p><p>{link('mailto:pengcheng.xi@nrc-cnrc.gc.ca','Email')} · {link(SCH,'Google Scholar')} · {link(OLD+'home','Legacy website')}</p><p>Personal research portfolio; not an official NRC website.</p></footer></body></html>''',encoding='utf-8')
def head(title,desc):return f'<header class="pagehead"><p class="eyebrow">Academic portfolio</p><h1>{e(title)}</h1><p class="lead">{e(desc)}</p></header>'
def authors(t):return re.sub(r'Pengcheng Xi|P\. Xi',lambda m:'<strong>'+m[0]+'</strong>',e(t))
def paper(r,featured=False):
 media='';
 if featured and r.get('video'):media=f'<div class="media"><video controls muted playsinline preload="none" poster="{e(r.get("image",""))}"><source src="{e(r["video"])}" type="video/mp4"></video></div>'
 elif featured and r.get('image'):media=f'<div class="media"><img src="{e(r["image"])}" alt="Research illustration for {e(r["title"])}" loading="lazy"></div>'
 links=''.join(link(l['url'],l['label']) for l in r['links']); links+=link('https://scholar.google.com/scholar?q='+urllib.parse.quote(r['title']),'Find on Scholar')
 summary=f'<p class="summary">{e(r["summary"])}</p>' if featured and r.get('summary') else ''
 bib=f'<details class="bib"><summary>BibTeX</summary><pre>{e(r["bibtex"])}</pre></details>' if not featured else ''
 return f'<article class="paper{" hasmedia" if media else ""}" id="{e(r["id"])}" data-item data-year="{r["year"]}" data-type="{e(r["type"])}" data-topic="{e(r["topic"])}">{media}<div><div class="tags"><span class="tag">{e(r["type"])}</span><span class="tag">{e(r["topic"])}</span></div><h3>{e(r["title"])}</h3><p class="authors">{authors(r["authors"])}</p><p class="venue">{e(r["venue"] or "Venue unconfirmed")} · {r["year"]}</p><div class="paperlinks">{links}</div>{summary}{bib}</div></article>'
def news(n):return f'<div class="newsitem"><span class="newsdate">{e((n["month"]+" "+str(n["year"])).strip())}</span><p>{link(n["url"],n["text"]) if n.get("url") else e(n["text"])}</p></div>'
def sect(t,content,more=''):return f'<section class="section"><div class="sectionhead"><h2>{e(t)}</h2>{more}</div>{content}</section>'
def opt(name,label,vals):return f'<div class="field"><label for="{name}">{label}</label><select id="{name}" name="{name}"><option value="">All</option>'+''.join(f'<option value="{e(v)}">{e(v)}</option>' for v in vals)+'</select></div>'
def filters(extra):return '<form class="filters" data-filter role="search"><div class="field search"><label for="q">Search</label><input id="q" name="q" type="search" placeholder="Title, author, topic…"></div>'+extra+'</form><p class="count" data-count aria-live="polite"></p><p data-empty hidden>No matching records. Try changing the filters.</p>'
hero=f'''<section class="hero"><div><p class="eyebrow">AI · Robotics · Human-centered systems</p><h1>Pengcheng Xi, PhD</h1><p class="affiliation">Senior Research Scientist, <a href="https://nrc.canada.ca/">National Research Council Canada</a><br>Adjunct Research Professor, <a href="https://www.carleton.ca/">Carleton University</a></p><p class="lead">I develop AI methods and systems that help people and intelligent machines understand, interact with, and assist one another.</p><p>My research spans robot learning, human–autonomy teaming, human motion and 3D vision, multimodal sensing for digital health, and AI for food and agriculture.</p><div class="links">{link('mailto:pengcheng.xi@nrc-cnrc.gc.ca','Email')}{link(SCH,'Google Scholar')}{link('https://github.com/pengchengxi','GitHub')}{link('https://www.linkedin.com/in/pengcheng-xi/','LinkedIn')}{link('activities.html','Academic profile')}</div></div><img src="images/PengchengXi.jpg" alt="Pengcheng Xi"></section>'''
rg='<div class="grid">'+''.join(f'<article class="direction"><h3>{link("research.html#"+r["slug"],r["title"])}</h3><p>{e(r["summary"])}</p></article>' for r in R)+'</div>'
featured=[r for r in P if r.get('featured')]
page('index.html','Home',hero+sect('Research directions',rg,link('research.html','Explore research'))+sect('Recent updates',''.join(news(n) for n in N[:5]),link('news.html','News archive'))+sect('Selected publications',''.join(paper(r,True) for r in featured),link('publications.html','All publications')),'Pengcheng Xi — academic research in AI, robotics and human-centered systems.')
body=head('Research','Research directions, scientific contributions and selected published work.')
for r in R:
 papers=[p for p in P if p['topic']==r['category'] and p.get('featured')][:5] or [p for p in P if p['topic']==r['category']][:3]
 img=f'<img src="{e(r["image"])}" alt="Illustration of {e(r["title"])}" loading="lazy">' if r.get('image') else ''
 body+=f'<section class="section" id="{r["slug"]}"><h2>{e(r["title"])}</h2><div class="project{"" if img else " noimg"}"><div><p class="lead">{e(r["summary"])}</p><p>{e(r["details"])}</p><h3>Related publications</h3>'+(('<ul>'+''.join(f'<li>{link("publications.html#"+p["id"],p["title"])} ({p["year"]})</li>' for p in papers)+'</ul>') if papers else '<p>See the publications page for related work.</p>')+f'<p class="note">{link("publications.html?topic="+urllib.parse.quote(r["category"]),"Browse this research area")}</p></div>{img}</div></section>'
page('research.html','Research',body,'Research directions and selected projects.')
body=head('Publications','Browse the publication archive by year, research area, or publication type.')+'<p class="note">'+link(SCH,'Google Scholar profile')+' · '+link('data/publications.bib','Download BibTeX')+' · '+link(OLD+'publications','Legacy publication list')+'<br>Includes preprints and workshop papers; types and topical groupings are based on available metadata.</p>'+filters(opt('year','Year',sorted({p['year'] for p in P},reverse=True))+opt('topic','Research area',sorted({p['topic'] for p in P}))+opt('type','Publication type',sorted({p['type'] for p in P})))
for y,rs in itertools.groupby(P,key=lambda p:p['year']):body+=f'<section data-group><h2 class="year">{y}</h2>'+''.join(paper(p) for p in rs)+'</section>'
page('publications.html','Publications',body,'Searchable publication archive of Pengcheng Xi.')
def student(s):return f'<article class="student" data-item data-year="{s["year"]}" data-institution="{e(s["institution"])}"><h3>{e(s["name"])}</h3><p>{e(s["institution"])}'+(f' · {e(s["level"])}' if s['level'] else '')+f'</p><p class="term">{e(s["term"])}</p><p>{e(s["topic"])}</p></article>'
body=head('Students','Research supervision and mentorship across academic institutions and research terms.')+'<p class="note">Appointments are listed by term, including returning students. Earlier names retain the initials used in the original supervision record.</p>'+filters(opt('year','Year',sorted({s['year'] for s in S},reverse=True))+opt('institution','University',sorted({s['institution'] for s in S})))
current=[s for s in S if s['current']]; body+='<section class="section" data-group><h2>Current appointments · Fall 2026</h2><div class="studentgrid">'+''.join(student(s) for s in current)+'</div></section>'
for y,ss in itertools.groupby([s for s in S if not s['current']],key=lambda s:s['year']):body+=f'<section class="section" data-group><h2>{y}</h2><div class="studentgrid">'+''.join(student(s) for s in ss)+'</div></section>'
body+='<p class="note">'+link(OLD+'curriculum-vitae','Original supervision record')+'</p>';page('students.html','Students',body,'Student supervision and research mentorship.')
body=head('Professional activities','Academic appointments, editorial service, teaching, recognition and research community contributions.')
for a in A:body+=sect(a['title'],'<div class="activity"><ul>'+''.join(f'<li>{e(i)}</li>' for i in a['items'])+'</ul></div>')
body+='<p class="note">'+link(OLD+'curriculum-vitae','Earlier detailed CV and service history')+'</p>';page('activities.html','Activities',body,'Academic appointments and professional activities.')
body=head('News archive','Research updates, publications, invited presentations and recognition.')
for y,ns in itertools.groupby(N,key=lambda n:n['year']):body+=sect(str(y),''.join(news(n) for n in ns))
body+='<p class="note">'+link(OLD+'home','Earlier news and links on the legacy website')+'</p>';page('news.html','News',body,'Selected research and academic news.')
(D/'publications.bib').write_text('\n'.join(p['bibtex'] for p in P),encoding='utf-8')
print(f'Generated {len(NAV)} pages with {len(P)} publication records and {len(S)} supervision records.')
