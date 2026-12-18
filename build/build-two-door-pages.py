#!/usr/bin/env python3
"""Two-door version of the site (Dec 2026): a home page split into two sides, each opening one main page.
  twg-site-v24.html                    home, written by hand
  two-food-and-beverage.html           the hospitality page under the Food and Beverage name
  two-health-and-communities.html      healthcare and community engagement on one page
  two-about.html                       about the firm: people-centered research for a people-centered world
Copy is read from build-practice-pages.py, so the three-practice version (twg-site-v22.html and its pages) is untouched.
Run:  python3 build-two-door-pages.py"""
import importlib.util, os, re
from html import escape as e

spec = importlib.util.spec_from_file_location('bpp', 'build-practice-pages.py')
bpp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bpp)
BY = {p['slug']: p for p in bpp.PAGES}
HOME, MAIL = 'twg-site-v24.html', bpp.MAIL

DOORS = [('two-food-and-beverage', 'Food and Beverage'), ('two-health-and-communities', 'Health and Environment')]

MENU = DOORS   # the sample report is linked from the home page, the Food and Beverage page and the footer, not this menu

def nav(current):
    cur = ' aria-current="page"'
    items = ''.join(f'          <li><a href="{s}.html"{cur if s == current else ""}>{t}</a></li>\n' for s, t in MENU)
    return f'''  <nav class="site" aria-label="Site">
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-menu"><span aria-hidden="true"></span>Menu</button>
    <ul class="menu" id="site-menu">
      <li class="has-sub">
        <button class="sub-btn" type="button" aria-expanded="false" aria-controls="sub-practices">What we do</button>
        <ul class="sub" id="sub-practices">
{items}        </ul>
      </li>
      <li><a href="two-about.html"{cur if current == 'two-about' else ''}>About</a></li>
      <li><a href="mailto:{MAIL}">Start a conversation</a></li>
    </ul>
  </nav>'''

def retarget(html, slug, other_slug, other_name):
    """Point an existing practice page at the two-door home, menu, and sibling page."""
    html = html.replace(f'href="{bpp.HOME}"', f'href="{HOME}"')
    html = re.sub(r'  <nav class="site".*?</nav>', lambda m: nav(slug), html, flags=re.S)
    html = re.sub(r'\s*<p class="others">.*?</p>', '', html)   # no link to the other door (Alex, Dec 16 2026)
    html = html.replace('Bring us a question.', 'How can we help?')
    return html

# 1. Food and Beverage: the current hospitality page, renamed.
# Copy redrafted under the draft skill (Dec 2026), people-centered; the three-practice pages keep their own copy.
# Cast. Leads: hotel restaurants; the people they depend on (guests, the local community, staff). Supporting: we, owners and operators,
# Chef Shon Foster. Tools: interviews, surveys, visits, the financial model, the report.
bpp.SCENES['table'] = '<div class="tbl-top"></div><div class="tbl-leg"></div><div class="ball b2"><div class="ball-i"></div></div>'
fnb = dict(BY['hospitality'], slug='two-food-and-beverage', tag='Food and Beverage', subject='Food and beverage', scene='table',
    desc='Underwriting, branding, and F&B asset management for hotel restaurants.',
    services_h='From Concept to F&B Asset Management',
    lede='Hotel restaurants serve two crowds, travelers and locals. We like setting the table for both. We take each outlet from concept and underwriting through opening and F&B asset management, designing it around the community it serves.',
    process=[
      ('Vision and Position', 'Who will eat here, what does the outlet do for the property, and what should it earn?'),
      ('Infrastructure and Space', 'How does the space support the concept and the revenue goals for the long term?'),
      ('Brand Identity', 'What look and personality will make locals feel at home as well as hotel guests?'),
      ('Menu and Service', 'Which recipes and service style give guests and locals a reason to come back?'),
      ('Long-Term Management', 'How does the outlet keep improving as the guests, the neighborhood, and the market change?'),
    ],
    how_h='Fieldwork first',
    how=[
      'We start by talking with the people a restaurant will serve and the staff who will run it, and by eating at the places they already go. We develop the concept and the pro forma together from that work, so owners can underwrite a plan that fits their neighborhood.',
    ],
    case='The owners of a full-service hotel in a new Mountain West community asked what its restaurants and bars should become. We interviewed guests and residents, visited the competing restaurants, and tested the concept against several operating scenarios. The ownership group came away with a strategy it could underwrite.',
)
html = retarget(bpp.page(fnb), 'two-food-and-beverage', 'two-health-and-communities', 'Health and Environment')
html = html.replace('Built by build-practice-pages.py', 'Built by build-two-door-pages.py')
# S4, Dec 17 2026: both awards confirmed by Alex (Chef of the Year from the Utah Restaurant Association, 2023; its Golden Spoon, 2026).
html = html.replace('Led by award-winning chef Shon Foster.', 'Chef <a href="https://www.chefshon.com/" target="_blank" rel="noopener">Shon Foster</a>, our creative director, was named Utah\'s 2023 Chef of the Year by the Utah Restaurant Association and received its Golden Spoon, the Restaurateur of the Year award, in 2026.')
assert 'chefshon.com' in html
html = html.replace('twg.css?v=9', 'twg.css?v=16')
# The five-step process becomes three plain cards (Dec 2026), the same layout as Health and Environment.
FNB_CARDS = [
    ('Concept and underwriting',
     'We work out who the outlet is for and what it should earn, then develop the concept and the pro forma together so owners can underwrite it.'),
    ('Design and opening',
     'We carry the concept into the space, the brand, the menu, and the service, so locals feel as welcome as hotel guests.'),
    ('F&B asset management',
     'After opening, we track performance and adjust as guests, the neighborhood, and the market change, so the outlet reaches or exceeds its targets.'),
]
cards_html = '<ul class="fields three">\n' + ''.join(
    f'      <li>\n        <h3>{e(h)}</h3>\n        <p class="what">{e(t)}</p>\n      </li>\n' for h, t in FNB_CARDS) + '    </ul>'
html, n = re.subn(r'<ol class="process">.*?</ol>', lambda m: cards_html, html, flags=re.S)
assert n == 1
# In market becomes a logo wall: one mist panel, logos together.
html = html.replace('<ul class="outlets">', '<ul class="outlets wall">')
# S5, Dec 17 2026: under each venue, its hotel, its year, an award line only where there is an award, and a link.
# Every cell confirmed by Alex. Anthera was rebuilt from the concept up in 2025 and kept only its name.
# OpenTable Diners' Choice is a diner rating, not an award, and is left off.
VENUES = {
    'Cielito': ('https://www.cielitoscottsdale.com/', 'AC Hotel Scottsdale Old Town', 'Opened 2026', []),
    'The Boise Post': ('https://www.marriott.com/en-us/hotels/boicd-ac-hotel-boise-downtown/dining/', 'AC Hotel and Element by Marriott Boise Downtown', 'Opened 2026', []),
    'Anthera': ('https://www.anthera.co/', 'Cliffrose Springdale, Curio Collection by Hilton', 'New concept, 2025', []),
    'Añu': ('https://www.exploretock.com/au-restaurant-springdale/', 'Hotel De Novo, Tapestry Collection by Hilton', 'Opened 2025', []),
    'Sego': ('https://www.segokanab.com/', 'Canyons Boutique Hotel', 'Opened 2015', []),
    'Wood.Ash.Rye': ('https://www.marriott.com/en-us/hotels/sguak-the-advenire-autograph-collection/dining/', 'The Advenire, Autograph Collection', 'Opened 2020',
                     ['Concept of the Year, Utah Restaurant Association, 2021', 'Best of State, American Artisan, 2023 and 2026']),
}
for name, (url, hotel, year, awards) in VENUES.items():
    pat = re.compile(r'(<h3 class="mark">)(<img [^>]*alt="' + re.escape(e(name)) + r'"[^>]*>)(</h3><p class="label">[^<]*</p>)')
    extra = f'<p class="venue">{e(hotel)}<br>{e(year)}</p>' + ''.join(f'<p class="venue award">{e(x)}</p>' for x in awards)
    html, n = pat.subn(lambda m: f'{m.group(1)}<a href="{url}" target="_blank" rel="noopener">{m.group(2)}</a>{m.group(3)}{extra}', html)
    assert n == 1, name
html = html.replace('<h2 id="market">In market</h2>', '<h2 id="market">Open and operating</h2>\n    <p class="sec-lede">We took each of these from concept and underwriting through opening.</p>')
# The Fieldwork first section was cut (Dec 2026): the steps, the lede and the case already say how we work.
html, n = re.subn(r'  <section class="p-sec split" aria-labelledby="how">.*?</section>\n', '', html, flags=re.S)
assert n == 1
open('two-food-and-beverage.html', 'w').write(html)

# 2. Health and Environment (was Health and Communities): one opening, then a section for each field, the shared method, and both cases.
# Cast. Leads: health programs and public projects; the people they serve (patients, families, residents).
# Supporting: we, staff, funders, boards, agencies, engineers. Tools: outcomes data, interviews, surveys, maps, sessions.
H = dict(BY['healthcare'],
    tag='Health',
    lede='Funders want proof their programs work, and staff want to know how to make them better. We combine outcomes data with what patients, families, and staff tell us, and help both groups decide what comes next.',
    how_h='Numbers and Perspectives, Together',
    services=[('Program evaluation', ''), ('Patient, staff, and partner interviews', ''), ('Health services research', ''), ('Implementation planning', '')],
    steps=[
      ('Frame', 'We identify the questions decisions depend on, with the people they affect.'),
      ('Collect', 'We measure what changed with outcomes data, and learn why from interviews and observation.'),
      ('Integrate', 'We analyze both together, so the numbers and the perspectives explain each other.'),
      ('Decide', 'We help clients weigh the options and choose next steps, in plain language.'),
    ],
    case='A community health program wanted to show funders its impact and learn where it could do better. We paired its outcomes data with observations and in-depth participant interviews, and staff and funders came away with findings they could act on.',
)
C = dict(BY['community-engagement'],
    tag='Environment', title='Bringing Communities into Environmental Projects',
    lede='Coastal infrastructure, reef restoration, and blue carbon projects last for decades and affect a lot of people, each with their own stake. We bring residents, agencies, engineers, and funders together early, while the design and the financing can still change.',
    services=[('Listening sessions and walking interviews', ''), ('Household and community surveys', ''), ('Participatory mapping', ''), ('Facilitated working sessions', ''), ('A public summary of what residents said and what changed', '')],
    case='Engineers on a coastal resilience project wanted community priorities in the design from the start. We ran participatory mapping and working sessions with residents, and translated the results into design criteria the engineers could use.',
)
HC = dict(
    slug='two-health-and-communities', tag='Health and Environment', subject='Health and environment', scene='steps',
    title='Helping Communities Thrive',
    desc='Program evaluation, health services research, and community engagement for health organizations, agencies, and engineering teams.',
    lede='Health programs and public projects involve a lot of people, often with different points of view. We like that part. We bring those perspectives together with data to help clients make critical decisions.',
    video='people-loop',
    video_label='A plan marked up, sticky notes sorted, hands across an outdoor table, interview notes, a hand on a pie chart, and notes placed on a board',
)
# N3 (Dec 17 2026): each practice page opens on a still at about half height, the title on a gold block at its
# bottom-left; the home page doors keep the video. One still shows on its own; two or more crossfade slowly (twg-nav.js).
# Health and Environment (Dec 18 2026): Alex's own aerial photograph of the Belize coast (IMG_7249, 6 Dec 2025, his phone).
# It replaces the frame from the stock loop. Photographs from the NSF project drive stay out until Alex settles who may use them.
# Only work and places, no patients and no identifiable person who has not agreed.
HC_HERO = [('photos/he-hero-belize-aerial.jpg', 'Coastal wetland and a town in Belize, seen from the air')]
FNB_HERO = [('video/fnb-hero.jpg', 'The Boise Post rooftop over downtown Boise')]

def still_hero(html, stills):
    """Swap the page's opening (title block, then video) for a still with the title on a gold block, then the lede."""
    pat = re.compile(r'  <section class="p-intro" aria-labelledby="title">\n    <div class="text">\n      <p class="label">(.*?)</p>\n'
                     r'      <h1 id="title">(.*?)</h1>\n      <p class="lede">(.*?)</p>\n    </div>\n  </section>\n'
                     r'(?:  <div class="p-photo.*?\n  </div>\n)?', re.S)
    def sub(m):
        imgs = ''.join(f'      <img src="{f}" alt="{e(a)}"{" class=\"on\"" if i == 0 else ""} width="1600" height="900"{"" if i == 0 else " loading=\"lazy\""}>\n'
                       for i, (f, a) in enumerate(stills))
        many = len(stills) > 1
        toggle = '    <button class="loop-toggle" type="button" aria-pressed="false" aria-label="Pause slideshow"></button>\n' if many else ''
        return (f'  <section class="p-hero{" stills" if many else ""}" aria-labelledby="title">\n    <div class="p-hero-img">\n{imgs}    </div>\n'
                f'    <div class="p-hero-block">\n      <p class="label">{m.group(1)}</p>\n      <h1 id="title">{m.group(2)}</h1>\n    </div>\n{toggle}  </section>\n'
                f'  <section class="p-intro" aria-label="Introduction">\n    <div class="text">\n      <p class="lede">{m.group(3)}</p>\n    </div>\n  </section>\n')
    html, n = pat.subn(sub, html, count=1)
    assert n == 1, 'still_hero'
    return html

CARDS = [
    ('Program evaluation',
     'Evaluation asks two questions: is a program doing what it set out to do, and why? The first takes outcomes data. The second takes people. We pair the numbers with what patients, families, and staff tell us. Funders see the results, and we sit down with staff to see what makes sense to try next.'),
    ('Community engagement',
     "Many projects need models that are both feasible and desirable to the communities they serve. That's often the hardest part, and the most interesting. We help clients and communities find them together."),
    ('Implementation planning',
     'Choosing a direction is half the job. We help clients plan the other half with the staff and partners who will carry it out.'),
]

def cards():
    """Three services, each a name and a short plain paragraph (replaces the two field columns and the four-step method)."""
    items = ''.join(f'''      <li>
        <h3>{e(h)}</h3>
        <p class="what">{e(t)}</p>
      </li>
''' for h, t in CARDS)
    return f'''  <section class="p-sec" aria-labelledby="fields">
    <h2 id="fields">What we do</h2>
    <ul class="fields three">
{items}    </ul>
  </section>
'''

def fields():
    """Healthcare and community engagement side by side: what each is for, then its services by name."""
    def col(p):
        names = ''.join(f'          <li>{e(h)}</li>\n' for h, _ in p['services'])
        return f'''      <li>
        <p class="label">{e(p["tag"])}</p>
        <h3>{e(p["title"])}</h3>
        <p class="what">{e(p["lede"])}</p>
        <ul>
{names}        </ul>
      </li>
'''
    return f'''  <section class="p-sec" aria-labelledby="fields">
    <h2 id="fields">What we do</h2>
    <ul class="fields">
{col(H)}{col(C)}    </ul>
  </section>
'''

def cases():
    """Both recent projects in one panel."""
    def one(p):
        return f'''      <div>
        <p class="label">{e(p["tag"])}</p>
        <p class="body">{e(p["case"])}</p>
        <p class="note">{e(p["case_note"])}</p>
      </div>
'''
    return f'''  <section class="case" aria-labelledby="case">
    <p class="label" id="case">Recent work</p>
    <div class="pair">
{one(H)}{one(C)}    </div>
  </section>
'''

# N4 (Dec 17 2026): the report shelf, publications, and places and funders replace the Recent work panel.
# Reference: Alex's Design mockup of 17 Dec 2026 (its bracketed text is placeholder and never goes live).
# All of it goes live once SHELF_MIN reports are filled in; until then the page keeps the Recent work panel.
# One dict per finished report, every field from Alex:
#   slug (short, lower case), place, year, title, number, counts (what the number counts), question, changed,
#   pages (folder under reports/ holding p-01.jpg, p-02.jpg ... for the flip-through), pdf (path under reports/),
#   art (optional: Alex's own cover image, used in place of the drawn cover)
#   source (optional: one line under the cover saying who issued the report), url (optional: where the report is published)
#
# Dec 18 2026, at Alex's request: real covers now, links off. The three reports below are ones Alex wrote or co-wrote;
# title, place, year and report number are copied from each report's own title and citation page. Nothing else is
# filled in, so no figure, question or outcome shows under a cover until Alex writes it.
# While LINKS_LIVE is False a cover is a plain block: no link, no "Open the report", no report page. The Recent work
# panel stays underneath until the covers carry their own question and outcome lines.
# To turn the links on: add pages or pdf (or keep url) for each report, then set LINKS_LIVE = True.
LINKS_LIVE = False
REPORTS = [
    dict(slug='placencia-2023', place='Placencia, Belize', year='2023', title='Nature-Based Solutions Workshop Report',
         source='Strong Coasts report no. 3', url='https://doi.org/10.5038/LEEY7236'),
    dict(slug='belize-city-2024', place='Belize City, Belize', year='2024', title='Exploring Sites and Scenarios for NbS in Belize',
         source='Strong Coasts report no. 4', url='https://doi.org/10.5038/KDCR4393'),
    dict(slug='kane-county-2017', place='Kane County, Utah', year='2017', title='Kane County Tourism Development Survey',
         source='Community perspectives technical report'),
]
PUBS = []       # dicts: authors, year, title, journal, url
PLACES = ['Kanab, Utah', 'Belize', 'Miami', 'U.S. Virgin Islands']
# Held Dec 18 2026: the National Science Foundation funds Strong Coasts through the partner universities, so a
# "Funded by" line on the firm's page needs Alex's wording first. Put names back here only once he and they agree.
FUNDERS = []
SHELF_MIN = 3
if os.environ.get('TWG_SHELF_PREVIEW'):     # local layout check only: bracketed stand-ins, never packaged
    REPORTS = [dict(slug=f'demo{i}', place='[Place]', year='[Year]', title=f'[Report title {i}]', number='[00]', counts='[what the number counts]',
                    question='[What the client asked, in one sentence.]', changed='[What the client did differently because of the work.]') for i in range(1, 5)]
    PUBS = [dict(authors='[Authors]', year='[Year]', title='[Paper title]', journal='[Journal]', url='#') for _ in range(3)]

# Drawn covers: flat shapes from the brand kit (mockup geometry). Coral is in the first motif only, so it shows once.
MOTIFS = [
    '<svg viewBox="0 0 300 160" aria-hidden="true"><circle cx="50" cy="118" r="34" fill="#77aeae"/><circle cx="150" cy="80" r="34" fill="#ffffff"/><circle cx="250" cy="42" r="34" fill="#ff6f61"/></svg>',
    '<svg viewBox="0 0 300 130" aria-hidden="true"><path d="M122 65 A61 61 0 0 0 0 65 L33 65 A28 28 0 0 1 89 65 Z" fill="#e6b400"/><path d="M89 65 A61 61 0 0 0 211 65 L178 65 A28 28 0 0 1 122 65 Z" fill="#77aeae"/><path d="M300 65 A61 61 0 0 0 178 65 L211 65 A28 28 0 0 1 267 65 Z" fill="#e3dcd9"/></svg>',
    '<svg viewBox="0 0 300 130" aria-hidden="true"><circle cx="150" cy="26" r="18" fill="#000000"/><path d="M0 125 L79 125 A79 79 0 0 0 0 46 Z" fill="#ffffff"/><path d="M150 125 L221 125 A71 71 0 0 0 79 125 Z" fill="#e6b400"/><path d="M300 125 L300 46 A79 79 0 0 0 221 125 Z" fill="#ffffff"/></svg>',
    '<svg viewBox="0 0 300 130" aria-hidden="true"><path d="M104 125 A104 104 0 0 0 0 21 L0 73 A52 52 0 0 1 52 125 Z" fill="#000000"/><circle cx="160" cy="58" r="26" fill="#77aeae"/><path d="M300 125 L206 125 A94 94 0 0 1 300 31 Z" fill="#e3dcd9"/></svg>',
]
GROUNDS = ['gold', 'black', 'teal', 'gold', 'black']

def report_href(r):
    return f'two-report-{r["slug"]}.html' if r.get('pages') else (r.get('pdf') or r.get('url') or '#')

def shelf():
    def one(i, r):
        g = GROUNDS[i % len(GROUNDS)]
        motif = MOTIFS[i] if i < len(MOTIFS) else MOTIFS[1 + (i - 1) % (len(MOTIFS) - 1)]
        face = (f'<img src="{r["art"]}" alt="{"" if LINKS_LIVE else e(r["title"])}" loading="lazy">' if r.get('art') else
                f'<span class="label">{e(r["place"])} &middot; {e(r["year"])}</span><span class="report-cover-title">{e(r["title"])}</span>{motif}')
        cls = f'report-cover report-cover-{g}{" has-art" if r.get("art") else ""}'
        cover = (f'<a class="{cls}" href="{report_href(r)}" aria-label="Open the report: {e(r["title"])}">{face}</a>' if LINKS_LIVE else
                 f'<div class="{cls}">{face}</div>')
        rows = [cover]
        if r.get('source'):
            rows.append(f'<p class="src">{e(r["source"])}</p>')
        if r.get('number'):
            rows.append(f'<p class="fig"><span class="n">{e(r["number"])}</span><span class="what">{e(r["counts"])}</span></p>')
        if r.get('question'):
            rows.append(f'<div><p class="label">The question</p><p>{e(r["question"])}</p></div>')
        if r.get('changed'):
            rows.append(f'<div><p class="label">What changed</p><p>{e(r["changed"])}</p></div>')
        if LINKS_LIVE:
            rows.append(f'<a class="more" href="{report_href(r)}">Open the report</a>')
        return '      <li>\n' + ''.join(f'        {x}\n' for x in rows) + '      </li>\n'
    items = ''.join(one(i, r) for i, r in enumerate(REPORTS))
    pubs = ''
    if PUBS:
        rows = ''.join(f'      <li><span>{e(p["authors"])}. {e(p["year"])}. {e(p["title"])}. <em>{e(p["journal"])}</em>.</span> <a href="{p["url"]}" target="_blank" rel="noopener">Read the paper</a></li>\n' for p in PUBS)
        pubs = f'''  <section class="p-sec pubs" aria-labelledby="pubs">
    <div><p class="label">Peer-reviewed</p><h2 id="pubs">Publications</h2></div>
    <ul>
{rows}    </ul>
  </section>
'''
    funded = f'    <div><p class="label">Funded by</p><p>{" &middot; ".join(e(x) for x in FUNDERS)}</p></div>\n' if FUNDERS else ''
    return f'''  <section class="p-sec shelf-sec" aria-labelledby="shelf">
    <div class="shelf-head">
      <div><p class="label">{"Recent work" if LINKS_LIVE else "Selected work"}</p><h2 id="shelf">{"Reports you can open" if LINKS_LIVE else "Reports"}</h2></div>
      <p>{"We publish what clients and funders allow. Each cover opens the full report, page by page." if LINKS_LIVE else "Reports we wrote or co-wrote with research teams and community partners. We publish what clients and funders allow."}</p>
    </div>
    <ul class="reports">
{items}    </ul>
  </section>
{pubs}  <section class="reach" aria-label="{"Places and funders" if FUNDERS else "Places"}">
    <div><p class="label">Where we have worked</p><p>{" &middot; ".join(e(x) for x in PLACES)}</p></div>
{funded}  </section>
'''

def recent():
    if len(REPORTS) < SHELF_MIN:
        return cases()
    if LINKS_LIVE:
        return shelf()
    top, band = shelf().split('  <section class="reach"', 1)     # covers, then Recent work, then the places band
    return top + cases() + '  <section class="reach"' + band

steps = ''.join(f'      <li><h3>{e(h)}</h3><p>{e(t)}</p></li>\n' for h, t in H['steps'])

v = HC['video']
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{HC["tag"]} | The Wayfaring Group</title>
<meta name="description" content="{e(HC["desc"])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Jost:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="twg.css?v=16">
<style>
  .fields{{list-style:none;margin:clamp(1.75rem,3vw,2.5rem) 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2.5rem clamp(2rem,5vw,4.5rem);}}
  .fields > li{{border-top:1.5px solid var(--ink);padding-top:1rem;}}
  .fields.three{{grid-template-columns:repeat(3,minmax(0,1fr));}}
  @media (max-width:900px){{ .fields.three{{grid-template-columns:1fr;}} }}
  .fields h3{{margin-top:.6rem;font-size:clamp(1.3rem,1.7vw,1.55rem);line-height:1.15;}}
  .fields .what{{margin-top:.6rem;font-size:1rem;line-height:1.55;max-width:46ch;}}
  .fields ul{{list-style:none;margin:1.1rem 0 0;padding:0;}}
  .fields ul li{{padding:.5rem 0;border-top:1px solid rgba(0,0,0,.14);font-size:.98rem;}}
  .case .pair{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.5rem clamp(1.5rem,4vw,3rem);}}
  .case .pair .label{{margin-bottom:.5rem;}}
  .case .pair p.body{{font-size:1.05rem;}}
  @media (max-width:640px){{ .fields,.case .pair{{grid-template-columns:1fr;}} }}
</style>
</head>
<body>
<!-- Built by build-two-door-pages.py: edit the copy there, not here. -->

<header class="head">
  <a href="{HOME}" aria-label="The Wayfaring Group, home"><img class="logo" src="logo/TWG_Logo_B.svg" alt="The Wayfaring Group" width="288" height="120"></a>
{nav(HC["slug"])}
</header>

<main>
  <section class="p-intro" aria-labelledby="title">
    <div class="text">
      <p class="label">{HC["tag"]}</p>
      <h1 id="title">{e(HC["title"])}</h1>
      <p class="lede">{e(HC["lede"])}</p>
    </div>
  </section>
{cards()}
{recent()}
  <section class="p-close" aria-labelledby="close">
    <div class="close-text">
      <h2 id="close">How can we help?</h2>
      <a class="btn" href="mailto:{MAIL}?subject=Health%20and%20environment">Ask about health and environment</a>
    </div>
{bpp.panel(HC["scene"])}
  </section>
</main>

<footer class="foot">
  <div>
    <a href="{HOME}" aria-label="The Wayfaring Group, home"><img class="name" src="logo/TWG_Logo_B_Compact.svg" alt="The Wayfaring Group" width="218" height="120"></a>
  </div>
  <p class="contact"><a href="mailto:{MAIL}">contact@TheWayfaringGroup.com</a><br>Salt Lake City, Utah</p>
</footer>

<script src="twg-nav.js?v=6"></script>
</body>
</html>
'''
page = still_hero(page, HC_HERO)
open('two-health-and-communities.html', 'w').write(page)
fb = still_hero(open('two-food-and-beverage.html').read(), FNB_HERO)
open('two-food-and-beverage.html', 'w').write(fb)
# 3. About: why the firm starts with people, then the two doors.
ABOUT = dict(
    title='People-centered research for a people-centered world',
    lede='Decisions now get made at scale. A health system serves millions of patients, an incentive program reaches a whole region, and a hotel brand can open the same restaurant in a dozen cities.',
    turn_h='At the end of the day, a person',
    turn=[
        'Data and technology make that scale possible, and we use both. They can show what happened across a system, often in a great deal of detail.',
        'What they rarely show is how it felt to the one person on the other end: the patient working out a health system, the business owner weighing an economic incentive, the guest deciding whether a dinner was worth coming back for. That experience decides whether the system, the incentive, or the restaurant works.',
        'So we start there. Interviews, fieldwork, and working sessions sit beside the numbers in every project.',
    ],
)
paras = ''.join(f'        <p>{e(t)}</p>\n' for t in ABOUT['turn'])
doors = ''.join(f'      <li><a href="{s}.html"><h3>{t}</h3><p>{d}</p></a></li>\n' for (s, t), d in zip(DOORS, [
    e(fnb['desc']), e(HC['desc'])]))
about_page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>About | The Wayfaring Group</title>
<meta name="description" content="{e(ABOUT['title'])}.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Jost:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="twg.css?v=16">
<style>
  .p-intro h1{{max-width:20ch;}}
  .doors{{list-style:none;margin:clamp(1.75rem,3vw,2.5rem) 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2rem clamp(2rem,5vw,4.5rem);}}
  .doors a{{display:block;border-top:1.5px solid var(--ink);padding-top:1rem;text-decoration:none;color:inherit;}}
  .doors h3{{display:inline;font-size:clamp(1.3rem,1.7vw,1.55rem);line-height:1.15;background:linear-gradient(var(--ochre),var(--ochre)) 0 100%/0 2px no-repeat;transition:background-size .25s ease;}}
  .doors a:hover h3,.doors a:focus-visible h3{{background-size:100% 2px;}}
  .doors p{{margin-top:.5rem;font-size:1rem;line-height:1.55;max-width:44ch;}}
  @media (max-width:640px){{ .doors{{grid-template-columns:1fr;}} }}
</style>
</head>
<body>
<!-- Built by build-two-door-pages.py: edit the copy there, not here. -->

<header class="head">
  <a href="{HOME}" aria-label="The Wayfaring Group, home"><img class="logo" src="logo/TWG_Logo_B.svg" alt="The Wayfaring Group" width="288" height="120"></a>
{nav('two-about')}
</header>

<main>
  <section class="p-intro" aria-labelledby="title">
    <div class="text">
      <p class="label">About</p>
      <h1 id="title">{e(ABOUT['title'])}</h1>
      <p class="lede">{e(ABOUT['lede'])}</p>
    </div>
  </section>

  <section class="p-sec split" aria-labelledby="turn">
    <h2 id="turn">{e(ABOUT['turn_h'])}</h2>
    <div class="prose">
{paras}    </div>
  </section>

  <section class="p-sec" aria-labelledby="where">
    <h2 id="where">Where we work</h2>
    <ul class="doors">
{doors}    </ul>
  </section>

  <section class="p-close" aria-labelledby="close">
    <div class="close-text">
      <h2 id="close">How can we help?</h2>
      <a class="btn" href="mailto:{MAIL}?subject=How%20can%20we%20help%3F">Start a conversation</a>
    </div>
{bpp.panel('steps')}
  </section>
</main>

<footer class="foot">
  <div>
    <a href="{HOME}" aria-label="The Wayfaring Group, home"><img class="name" src="logo/TWG_Logo_B_Compact.svg" alt="The Wayfaring Group" width="218" height="120"></a>
  </div>
  <p class="contact"><a href="mailto:{MAIL}">contact@TheWayfaringGroup.com</a><br>Salt Lake City, Utah</p>
</footer>

<script src="twg-nav.js?v=6"></script>
</body>
</html>
"""
open('two-about.html', 'w').write(about_page)
print('wrote two-food-and-beverage.html, two-health-and-communities.html, two-about.html')

# 4. Food and Beverage: the Recent work panel is dropped (the open outlets stand in for case studies).
fb = open('two-food-and-beverage.html').read()
fb, n = re.subn(r'  <section class="case".*?</section>\n', lambda m: '', fb, flags=re.S)
assert n == 1
open('two-food-and-beverage.html', 'w').write(fb)

# Shell for pages that reuse the Health and Environment head, header and footer.
shell = open('two-health-and-communities.html').read()
shell = re.sub(r'  <nav class="site".*?</nav>', lambda m: nav('two-sample-report'), shell, flags=re.S)

# 5. Sample report (Dec 2026): the whole de-identified Three-Outlet Hotel Operating Review as a flip-through book.
# Pages are rendered from ../TWG_Sample_Three-Outlet Hotel Operating Review (De-identified).pdf into sample-report/
# (pdftoppm -scale-to 1400 -jpeg). The flip uses StPageFlip (page-flip 2.0.7) from jsDelivr; without it the pages
# simply stack and scroll.
import glob
pages = sorted(glob.glob('sample-report/p-*.jpg'))
imgs = ''.join(f'      <div class="pg"><img src="{p}" alt="Sample report, page {i}" width="1400" height="788"{' loading="lazy" decoding="async"' if i > 2 else ''}></div>\n'
               for i, p in enumerate(pages, 1))
sample_main = f'''<main>
  <section class="p-intro" aria-labelledby="title">
    <div class="text">
      <p class="label"><a href="two-food-and-beverage.html">Food and Beverage</a> &middot; Sample report</p>
      <h1 id="title">A Sample Strategy Report</h1>
      <p class="lede">This is a full operating review we prepared for a downtown hotel with three outlets. Names, places, and figures have been changed. Flip through to see how we move from research to recommendations.</p>
    </div>
  </section>
  <section class="p-sec book-sec" aria-label="Sample report, {len(pages)} pages">
    <div class="book-wrap">
      <div class="book" id="book">
{imgs}      </div>
    </div>
    <div class="book-nav" hidden>
      <button type="button" class="btn book-prev" aria-label="Previous page">&larr; Back</button>
      <span class="book-count" aria-live="polite"></span>
      <button type="button" class="btn book-next" aria-label="Next page">Next &rarr;</button>
    </div>
  </section>
  <section class="p-close" aria-labelledby="close">
    <div class="close-text">
      <h2 id="close">Want one for your property?</h2>
      <a class="btn" href="mailto:{MAIL}?subject=Food%20and%20beverage">Ask about food and beverage</a>
    </div>
  </section>
</main>'''
book_js = '''<script src="https://cdn.jsdelivr.net/npm/page-flip@2.0.7/dist/js/page-flip.browser.js"></script>
<script>
(function () {
  var el = document.getElementById('book');
  if (!el || !window.St || !St.PageFlip) return;          // no library: pages stay stacked
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Slides are landscape, so show one page at a time: minWidth over half the column keeps the book in portrait mode.
  var cw = el.parentNode.clientWidth;
  var pf = new St.PageFlip(el, {width: cw, height: Math.round(cw * 0.5625), size: 'stretch',
    minWidth: Math.round(cw * 0.55), maxWidth: cw, minHeight: Math.round(cw * 0.3), maxHeight: Math.round(cw * 0.5625),
    showCover: false, usePortrait: true, maxShadowOpacity: 0.35, mobileScrollSupport: true, flippingTime: still ? 1 : 800});
  pf.loadFromHTML(el.querySelectorAll('.pg'));
  document.querySelector('.book-sec').classList.add('is-book');
  var nav = document.querySelector('.book-nav'), count = nav.querySelector('.book-count');
  nav.hidden = false;
  function show() { count.textContent = 'Page ' + (pf.getCurrentPageIndex() + 1) + ' of ' + pf.getPageCount(); }
  nav.querySelector('.book-prev').onclick = function () { pf.flipPrev(); };
  nav.querySelector('.book-next').onclick = function () { pf.flipNext(); };
  pf.on('flip', show); show();
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'ArrowRight') pf.flipNext(); else if (ev.key === 'ArrowLeft') pf.flipPrev();
  });
})();
</script>
'''
out = re.sub(r'<main>.*</main>', lambda m: sample_main, shell, flags=re.S)
out = re.sub(r'<title>.*?</title>', '<title>Sample Report | The Wayfaring Group</title>', out)
out = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="A de-identified hotel food and beverage operating review by The Wayfaring Group.">', out)
out = re.sub(r'<style>.*?</style>\n', '', out, flags=re.S)
out = out.replace('</body>', book_js + '</body>')
open('two-sample-report.html', 'w').write(out)

# N4: each finished report gets its own flip-through page, built like the sample report, with a PDF download beside it.
for r in REPORTS:
    if not r.get('pages'):
        continue
    rp = sorted(glob.glob(f'reports/{r["pages"]}/p-*.jpg'))
    assert rp, r['slug']
    rimgs = ''.join(f'      <div class="pg"><img src="{q}" alt="{e(r["title"])}, page {i}" width="1400" height="788"{' loading="lazy" decoding="async"' if i > 2 else ''}></div>\n'
                    for i, q in enumerate(rp, 1))
    pdf = f'\n      <a class="btn" href="{r["pdf"]}" download>Download the PDF</a>' if r.get('pdf') else ''
    rmain = sample_main.replace('<p class="label"><a href="two-food-and-beverage.html">Food and Beverage</a> &middot; Sample report</p>',
                                f'<p class="label"><a href="two-health-and-communities.html">Health and Environment</a> &middot; {e(r["place"])}, {e(r["year"])}</p>')
    rmain = re.sub(r'<h1 id="title">.*?</h1>', f'<h1 id="title">{e(r["title"])}</h1>', rmain)
    rmain = re.sub(r'<p class="lede">.*?</p>', f'<p class="lede">{e(r["question"])}</p>', rmain)
    rmain = re.sub(r'(<div class="book" id="book">\n).*?(      </div>\n    </div>)', lambda m: m.group(1) + rimgs + m.group(2), rmain, flags=re.S)
    rmain = rmain.replace(f'aria-label="Sample report, {len(pages)} pages"', f'aria-label="{e(r["title"])}, {len(rp)} pages"')
    rmain = rmain.replace('<span class="book-count" aria-live="polite"></span>', '<span class="book-count" aria-live="polite"></span>' + pdf)
    rmain = rmain.replace('<h2 id="close">Want one for your property?</h2>', '<h2 id="close">How can we help?</h2>')
    rmain = rmain.replace('?subject=Food%20and%20beverage">Ask about food and beverage', '?subject=Health%20and%20environment">Ask about health and environment')
    rout = re.sub(r'<main>.*</main>', lambda m: rmain, shell, flags=re.S)
    rout = re.sub(r'  <nav class="site".*?</nav>', lambda m: nav('two-health-and-communities'), rout, flags=re.S)
    rout = re.sub(r'<title>.*?</title>', f'<title>{e(r["title"])} | The Wayfaring Group</title>', rout)
    rout = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(r["title"])}: a report by The Wayfaring Group.">', rout)
    rout = re.sub(r'<style>.*?</style>\n', '', rout, flags=re.S)
    rout = rout.replace('</body>', book_js + '</body>')
    open(f'two-report-{r["slug"]}.html', 'w').write(rout)

# Food and Beverage: the sample band invites owners in and links to the book.
fb = open('two-food-and-beverage.html').read()
fb, n = re.subn(r'  <section class="sample".*?</section>\n', '''  <section class="sample" aria-labelledby="sample">
    <div>
      <h2 id="sample">Not sure where to start?</h2>
      <p>See how our research and strategy reports help owners make decisions.</p>
    </div>
    <a class="btn" href="two-sample-report.html">See a sample report</a>
  </section>
''', fb, flags=re.S)
assert n == 1
open('two-food-and-beverage.html', 'w').write(fb)
print('wrote two-sample-report.html with', len(pages), 'pages')
