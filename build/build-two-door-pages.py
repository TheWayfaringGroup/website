#!/usr/bin/env python3
"""Two-door version of the site (Dec 2026): a home page split into two sides, each opening one main page.
  twg-site-v24.html                    home, written by hand
  two-food-and-beverage.html           the hospitality page under the Food and Beverage name
  two-health-and-communities.html      healthcare and community engagement on one page
  two-about.html                       about the firm: people-centered research for a people-centered world
Copy is read from build-practice-pages.py, so the three-practice version (twg-site-v22.html and its pages) is untouched.
Run:  python3 build-two-door-pages.py"""
import importlib.util, re
from html import escape as e

spec = importlib.util.spec_from_file_location('bpp', 'build-practice-pages.py')
bpp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bpp)
BY = {p['slug']: p for p in bpp.PAGES}
HOME, MAIL = 'twg-site-v24.html', bpp.MAIL

DOORS = [('two-food-and-beverage', 'Food and Beverage'), ('two-health-and-communities', 'Health and Environment')]

def nav(current):
    cur = ' aria-current="page"'
    items = ''.join(f'          <li><a href="{s}.html"{cur if s == current else ""}>{t}</a></li>\n' for s, t in DOORS)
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
    desc='Underwriting, branding, operations, and F&B asset management for hotel restaurants.',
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
html = html.replace('Led by award-winning chef Shon Foster.', 'Chef <a href="https://www.chefshon.com/" target="_blank" rel="noopener">Shon Foster</a> is our creative director.')
assert 'chefshon.com' in html
html = html.replace('twg.css?v=9', 'twg.css?v=15')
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
    video_label='A hospital waiting room, a hand on a pie chart, interview notes, fingers meeting on a map, hands across an outdoor table, a plan marked up, sticky notes sorted, and notes placed on a board',
)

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
<link rel="stylesheet" href="twg.css?v=15">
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
  <div class="p-photo has-video">
    <video class="loop" autoplay muted loop playsinline preload="metadata" poster="video/{v}-still.jpg" width="1600" height="900" aria-label="{e(HC["video_label"])}">
      <source src="video/{v}-960.mp4" type="video/mp4" media="(max-width: 900px)">
      <source src="video/{v}.mp4" type="video/mp4">
    </video>
    <button class="loop-toggle" type="button" aria-pressed="false" aria-label="Pause video"></button>
  </div>

{cards()}
{cases()}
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

<script src="twg-nav.js?v=5"></script>
</body>
</html>
'''
open('two-health-and-communities.html', 'w').write(page)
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
<link rel="stylesheet" href="twg.css?v=15">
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

<script src="twg-nav.js?v=5"></script>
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
shell = re.sub(r'  <nav class="site".*?</nav>', lambda m: nav('two-food-and-beverage'), shell, flags=re.S)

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
