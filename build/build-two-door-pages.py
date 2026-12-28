#!/usr/bin/env python3
"""Two-door version of the site (Dec 2026): a home page split into two sides, each opening one main page.
  twg-site-v24.html                    home, written by hand
  two-food-and-beverage.html           the hospitality page under the Food and Beverage name
  two-healthcare.html                  Healthcare (three fields, Dec 18 2026)
  two-environment.html                 Environment (three fields, Dec 18 2026)
  two-publications.html                every publication, grouped by field
  two-about.html                       about the firm: people-centered research for a people-centered world
Copy is read from build-practice-pages.py, so the three-practice version (twg-site-v22.html and its pages) is untouched.
Run:  python3 build-two-door-pages.py"""
import importlib.util, os, re
from html import escape as e

spec = importlib.util.spec_from_file_location('bpp', 'build-practice-pages.py')
bpp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bpp)
BY = {p['slug']: p for p in bpp.PAGES}
HOME, MAIL = 'twg-site-v24.html', bpp.MAIL

# Three fields (Alex, Dec 18 2026): Healthcare and Environment get their own pages, each with its reports and publications.
DOORS = [('two-food-and-beverage', 'Food and Beverage'), ('two-healthcare', 'Healthcare'), ('two-environment', 'Environment')]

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
    desc='Hotel restaurants serve two crowds, guests and locals. We set the table for both, from market strategy and underwriting through opening and F&B asset management.',
    services_h='From Concept to F&B Asset Management',
    lede='Hotel restaurants serve two crowds, guests and locals. We design each outlet for both, from underwriting and concept through opening and asset management.',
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
html = html.replace('twg.css?v=9', 'twg.css?v=17')
# The five-step process becomes three plain cards (Dec 2026), the same layout as Health and Environment.
FNB_CARDS = [
    ('Underwriting and concept',
     'We build the pro forma for owners to underwrite, then design the concept to fit it.'),
    ('Design and opening',
     'We carry the concept into the space, the brand, the menu, and the service, so locals feel as welcome as hotel guests.'),
    ('F&B asset management',
     'After opening, we review the numbers with the owner each month and adjust as guests, the neighborhood, and the market change.'),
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
    'Cielito': ('https://www.cielitoscottsdale.com/', 'AC Hotel by Marriott', 'Opened 2026', []),
    'The Boise Post': ('https://www.marriott.com/en-us/hotels/boicd-ac-hotel-boise-downtown/dining/', 'AC Hotel and Element by Marriott', 'Opened 2026', []),
    'Anthera': ('https://www.anthera.co/', 'Cliffrose Springdale', 'New concept, 2025', []),
    'Añu': ('https://www.exploretock.com/au-restaurant-springdale/', 'Hotel De Novo', 'Opened 2025', []),
    'Sego': ('https://www.segokanab.com/', 'Canyons Boutique Hotel', 'Opened 2015',
             ['Best New Concept, Utah Restaurant Association, 2018']),
    'Wood.Ash.Rye': ('https://www.marriott.com/en-us/hotels/sguak-the-advenire-autograph-collection/dining/', 'The Advenire', 'Opened 2020',
                     ['Concept of the Year, Utah Restaurant Association, 2021', 'Best of State, American Artisan, 2023 and 2026']),
}
for name, (url, hotel, year, awards) in VENUES.items():
    pat = re.compile(r'(<h3 class="mark">)(<img [^>]*alt="' + re.escape(e(name)) + r'"[^>]*>)(</h3><p class="label">[^<]*</p>)')
    hparts = hotel.split(', ')
    hotel_html = e(hparts[0]) + ''.join(f'<br><span style="white-space:nowrap">{e(x)}</span>' for x in hparts[1:])
    extra = f'<p class="venue">{hotel_html}<br>{e(year)}</p>' + ''.join(f'<p class="venue award">{e(x)}</p>' for x in awards)
    html, n = pat.subn(lambda m: f'{m.group(1)}<a href="{url}" target="_blank" rel="noopener">{m.group(2)}</a>{m.group(3)}{extra}', html)
    assert n == 1, name
html = html.replace('<h2 id="market">In market</h2>', '<h2 id="market">Open and operating</h2>\n    <p class="sec-lede">Concepts we have opened with Chef Shon Foster.</p>')
# The Fieldwork first section was cut (Dec 2026): the steps, the lede and the case already say how we work.
html, n = re.subn(r'  <section class="p-sec split" aria-labelledby="how">.*?</section>\n', '', html, flags=re.S)
assert n == 1
open('two-food-and-beverage.html', 'w').write(html)

# 2. Health and Environment (was Health and Communities): one opening, then a section for each field, the shared method, and both cases.
# Cast. Leads: health programs and public projects; the people they serve (patients, families, residents).
# Supporting: we, staff, funders, boards, agencies, engineers. Tools: outcomes data, interviews, surveys, maps, sessions.
H = dict(BY['healthcare'],
    tag='Health',
    # Dec 24 2026, Alex: drop What we do on Healthcare and write a fuller statement at the top.
    # Alex: no example here, the reports below give them; a statement piece.
    # Alex: lead with improvement and evaluating new ideas, not a negative.
    # Alex: more confident while warm, his house style.
    # Alex: offense, not defense; say what clients already want.
    # Alex: imagine the client and the problems they want solved, broad enough for any healthcare problem.
    # Dec 28 2026, Alex: start from the client. The Dec 24 line now lives on the home page in other words:
    # "Every new program is a chance to do more with what you have. Designing it around patients and staff helps good ideas become good care."
    lede="You started the program to help people. Patients and staff can tell you where it’s working and where it could do more.",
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
    # Dec 28 2026, Alex: less tell-y, from the client's side. His Dec 24 wording, kept here in case he wants it back:
    # 'Communities are naturally diverse, with different relationships to their environment and different ideas of well-being. Bring people together early, and those differences become creative friction that helps projects meet environmental, financial and social goals at once.'
    lede="People love the same place for different reasons. That’s where the good ideas are.",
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
# Health and Environment (Dec 18 2026): Alex's own aerial photograph of the Belize coast, in place of the stock frame.
# Only work and places, no patients and no identifiable person who has not agreed.
HC_HERO = [('photos/he-hero-belize-aerial.jpg', 'Coastal wetland and a town in Belize, seen from the air')]
# Dec 22 2026: Alex picked these two free Unsplash photos so the field pages no longer repeat home page photos.
# Healthcare: Joel Muniz, Los Angeles (unsplash.com/photos/3k3l2brxmwQ). F&B: Lens Fables (unsplash.com/photos/c2MwVAFeBcQ).
HC_PH_HERO = [('photos/hc-hero-food-distribution.jpg', 'Volunteers pass canned food and bananas along a table at a food distribution in Los Angeles')]
# Dec 27 2026, Alex's pick: a photo from The Boise Post in place of the stock bartender.
FNB_HERO = [('photos/fnb-hero-boise-post.jpg', 'Grilled shrimp, olives, croquettes and a cocktail on a wooden table at The Boise Post')]

def still_hero(html, stills):
    """Swap the page's opening (title block, then video) for a full photo with the title set over it, then the lede."""
    pat = re.compile(r'  <section class="p-intro" aria-labelledby="title">\n    <div class="text">\n      <p class="label">(.*?)</p>\n'
                     r'      <h1 id="title">(.*?)</h1>\n      <p class="lede">(.*?)</p>\n    </div>\n  </section>\n'
                     r'(?:  <div class="p-photo.*?\n  </div>\n)?', re.S)
    def sub(m):
        imgs = ''.join(f'      <img src="{f}" alt="{e(a)}"{" class=\"on\"" if i == 0 else ""} width="1600" height="900"{"" if i == 0 else " loading=\"lazy\""}>\n'
                       for i, (f, a) in enumerate(stills))
        many = len(stills) > 1
        toggle = '    <button class="loop-toggle" type="button" aria-pressed="false" aria-label="Pause slideshow"></button>\n' if many else ''
        # Alex, Dec 18 2026: headline over the photo (bare), no gold block.
        return (f'  <section class="p-hero bare{" stills" if many else ""}" aria-labelledby="title">\n    <div class="p-hero-img">\n{imgs}    </div>\n'
                f'    <div class="p-hero-block">\n      <p class="label">{m.group(1)}</p>\n      <h1 id="title">{m.group(2)}</h1>\n    </div>\n{toggle}  </section>\n'
                f'  <section class="p-intro" aria-label="Introduction">\n    <div class="text">\n      <p class="lede">{m.group(3)}</p>\n    </div>\n  </section>\n')
    html, n = pat.subn(sub, html, count=1)
    assert n == 1, 'still_hero'
    return html

CARDS = [
    ('Program evaluation',
     'We look at outcomes alongside what patients, families, and staff tell us about taking part. Then we work with the people running the program to understand what the results mean and what to try next.'),
    ('Community engagement',
     "Many projects need models that are both feasible and desirable to the communities they serve. That's often the hardest part, and the most interesting. We help clients and communities find them together."),
    ('Implementation planning',
     'Once staff decide what they want to change, we work with them on how it would fit into a clinic day. Who would do the work, and what would they need from their partners?'),
    # Alex, Dec 18 2026: Environment's What we do runs as a process, like F&B, and is not limited to coasts.
    ('Listening first',
     'Residents, business owners, agency staff, and funders each have different hopes for a project. Interviews, surveys, and mapping sessions give each group room to say what they are.'),
    ('Working sessions',
     'Those groups then meet to compare directions for the project. Some of the best ideas come out of their disagreements. We follow up with each group to work those ideas into the plan.'),
    ('Implementation strategy',
     'When your partners plan the project with you, they often stay to see it through. We help you write an implementation strategy around them.'),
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
    # order set by Alex Dec 23 2026; see St. Thomas line
    # Dec 25 2026, on Alex's ask: his NbS Belize report replaces the Strong Coasts report no. 4 cover, as a flip-through with a locked PDF download (printing allowed).
    dict(cover_label='', slug='belize-nbs', art='photos/covers/belize-nbs-report.jpg', place='Belize City, Belize', year='', title='What Is a Nature-Based Solution in Belize?',
         link='two-report-belize-nbs.html', pages='belize-nbs', pdf='reports/belize-nbs/TWG-What-Is-a-Nature-Based-Solution-in-Belize.pdf', portrait=True,
         lede='Planning mangrove and coral reef restoration with ministries, NGOs and community groups.',
         source='With Strong Coasts'),
    # Dec 23 2026, on Alex's ask: his rewritten Kane County report replaces the 2017 entry, in full, as a flip-through with a PDF download.
    # The PDF is Alex's Canva export, re-saved with editing locked (printing allowed). Pages rendered with pdftoppm -scale-to-x 1100.
    dict(cover_label='', slug='kane-county', art='photos/covers/kane-gateway.jpg', place='Kane County, Utah', year='', title='Branding a Gateway Town',
         link='two-report-kane-county.html', pages='kane-county', pdf='reports/kane-county/TWG-Branding-a-Gateway-Town.pdf', portrait=True,
         lede='What residents of Kanab, Utah wanted their town to be known for. Prepared for the Kane County Commission.',
         source='Community perspectives technical report'),
    # Alex, Dec 23 2026: Belize NbS first, then Kane County, then St. Thomas (Placencia report off the shelf).
    # Dec 25 2026, on Alex's ask: his St. Thomas report as a flip-through with a locked PDF download (printing allowed).
    dict(cover_label='', slug='st-thomas-visions', art='photos/covers/st-thomas-report.jpg', place='St. Thomas, USVI', year='', title='Visions of the Future in St. Thomas, USVI',
         link='two-report-st-thomas-visions.html', pages='st-thomas-visions', pdf='reports/st-thomas-visions/TWG-Visions-of-the-Future-in-St-Thomas.pdf', portrait=True,
         lede='How St. Thomas residents expect change to happen. Prepared for a local environmental management agency.'),
]
# Dec 18 2026: Healthcare covers. TWG reports drawn from Alex's published papers, with his analysis as the product.
# Places and years come from the papers; titles are plain descriptions for Alex to edit.
HC_REPORTS = [
    # Dec 24 2026, on Alex's ask: his updated Food Rx case study as a flip-through with a locked PDF download (printing allowed).
    dict(slug='food-rx', art='photos/covers/food-rx-report.jpg', place='Two community health clinics', year='', title='Food Prescription Program Evaluation',
         link='two-report-food-rx.html', pages='food-rx', pdf='reports/food-rx/TWG-Food-Prescription-Program-Evaluation.pdf', portrait=True,
         lede='Clinical and psychosocial outcomes and patient experiences in a food prescription pilot, 2020 to 2022.',
         field=('two-healthcare', 'Healthcare'), source='With USF'),
    # Dec 24 2026, on Alex's ask: his ED communication report as a flip-through with a locked PDF download (printing allowed).
    dict(slug='ed-communication', art='photos/covers/ed-communication-report.jpg', place='Two emergency departments', year='', title='Communication and Patient Satisfaction in the Emergency Department',
         link='two-report-ed-communication.html', pages='ed-communication', pdf='reports/ed-communication/TWG-Communication-and-Patient-Satisfaction-in-the-ED.pdf', portrait=True,
         lede='Six years of patient surveys from two emergency departments, 2012 to 2017.',
         field=('two-healthcare', 'Healthcare'), source='With Tampa General Hospital'),
    # Dec 24 2026, on Alex's ask: his ED interpretation report as a flip-through with a locked PDF download (printing allowed).
    dict(slug='ed-interpretation', art='photos/covers/ed-interpretation-report.jpg', place='An urban emergency department', year='', title='Language Interpretation and Patient Satisfaction in the Emergency Department',
         link='two-report-ed-interpretation.html', pages='ed-interpretation', pdf='reports/ed-interpretation/TWG-Language-Interpretation-and-Patient-Satisfaction-in-the-ED.pdf', portrait=True,
         lede='How Spanish-speaking patients rated four methods of interpretation.',
         field=('two-healthcare', 'Healthcare'), source='With Tampa General Hospital'),
    # Dec 27 2026, on Alex's ask: the NSF pandemic prevention workshop analysis, flip-through with a locked PDF.
    dict(slug='pandemic-prevention', art='photos/covers/pandemic-prevention-report-v2.jpg', place='A national online symposium', year='2021', title='Human Behavior and Pandemic Prevention',
         link='two-report-pandemic-prevention.html', pages='pandemic-prevention', pdf='reports/pandemic-prevention/TWG-Human-Behavior-and-Pandemic-Prevention.pdf', portrait=True,
         lede='Trust and community work, from a 2021 NSF symposium to today.',
         field=('two-healthcare', 'Healthcare'), source='Funded by the National Science Foundation'),
]
# Dec 18 2026: F&B market strategy reports. Titles from each report's cover with the client's name left off.
FNB_REPORTS = [
    # Alex, Dec 18 2026: all F&B samples are de-identified. No places, clients or hotels.
    # Dec 22 2026: covers from Alex's Canva versions of the nine sample reports (first page). Scenarios and Beacon use the saved web covers,
    # because their Canva first pages show an empty photo panel. Full PDFs go up later (LINKS_LIVE off), and never into this public repo.
    # Dec 27 2026, on Alex's ask: the Rooftop report as a flip-through (page images only; de-identified F&B samples get no PDF in this public repo).
    # Dec 27 2026, evening: Alex sent all three underwriting reports with new titles; Two Scenarios now a flip-through too.
    dict(slug='rooftop-strategy', art='photos/covers/rooftop-report-v2.jpg', place='De-identified sample', title='Underwriting a New Hotel Restaurant and Banquet Space', source='For a hotel in development',
         link='two-report-rooftop-strategy.html', pages='rooftop-strategy', lede='Market strategy and pro forma for a rooftop in a high-growth suburb.',
         field=('two-food-and-beverage', 'Food and Beverage')),
    dict(slug='two-scenarios', art='photos/covers/scenarios-report.jpg', place='De-identified sample', title='Two Positioning Scenarios for a Hotel Outlet', source='For a hotel rooftop',
         link='two-report-two-scenarios.html', pages='two-scenarios', lede='A midmarket and an upscale option for a hotel rooftop, compared side by side, with the market evidence to choose between them.',
         field=('two-food-and-beverage', 'Food and Beverage')),
    dict(slug='beacon-strategy', art='photos/covers/beacon-report-v2.jpg', link='two-sample-report.html', place='De-identified sample', title='Finding Growth in an Established Hotel', source='For a three-outlet hotel'),
]
# Dec 24 2026, on Alex's ask: concept development reports under step 2 (Concept and opening), each a flip-through with a locked PDF.
CONCEPT_REPORTS = [
    dict(slug='boise-post', art='photos/covers/boise-post-report.jpg', place='Boise, Idaho', title='Developing The Boise Post',
         link='two-report-boise-post.html', pages='boise-post', pdf='reports/boise-post/TWG-Developing-The-Boise-Post.pdf', landscape=True,
         lede='A shared plates concept on the 16th floor of the AC Marriott in downtown Boise.',
         field=('two-food-and-beverage', 'Food and Beverage')),
    # Dec 27 2026, on Alex's ask: Cielito beside The Boise Post.
    dict(slug='cielito', art='photos/covers/cielito-report.jpg', place='Scottsdale, Arizona', title='Developing Cielito',
         link='two-report-cielito.html', pages='cielito', pdf='reports/cielito/TWG-Developing-Cielito.pdf', landscape=True,
         lede='A Northwest Mexican rooftop restaurant at the AC Hotel in Old Town Scottsdale.',
         field=('two-food-and-beverage', 'Food and Beverage')),
]
# Dec 18 2026: peer-reviewed publications copied from Alex's academic CV (Webb_CV_Academic_Full, April 2026), with plain doi.org links.
# fields: which page lists the paper (hc = Healthcare, env = Environment). Alex to check the split.
PUBS = [
    dict(fields=('env',), authors='McAlister, M., E. Vicario, W.A. Webb, J. Walters, E. Nabong, Q. Zhang, K. Ghebremichael, Y. Gebrai, J. Mihelcic', year='2025',
         title='Stakeholder Engagement in Socio-Environmental Systems Research: A Review of Practices and Pathways to Purposeful Integration',
         journal='Environmental Science & Technology', url='https://doi.org/10.1021/acs.est.5c07977'),
    dict(fields=('hc',), authors='Heuer, J.N., G. Lehigh, W.A. Webb, N. Romero-Daza, D. Himmelgreen', year='2025',
         title='A Qualitative Evaluation of a Food Prescription Program during the COVID-19 Pandemic',
         journal='Annals of Anthropological Practice', url='https://doi.org/10.1111/napa.70025'),
    dict(fields=('env',), authors='Delgado, D., M. McAlister, W.A. Webb, C. Prouty, S. Ergas, M.A. Trotz', year='2025',
         title='Using Systems Thinking to Manage Tourist-Based Nutrient Pollution in Belizean Cayes',
         journal='Systems', url='https://doi.org/10.3390/systems13070544'),
    dict(fields=('env',), authors='Webb, W.A., E.C. Wells, C. Prouty, R.K. Zarger, M.A. Trotz', year='2024',
         title='Ethics and Ambiguity in Wastewater Development in Placencia, Belize',
         journal='Annals of Anthropological Practice', url='https://doi.org/10.1111/napa.12215'),
    dict(fields=('hc',), authors='Himmelgreen, D., W.A. Webb, J.N. Heuer, D. Gray, G.R. Lehigh', year='2024',
         title='Implementing a Food Prescription Program During COVID-19: Benefits and Barriers',
         journal='Healthcare', url='https://doi.org/10.3390/healthcare12020182'),
    dict(fields=('env',), authors='Webb, W.A., D. Delgado', year='2023',
         title='Working It Out Together: Toilets, Tourists, and an Interdisciplinary Experience',
         journal='Practicing Anthropology', url='https://doi.org/10.17730/0888-4552.45.3.11'),
    dict(fields=('hc', 'env'), authors='Wells, E.C., A.M. Vidmar, W.A. Webb, A.C. Ferguson, M.E. Verbyla', year='2022',
         title='Meeting the Water and Sanitation Challenges of Underbounded Communities in the U.S.',
         journal='Environmental Science & Technology', url='https://doi.org/10.1021/acs.est.2c03076'),
    dict(fields=('env',), authors='Wells, E.C., M.J. Wakhungu, W.A. Webb', year='2021',
         title='Water Infrastructures', journal='Oxford Research Encyclopedia of Anthropology',
         url='https://doi.org/10.1093/acrefore/9780190854584.013.474'),
    dict(fields=('hc',), authors='Villalona, S., C. Boxtha, W.A. Webb, C. Cervantes, J.W. Wilson', year='2020',
         title='"If At Least the Patient Could Not Be Forgotten About": Communication in the Emergency Department as a Predictor of Patient Satisfaction',
         journal='Journal of Patient Experience', url='https://doi.org/10.1177/2374373520957123'),
    dict(fields=('hc',), authors='Villalona, S., C. Cervantes, C. Boxtha, W.A. Webb, J.W. Wilson', year='2020',
         title='"I Felt Invisible Most of the Time": Communication and Satisfaction Among Patients Treated in Emergency Department Hallway Beds',
         journal='The American Journal of Emergency Medicine', url='https://doi.org/10.1016/j.ajem.2020.04.059'),
    dict(fields=('hc',), authors='Villalona, S., C. Jeannot, M. Yanez Yuncosa, W.A. Webb, C. Boxtha, J.W. Wilson', year='2020',
         title='Minimizing Variability in Interpretation Modality Among Spanish-Speaking Patients with Limited English Proficiency',
         journal='Hispanic Health Care International', url='https://doi.org/10.1177/1540415319856329'),
    dict(fields=('env',), authors='Wells, E.C., W.A. Webb, C.M. Prouty, R.K. Zarger, M.A. Trotz, L.M. Whiteford, J.R. Mihelcic', year='2019',
         title='Wastewater Technopolitics on the Southern Coast of Belize', journal='Economic Anthropology', url='https://doi.org/10.1002/sea2.12145'),
    dict(fields=('env',), authors='Alexandridis, K., S. Takemura, W.A. Webb, B. Lausche, J. Culter, T. Sato', year='2018',
         title='Semantic Knowledge Network Inference Across a Range of Stakeholders and Communities of Practice',
         journal='Environmental Modelling and Software', url='https://doi.org/10.1016/j.envsoft.2018.08.026'),
]
PLACES = ['Kanab, Utah', 'Belize', 'Miami', 'U.S. Virgin Islands']
# Empty for now; add a name only once it is cleared to print.
FUNDERS = []
SHELF_MIN = 3
if os.environ.get('TWG_SHELF_PREVIEW'):     # local layout check only: bracketed stand-ins, never packaged
    REPORTS = [dict(slug=f'demo{i}', place='[Place]', year='[Year]', title=f'[Report title {i}]', number='[00]', counts='[what the number counts]',
                    question='[What the client asked, in one sentence.]', changed='[What the client did differently because of the work.]') for i in range(1, 5)]
    PUBS = [dict(fields=('hc', 'env'), authors='[Authors]', year='[Year]', title='[Paper title]', journal='[Journal]', url='#') for _ in range(3)]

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

def pub_items(pubs):
    end = lambda t: t if t.endswith(('.', '?', '!')) else t + '.'
    return ''.join(f'      <li><span>{e(p["authors"])}. {e(p["year"])}. {e(end(p["title"]))} <em>{e(p["journal"])}</em>.</span> <a href="{p["url"]}" target="_blank" rel="noopener">Read the paper</a></li>\n' for p in pubs)

def shelf_section(items, label=None, heading=None, lede=None, sid='shelf'):
    """The report shelf: a head (label, heading, one line) over the drawn covers."""
    label = label or ("Recent work" if LINKS_LIVE else "Selected case studies")
    heading = heading or ("Reports you can open" if LINKS_LIVE else "Reports")
    lede = lede if lede is not None else ("We publish what clients and funders allow. Each cover opens the full report, page by page." if LINKS_LIVE else
                    "Reports we wrote or co-wrote with research teams and community partners. We publish what clients and funders allow.")
    return f'''  <section class="p-sec shelf-sec" aria-labelledby="{sid}">
    <div class="shelf-head">
      <div><p class="label">{e(label)}</p><h2 id="{sid}">{e(heading)}</h2></div>
{f"      <p>{e(lede)}</p>\n" if lede else ""}    </div>
    <ul class="reports">
{items}    </ul>
  </section>
'''

def cover_item(i, r):
        g = GROUNDS[i % len(GROUNDS)]
        motif = MOTIFS[i] if i < len(MOTIFS) else MOTIFS[1 + (i - 1) % (len(MOTIFS) - 1)]
        face = (f'<img src="{r["art"]}" alt="{"" if LINKS_LIVE else e(r["title"])}" loading="lazy">' if r.get('art') else
                (f'<span class="label">{e(r.get("cover_label", r.get("place")))}</span>' if r.get("cover_label", r.get("place")) else '') + f'<span class="report-cover-title">{e(r["title"])}</span>{motif}')
        cls = f'report-cover report-cover-{g}{" has-art" if r.get("art") else ""}'
        # Dec 22 2026: a report with its own 'link' (an F&B flip-through) opens even while LINKS_LIVE is off.
        href = r.get('link') or (report_href(r) if LINKS_LIVE else None)
        cover = (f'<a class="{cls}" href="{href}" aria-label="Open the report: {e(r["title"])}">{face}</a>' if href else
                 f'<div class="{cls}">{face}</div>')
        rows = [cover]
        # Alex, Dec 18 2026: no line under the covers.
        if r.get('source') and LINKS_LIVE:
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
def shelf(reports, pubs, places, all_link=True, lede=None, heading=None):
    items = ''.join(cover_item(i, r) for i, r in enumerate(reports))
    publist = pubs
    pubs = ''
    if publist:
        rows = pub_items(publist)
        more = '    <p class="all"><a href="two-publications.html">All publications</a></p>\n' if all_link else ''
        pubs = f'''  <section class="p-sec pubs" aria-labelledby="pubs">
    <div><p class="label">Peer-reviewed</p><h2 id="pubs">Publications</h2></div>
    <ul>
{rows}    </ul>
{more}  </section>
'''
    funded = f'    <div><p class="label">Funded by</p><p>{" &middot; ".join(e(x) for x in FUNDERS)}</p></div>\n' if FUNDERS else ''
    shelf_sec = shelf_section(items, heading=heading, lede=lede) if reports else ''
    if not places and not funded:
        return shelf_sec + pubs
    return f'''{shelf_sec}{pubs}  <section class="reach" aria-label="{"Places and funders" if FUNDERS else "Places"}">
    <div><p class="label">Where we have worked</p><p>{" &middot; ".join(e(x) for x in places)}</p></div>
{funded}  </section>
'''

def recent(f):
    """Reports, the Recent work panel, publications, then places. The panel stays until the covers carry their own lines."""
    if f.get('groups'):
        by = {r['slug']: r for r in f['reports']}
        # Alex: the headings needn't be so big, so they match the F&B report headings (h3).
        return ''.join(re.sub(r'<h2 (id="[^"]*")>(.*?)</h2>', r'<h3 \1>\2</h3>', shelf_section(''.join(cover_item(i, by[x]) for i, x in enumerate(slugs)), label='Selected case studies',
                                     heading=h, lede=l, sid=sid)).replace('<ul class="reports">', '<ul class="reports reports-few">') for h, l, slugs, sid in f['groups'])
    out = shelf(f['reports'], f['pubs'], f['places'], lede=f.get('shelf_lede'), heading=f.get('shelf_heading'))
    if LINKS_LIVE and f['reports']:
        return out
    # Dec 18 2026: the Recent work panel is off the field pages (case() returns nothing).
    return out

def case(p):
    """One recent project in its own panel. Alex, Dec 18 2026: dropped from field pages; the reports shelf covers it."""
    return ''
    return f'''  <section class="case" aria-labelledby="case">
    <p class="label" id="case">Recent work</p>
    <div class="one">
      <p class="body">{e(p["case"])}</p>
      <p class="note">{e(p["case_note"])}</p>
    </div>
  </section>
'''

def cards_for(names, heading='What we do'):
    """The service cards for one field, by name."""
    by = dict(CARDS)
    items = ''.join(f'''      <li>
        <h3>{e(h)}</h3>
        <p class="what">{e(by[h])}</p>
      </li>
''' for h in names)
    return f'''  <section class="p-sec" aria-labelledby="fields">
    <h2 id="fields">{e(heading)}</h2>
    <ul class="fields{" three" if len(names) == 3 else ""}">
{items}    </ul>
  </section>
'''

# The two field pages (Dec 18 2026). Copy is the approved Health and Environment copy, divided by field.
# Healthcare opens on type only until Alex picks a photo from his US work; Environment keeps his Belize aerial.
FIELDS = [
    dict(slug='two-healthcare', tag='Healthcare', title=H['title'], desc=H['desc'], lede=H['lede'], scene=H['scene'],
         cards=[], reports=HC_REPORTS,  # card texts kept in CARDS
         # Dec 27 2026, on Alex's yes: Healthcare reports split by service, like the F&B steps.
         # Dec 28 2026, Alex: a blurb under each heading, general to the kind of work (not to the reports shown).
         # Three moves each: a plain statement about the subject, what learning it requires, what the report gives.
         groups=[('Program Evaluation', "Health programs are a set of small routines that depend on whether people can keep them. Learning the daily rhythms of patients and staff requires a systematic understanding of human behavior. Program evaluations pair outcome measures with interviews and observation. They lay out where programs work and where they can do more.", ['food-rx'], 'shelf'),
                 ('Patient Experience Research', "Patient experience depends on how care is explained as well as how it is delivered. Seeing care as patients do requires listening to them and observing how their visits unfold. Patient experience studies identify where care works for patients and generate ideas for improving it.", ['ed-communication', 'ed-interpretation'], 'patient-experience'),
                 ('Public Health Planning', "Public health plans depend on large numbers of people changing their behavior. Anticipating those changes requires knowledge of the communities involved and the institutions they trust. Planning studies document community priorities and concerns before plans are set.", ['pandemic-prevention'], 'public-health')],
         # Alex, Dec 18 2026: no places, no shelf line, no publications list on Healthcare.
         pubs=[], places=[], shelf_lede='', case_from=H,
         hero=HC_PH_HERO, subject='Healthcare', ask='Tell us about your project'),
    dict(slug='two-environment', tag='Environment', title=C['title'], desc=C['desc'], lede=C['lede'], scene=C['scene'],
         # Dec 24 2026, Alex: leave the co-design section off for now (card texts kept in CARDS).
         cards=[], cards_heading='Co-designing projects', reports=REPORTS,
         # Alex, Dec 18 2026: publications stay off the field pages; the reports carry the work.
         # Dec 28 2026, Alex: the shelf is headed by the kind of work, with a blurb on co-design.
         pubs=[], places=[], shelf_heading='Community Planning', shelf_lede="Environmental projects change places people already know well. In co-design, residents and agencies plan them together, from choosing the site to deciding who runs it. That requires patience and a method. Co-design reports lay out the projects groups propose and the terms they set.", case_from=C,
         hero=HC_HERO, subject='Environment', ask='Tell us about your project'),
]

steps = ''.join(f'      <li><h3>{e(h)}</h3><p>{e(t)}</p></li>\n' for h, t in H['steps'])

def field_page(F):
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{F["tag"]} | The Wayfaring Group</title>
<meta name="description" content="{e(F["desc"])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Jost:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="twg.css?v=17">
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
  .case .pair p.body,.case .one p.body{{font-size:1.05rem;}}
  .case .one{{max-width:60ch;}}
  .pubs .all{{flex:1 1 100%;margin:0;text-align:right;}}
  .pubs .all a{{font-family:var(--label);font-weight:500;font-size:.72rem;letter-spacing:.13em;text-transform:uppercase;color:var(--ink);text-decoration:none;border-bottom:1.5px solid var(--ochre);padding:.4rem 0;}}
  .pubs h2 a{{color:inherit;text-decoration:none;}}
  @media (max-width:640px){{ .fields,.case .pair{{grid-template-columns:1fr;}} }}
</style>
</head>
<body>
<!-- Built by build-two-door-pages.py: edit the copy there, not here. -->

<header class="head">
  <a href="{HOME}" aria-label="The Wayfaring Group, home"><img class="logo" src="logo/TWG_Logo_B.svg" alt="The Wayfaring Group" width="288" height="120"></a>
{nav(F["slug"])}
</header>

<main>
  <section class="p-intro" aria-labelledby="title">
    <div class="text">
      <p class="label">{F["tag"]}</p>
      <h1 id="title">{e(F["title"])}</h1>
      <p class="lede">{e(F["lede"])}</p>
    </div>
  </section>
{cards_for(F["cards"], F.get("cards_heading", "What we do")) if F["cards"] else ""}
{recent(F)}
  <section class="p-close" aria-labelledby="close">
    <div class="close-text">
      <h2 id="close">How can we help?</h2>
      <a class="btn" href="mailto:{MAIL}?subject={F["subject"]}">{F["ask"]}</a>
    </div>
{bpp.panel(F["scene"])}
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
    if F['hero']:
        page = still_hero(page, F['hero'])
    open(F['slug'] + '.html', 'w').write(page)

for F in FIELDS:
    field_page(F)
fb = still_hero(open('two-food-and-beverage.html').read(), FNB_HERO)
open('two-food-and-beverage.html', 'w').write(fb)
# 3. About: why the firm starts with people, then the two doors.
ABOUT = dict(
    title='See your project the way the people who use it do',
    # Dec 24 2026, Alex: drop the tagline for now (he likes it; kept here). Set show_tagline=True to bring it back.
    tagline='People-centered research for a people-centered world', show_tagline=False,
    # Dec 27 2026: philosophy section, wording Alex approved (replaces the Dec 24 draft). Edit the words here.
    turn_h='Finding the way',
    turn=[
        'Wayfaring means finding your way as you go. You know where you’re headed. You ask for directions along the way.',
        'Many plans don’t get tested until the day people start using them. That can be an expensive way to find out if they work.',
        'The people who will live with the result usually know a good deal already. We start with them.',
    ],
    # Dec 27 2026, Alex: the About page is for beliefs, not process (the case studies show the work).
    # Four beliefs in a two-by-two grid under the philosophy. Edit the words here.
    think_h='How we think',
    think=[
        ('Good questions', 'A good question is one where the answer might surprise you. Most projects start with a few assumptions. Those are worth checking early, while they’re still cheap to change.'),
        ('People and numbers', 'A number means more once you’ve met the people behind it. A story means more once you know how often it comes up.'),
        ('Differences', 'The people around a project usually want different things from it. Bring them together early and those differences tend to improve the project.'),
        ('Along the way', 'You plan with the best you know. Then the first day comes and you learn the rest.'),
    ],
)
paras = ''.join(f'        <p>{e(t)}</p>\n' for t in ABOUT['turn'])
beliefs = ''.join(f'      <li>\n        <p class="label">{i:02d}</p>\n        <h3>{e(h)}</h3>\n        <p>{e(t)}</p>\n      </li>\n' for i, (h, t) in enumerate(ABOUT['think'], 1))
# Dec 24 2026, Alex and the main chat: the About page asks the questions clients bring, each linked to the work behind it.
QUESTIONS = [
    ('How does prescribing fresh fruits and vegetables improve the health of our patients?', 'healthcare.html#shelf'),
    ('What makes a great restaurant great?', 'food-and-beverage.html'),
    ('What do residents want their town to be known for?', 'report-kane-county.html'),
]
qs = ''.join(f'      <li><a href="{h}"><span>{e(q)}</span></a></li>\n' for q, h in QUESTIONS)
doors = ''.join(f'      <li><a href="{s}.html"><h3>{t}</h3><p>{d}</p></a></li>\n' for (s, t), d in zip(DOORS, [
    # Dec 24 2026, Alex ("topics are off"): Healthcare and Environment lines now match those pages and the home page.
    e(fnb['desc']), e('We help clinic staff and funders better understand program impacts and the communities they serve.'),
    e('We bring residents, agencies, engineers, and funders together early, while the design and the financing can still change.')]))
tagline_html = (f'      <p class="tagline">' + e(ABOUT['tagline']).replace('people-centered', '<span class="nw">people-centered</span>').replace('People-centered', '<span class="nw">People-centered</span>') + '</p>\n') if ABOUT.get('show_tagline') else ''
about_desc = f"{ABOUT['title']}. {ABOUT['tagline']}." if ABOUT.get('show_tagline') else f"{ABOUT['title']}. Research and strategy from The Wayfaring Group."
about_page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>About | The Wayfaring Group</title>
<meta name="description" content="{e(about_desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Jost:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="twg.css?v=17">
<style>
  .p-intro h1{{max-width:20ch;text-wrap:balance;}}
  .p-intro .tagline{{margin:clamp(1.25rem,2.5vw,2rem) 0 clamp(.5rem,1.5vw,1.25rem);font-family:var(--display);font-weight:500;font-size:clamp(1.3rem,2vw,1.7rem);line-height:1.2;text-wrap:balance;}}
  .nw{{white-space:nowrap;}}
  .phil{{padding-top:clamp(3rem,7vw,6rem);}}
  .phil .prose{{max-width:36em;}}
  .phil .prose p{{font-size:clamp(1.15rem,1.55vw,1.4rem);line-height:1.6;}}
  .phil .prose p + p{{margin-top:1.4em;}}
  .creed-sec{{padding-bottom:clamp(1rem,3vw,2.5rem);}}
  .creed{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(2.25rem,3.5vw,3.25rem) clamp(2rem,4vw,3.5rem);}}
  .creed li{{border-top:1.5px solid var(--ink);padding-top:1rem;}}
  .creed .label{{margin-top:0;}}
  .creed h3{{margin-top:.5rem;font-size:clamp(1.35rem,1.8vw,1.65rem);line-height:1.15;}}
  .creed li > p:not(.label){{margin-top:.65rem;font-size:1.0625rem;line-height:1.6;max-width:40ch;}}
  @media (max-width:700px){{ .creed{{grid-template-columns:1fr;}} }}
  .doors{{list-style:none;margin:clamp(1.75rem,3vw,2.5rem) 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2rem clamp(2rem,5vw,4.5rem);}}
  .doors a{{display:block;border-top:1.5px solid var(--ink);padding-top:1rem;text-decoration:none;color:inherit;}}
  .doors h3{{display:inline;font-size:clamp(1.3rem,1.7vw,1.55rem);line-height:1.15;background:linear-gradient(var(--ochre),var(--ochre)) 0 100%/0 2px no-repeat;transition:background-size .25s ease;}}
  .doors a:hover h3,.doors a:focus-visible h3{{background-size:100% 2px;}}
  .doors p{{margin-top:.5rem;font-size:1rem;line-height:1.55;max-width:44ch;}}
  @media (max-width:900px){{ .doors{{grid-template-columns:1fr;}} }}
  .qs{{list-style:none;margin:0;padding:0;max-width:40rem;}}
  .qs li{{border-top:1px solid var(--clay);}}
  .qs li:first-child{{border-top:0;}}
  .qs li:first-child a{{padding-top:0;}}
  .qs li:last-child{{border-bottom:1px solid var(--clay);}}
  .qs a{{display:block;padding:clamp(.85rem,1.5vw,1.1rem) 0;font-family:var(--display);font-weight:500;font-size:clamp(1.15rem,1.6vw,1.4rem);line-height:1.3;color:inherit;text-decoration:none;text-wrap:balance;}}
  .qs a span{{background:linear-gradient(var(--ochre),var(--ochre)) 0 100%/0 2px no-repeat;transition:background-size .25s ease;}}
  .qs a:hover span,.qs a:focus-visible span{{background-size:100% 2px;}}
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
{tagline_html}    </div>
  </section>

  <section class="p-sec split phil" aria-labelledby="turn">
    <h2 id="turn">{e(ABOUT['turn_h'])}</h2>
    <div class="prose">
{paras}    </div>
  </section>

  <section class="p-sec split creed-sec" aria-labelledby="think">
    <h2 id="think">{e(ABOUT['think_h'])}</h2>
    <ol class="creed">
{beliefs}    </ol>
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
print('wrote two-food-and-beverage.html, two-healthcare.html, two-environment.html, two-about.html')

# 4. Food and Beverage: the Recent work panel is dropped (the open outlets stand in for case studies).
fb = open('two-food-and-beverage.html').read()
fb, n = re.subn(r'  <section class="case".*?</section>\n', lambda m: '', fb, flags=re.S)
assert n == 1
open('two-food-and-beverage.html', 'w').write(fb)

# Shell for pages that reuse a field page's head, header and footer.
shell = open('two-environment.html').read()
shell = re.sub(r'  <nav class="site".*?</nav>', lambda m: nav('two-sample-report'), shell, flags=re.S)

# 5. Sample report (Dec 2026): the whole de-identified Three-Outlet Hotel Operating Review as a flip-through book.
# Pages are rendered from ../TWG_Sample_Three-Outlet Hotel Operating Review (De-identified).pdf into sample-report/
# (pdftoppm -scale-to 1400 -jpeg). The flip uses StPageFlip (page-flip 2.0.7) from jsDelivr; without it the pages
# simply stack and scroll.
# Dec 27 2026, on Alex's ask: a short summary under each report's lede. The first drafts (two sentences, 8:38 PM)
# were set aside; these are the wording Alex approved later that night. Each opens on who wanted to know what,
# then gives the findings, with no background and no "we". Edit the words here.
BLURBS = {
 'boise-post': "Ownership wanted a top-floor restaurant in downtown Boise that would draw locals as well as hotel guests. The kitchen was small for about 110 seats. Reviews of the city’s leading restaurants shared one complaint, the wait for food and drinks. The menu became shared plates, which leave the kitchen as soon as they’re ready. The Boise Post opened in May 2026.",
 'cielito': "Ownership was opening a hotel in Old Town Scottsdale with a restaurant on the roof. The rooftop kitchen was about 200 square feet with no hood. Many of the good restaurants nearby had short menus, while several hotel rooftops drew complaints about slow service and high prices. Cielito opened in February 2026 with a short Northwest Mexican menu and staff trained to make guests feel expected.",
 'rooftop-strategy': "The developers of a 142-room hotel wanted to know if a rooftop restaurant and banquet space could be profitable. Most restaurants in the area were chains, while more than half of surveyed residents wanted more fine dining. Diners there preferred comfort and familiar dishes over trendy concepts. The pro forma projects about $2.62 million in annual revenue and a six-year payback.",
 'two-scenarios': "Ownership of a hotel under development wanted to know if its rooftop should be midmarket or upscale. The rooftop as designed suited the midmarket option. The upscale option earned more in the pro formas, about $2.69 million a year against $1.96 million. In the local market, service quality was the main difference between the best-reviewed restaurants and the rest.",
 'sample': "Ownership of a downtown hotel wanted to know how to improve its brasserie, rooftop bar and banquet business. Revenue from the three had held steady for three years. The review projects annual food and beverage revenue rising from $9.2 million to $11.1 million. Most of the increase comes from repositioning the brasserie for dinner.",
 'food-rx': "Two community health clinics wanted to know how their food prescription pilot was working before expanding it. Patients reported modestly less food insecurity and stress, while clinic measurements were mixed. Half redeemed a quarter or less of their $25 weekly vouchers. In interviews, patients described trouble getting to the pantry and valued the staff who asked about their week.",
 'ed-communication': "Many emergency departments want to know how staff can improve patients’ experience while crowding and long waits persist. In six years of surveys from two departments, patients who wrote about confusion during their visit were the most likely to rate it negatively. Pain and hallway beds also predicted negative ratings, while hours spent in the department did not. Hallway patients described a lack of privacy and feeling forgotten.",
 'ed-interpretation': "Emergency departments have several ways to interpret for Spanish-speaking patients and need to know how patients rate each one. Patients with a video interpreter rated their visit highest, although only 14 of the 100 surveyed had one. Ratings with phone, staff and family interpreters were lower and close together. Patients who kept one method through the visit rated it 80 out of 100, compared with 65 when the method changed.",
 'pandemic-prevention': "Public agencies and funders want to know how to support trust with communities before a health emergency. At a 2021 symposium, more than 250 researchers and practitioners wrote that such trust takes time to establish. Many of the barriers they described came from the systems meant to support the work, such as short funding cycles. They wanted communities and social scientists invited from the start.",
 'belize-nbs': "Conservation organizations in Belize wanted to know how to plan mangrove and reef projects with the people who live beside them. At a one-day workshop, most groups planned a mangrove project in a place where people live. Groups described community support as both a challenge and an opportunity. Several expected that a restored site could later be cut down or built over.",
 'kane-county': "The Kane County Commission asked Kanab residents about the image they wanted for their town before choosing one thing to promote. Residents most often wanted Kanab known for its scenery. Many valued its small-town feel and wanted the town to serve locals as well as visitors. Many also described tension between newcomers and long-term residents.",
 'st-thomas-visions': "A local environmental management agency wanted to know how St. Thomas residents expected change to happen. Four of five groups chose a future in which people respond only once a limit is reached. Residents expected the pressure to come from a disaster, an enforced rule or neighbors acting together. Many were already teaching and cleaning beaches ahead of any crisis.",
}
SHOW_BLURBS = True
# Dec 28 2026, on Alex's ask: reports from NSF-funded work carry the funder's credit and NSF's disclaimer under the
# page buttons, in the same words as the report's last page. Award numbers: Belize from the report; St. Thomas from
# Alex's 2013 UVI thesis (Strong Coasts did not fund it); pandemic from the original symposium report.
NSF_DISCLAIMER = "Any opinions, findings, and conclusions or recommendations expressed in this material are those of the author(s) and do not necessarily reflect the views of the National Science Foundation."
FUNDING = {
 'belize-nbs': "This material is based upon work supported by the National Science Foundation under Grant No. 2209284. " + NSF_DISCLAIMER,
 'st-thomas-visions': "This material is based upon work supported by the National Science Foundation under Grant No. 0814417 (VI-EPSCoR). The Research Institute for Humanity and Nature gave additional support. " + NSF_DISCLAIMER,
 'pandemic-prevention': "This material is based upon work supported by the National Science Foundation under Grants No. 2119179, No. 2027784, and No. 1735320. " + NSF_DISCLAIMER,
}
import glob
pages = sorted(glob.glob('sample-report/q-*.jpg'))
imgs = ''.join(f'      <div class="pg"><img src="{p}" alt="Sample report, page {i}" width="1400" height="788"{' loading="lazy" decoding="async"' if i > 2 else ''}></div>\n'
               for i, p in enumerate(pages, 1))
sample_main = f'''<main>
  <section class="p-intro" aria-labelledby="title">
    <div class="text">
      <p class="label"><a href="two-food-and-beverage.html">Food and Beverage</a> &middot; Sample report</p>
      <h1 id="title">Finding Growth in an Established Hotel</h1>
      <p class="lede">This is a full operating review. Names, places, and figures have been changed. Flip through to see how the review moves from research to recommendations.</p>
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
      <button type="button" class="book-big">Read full size</button>
    </div>
  </section>
  <section class="p-close" aria-labelledby="close">
    <div class="close-text">
      <h2 id="close">Want one for your property?</h2>
      <a class="btn" href="mailto:{MAIL}?subject=Food%20and%20beverage">Tell us about your project</a>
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
  // Alex, Dec 25 2026: a page has to fit the window's height, with the buttons under it, so nobody scrolls after a flip.
  var vh = Math.max(360, window.innerHeight - 120), wrap = el.parentNode;
  wrap.style.maxWidth = Math.floor(vh / 0.5625) + 'px';
  var cw = el.parentNode.clientWidth;
  var pf = new St.PageFlip(el, {width: cw, height: Math.round(cw * 0.5625), size: 'stretch',
    minWidth: Math.round(cw * 0.55), maxWidth: cw, minHeight: Math.round(cw * 0.3), maxHeight: Math.round(cw * 0.5625),
    showCover: false, usePortrait: true, maxShadowOpacity: 0.35, mobileScrollSupport: true, disableFlipByClick: true, flippingTime: still ? 1 : 800});
  pf.loadFromHTML(el.querySelectorAll('.pg'));
  window.twgBook = pf;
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
VIEWER = r'''<div class="zoom" id="zoom" hidden role="dialog" aria-modal="true" aria-label="Full-size page">
  <div class="zoom-bar">
    <button type="button" class="btn zoom-prev" aria-label="Previous page">&larr; Back</button>
    <span class="zoom-count" aria-live="polite"></span>
    <button type="button" class="btn zoom-next" aria-label="Next page">Next &rarr;</button>
    <button type="button" class="zoom-close" aria-label="Close full size">Close &times;</button>
  </div>
  <div class="zoom-scroll"></div>
</div>
<script>
// Dec 27 2026, on Alex's ask: the flip-through is hard to read, so any page opens full size, one page at a time.
// Alex, 9:28 PM: keep the page turns in the full-size view too, so it is a second, larger flip-through.
(function () {
  var box = document.getElementById('zoom'), book = document.getElementById('book');
  if (!box || !book) return;
  var imgs = Array.prototype.slice.call(book.querySelectorAll('.pg img')).map(function (im) {
    return {src: im.getAttribute('src'), alt: im.getAttribute('alt'), w: +im.getAttribute('width') || 1100, h: +im.getAttribute('height') || 1424};
  });
  var scr = box.querySelector('.zoom-scroll'), count = box.querySelector('.zoom-count'), at = 0, back = null, zpf = null, pic = null;
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function label() { count.textContent = 'Page ' + (at + 1) + ' of ' + imgs.length; }
  function makeBook(i) {
    scr.innerHTML = '';
    var w = Math.min(scr.clientWidth, imgs[0].w), h = Math.round(w * imgs[0].h / imgs[0].w);
    if (!window.St || !St.PageFlip) {                       // no library: one picture at a time
      pic = document.createElement('img'); scr.appendChild(pic); show(i); return;
    }
    var wrap = document.createElement('div'); wrap.className = 'zoom-wrap'; wrap.style.maxWidth = w + 'px';
    var el = document.createElement('div'); el.className = 'zoom-book';
    el.innerHTML = imgs.map(function (p) { return '<div class="zpg"><img src="' + p.src + '" alt="' + p.alt.replace(/"/g, '&quot;') + '"></div>'; }).join('');
    wrap.appendChild(el); scr.appendChild(wrap);
    // Same settings as the flip-through on the page, one page wide, so it turns pages the same way.
    zpf = new St.PageFlip(el, {width: w, height: h, size: 'stretch', minWidth: Math.round(w * 0.6), maxWidth: w,
      minHeight: Math.round(h * 0.6), maxHeight: h, showCover: false, usePortrait: true, maxShadowOpacity: 0.35,
      mobileScrollSupport: true, disableFlipByClick: true, flippingTime: still ? 1 : 700});
    zpf.loadFromHTML(el.querySelectorAll('.zpg'));
    if (i) zpf.turnToPage(i);
    at = i; label();
    zpf.on('flip', function (ev) { at = ev.data; label(); scr.scrollTop = 0; });
  }
  function show(i) {                                         // used only without the library
    at = Math.max(0, Math.min(imgs.length - 1, i));
    pic.src = imgs[at].src; pic.alt = imgs[at].alt; scr.scrollTop = 0; label();
  }
  function go(d) {
    if (zpf) { d > 0 ? zpf.flipNext() : zpf.flipPrev(); } else if (pic) { show(at + d); }
  }
  function open(i) {
    back = document.activeElement; box.hidden = false;
    document.documentElement.classList.add('zoom-on');
    makeBook(Math.max(0, Math.min(imgs.length - 1, i)));
    box.querySelector('.zoom-close').focus();
  }
  function close() {
    if (zpf) { at = zpf.getCurrentPageIndex(); try { zpf.destroy(); } catch (e) {} zpf = null; }
    scr.innerHTML = ''; pic = null;
    box.hidden = true; document.documentElement.classList.remove('zoom-on');
    if (window.twgBook) { try {
      window.twgBook.turnToPage(at);
      var c = document.querySelector('.book-count');
      if (c) c.textContent = 'Page ' + (window.twgBook.getCurrentPageIndex() + 1) + ' of ' + window.twgBook.getPageCount();
    } catch (e) {} }
    if (back && back.focus) back.focus();
  }
  window.twgZoom = open;
  var btn = document.querySelector('.book-big');
  if (btn) btn.onclick = function () { open(window.twgBook ? window.twgBook.getCurrentPageIndex() : 0); };
  book.addEventListener('click', function (ev) {
    var pg = ev.target.closest && ev.target.closest('.pg');
    if (!pg) return;
    if (window.twgBook && window.twgBook.getState && window.twgBook.getState() !== 'read') return;  // a corner drag or flip is under way
    var im = pg.querySelector('img'), src = im ? im.getAttribute('src') : null;
    for (var k = 0; k < imgs.length; k++) if (imgs[k].src === src) { open(k); return; }
  });
  box.querySelector('.zoom-prev').onclick = function () { go(-1); };
  box.querySelector('.zoom-next').onclick = function () { go(1); };
  box.querySelector('.zoom-close').onclick = close;
  document.addEventListener('keydown', function (ev) {
    if (box.hidden) return;
    if (ev.key === 'Escape') close();
    else if (ev.key === 'ArrowRight') go(1);
    else if (ev.key === 'ArrowLeft') go(-1);
    else return;
    ev.preventDefault(); ev.stopImmediatePropagation();
  }, true);
})();
</script>
'''
book_js = book_js + VIEWER
book_js_portrait = book_js.replace(
    """  var cw = el.parentNode.clientWidth;
  var pf = new St.PageFlip(el, {width: cw, height: Math.round(cw * 0.5625), size: 'stretch',
    minWidth: Math.round(cw * 0.55), maxWidth: cw, minHeight: Math.round(cw * 0.3), maxHeight: Math.round(cw * 0.5625),
    showCover: false,""",
    """  // Letter pages: two side by side like a magazine on wide screens, one at a time on phones. The cover opens alone.
  wrap.style.maxWidth = '';
  var cw = el.parentNode.clientWidth, two = cw >= 720, pw = two ? Math.floor(cw / 2) : cw;
  pw = Math.min(pw, Math.floor(vh * 612 / 792));
  var ph = Math.round(pw * 792 / 612);
  wrap.style.maxWidth = (two ? 2 * pw : pw) + 'px';
  var pf = new St.PageFlip(el, {width: pw, height: ph, size: 'stretch',
    minWidth: Math.round(pw * 0.6), maxWidth: pw, minHeight: Math.round(ph * 0.6), maxHeight: ph,
    showCover: true,""")
assert book_js_portrait != book_js
# Landscape letter pages (the concept reports): one page at a time, at the page's own proportions.
book_js_letter = book_js.replace('0.5625', '0.7727')
assert book_js_letter.count('0.7727') == 3
# Alex, Dec 25 2026: the Boise Post pages looked bigger than the other reports. A landscape page now stands no taller
# than a letter page in the two-page view of the other reports.
book_js_letter = book_js_letter.replace("wrap.style.maxWidth = Math.floor(vh / 0.7727) + 'px';",
    "wrap.style.maxWidth = Math.floor(Math.min(vh, Math.floor(wrap.clientWidth / 2) * 792 / 612) / 0.7727) + 'px';")
assert 'wrap.clientWidth / 2' in book_js_letter
out = re.sub(r'<main>.*</main>', lambda m: sample_main, shell, flags=re.S)
out = re.sub(r'<title>.*?</title>', '<title>Finding Growth in an Established Hotel | The Wayfaring Group</title>', out)
out = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="A de-identified hotel food and beverage operating review by The Wayfaring Group.">', out)
out = re.sub(r'<style>.*?</style>\n', '', out, flags=re.S)
if SHOW_BLURBS:
    out = out.replace('Flip through to see how the review moves from research to recommendations.</p>', 'Flip through to see how the review moves from research to recommendations.</p>\n      <p class="blurb">' + e(BLURBS['sample']) + '</p>')
    assert 'class="blurb"' in out
out = out.replace('</body>', book_js + '</body>')
open('two-sample-report.html', 'w').write(out)

# N4: each finished report gets its own flip-through page, built like the sample report, with a PDF download beside it.
for r in REPORTS + HC_REPORTS + CONCEPT_REPORTS + FNB_REPORTS:
    if not r.get('pages'):
        continue
    rp = sorted(glob.glob(f'reports/{r["pages"]}/p-*.jpg'))
    assert rp, r['slug']
    pw, ph = (1100, 1424) if r.get('portrait') else (1100, 850) if r.get('landscape') else (1400, 788)
    rimgs = ''.join(f'      <div class="pg"><img src="{q}" alt="{e(r["title"])}, page {i}" width="{pw}" height="{ph}"{' loading="lazy" decoding="async"' if i > 2 else ''}></div>\n'
                    for i, q in enumerate(rp, 1))
    pdf = f'\n      <a class="btn" href="{r["pdf"]}" download>Download the PDF</a>' if r.get('pdf') else ''
    rmain = sample_main.replace('<p class="label"><a href="two-food-and-beverage.html">Food and Beverage</a> &middot; Sample report</p>',
                                f'<p class="label"><a href="{r.get("field", ("two-environment", "Environment"))[0]}.html">{r.get("field", ("two-environment", "Environment"))[1]}</a> &middot; {e(r["place"])}{", " + e(r["year"]) if r.get("year") else ""}</p>')
    rmain = re.sub(r'<h1 id="title">.*?</h1>', f'<h1 id="title">{e(r["title"])}</h1>', rmain)
    # 'lede' shows only on the report page; 'question' would also print under the cover, which Alex turned off (Dec 18).
    rmain = re.sub(r'<p class="lede">.*?</p>', f'<p class="lede">{e(r.get("lede") or r["question"])}</p>', rmain)
    if SHOW_BLURBS and r['slug'] in BLURBS:
        rmain = rmain.replace('</p>\n    </div>\n  </section>\n  <section class="p-sec book-sec"', f'</p>\n      <p class="blurb">{e(BLURBS[r["slug"]])}</p>\n    </div>\n  </section>\n  <section class="p-sec book-sec"', 1)
        assert 'class="blurb"' in rmain, r['slug']
    rmain = re.sub(r'(<div class="book" id="book">\n).*?(      </div>\n    </div>)', lambda m: m.group(1) + rimgs + m.group(2), rmain, flags=re.S)
    rmain = rmain.replace(f'aria-label="Sample report, {len(pages)} pages"', f'aria-label="{e(r["title"])}, {len(rp)} pages"')
    rmain = rmain.replace('<span class="book-count" aria-live="polite"></span>', '<span class="book-count" aria-live="polite"></span>' + pdf)
    rmain = rmain.replace('<h2 id="close">Want one for your property?</h2>', '<h2 id="close">How can we help?</h2>')
    if r['slug'] in FUNDING:
        rmain = rmain.replace('      <button type="button" class="book-big">Read full size</button>\n    </div>\n  </section>',
                              f'      <button type="button" class="book-big">Read full size</button>\n    </div>\n    <p class="fund-note">{e(FUNDING[r["slug"]])}</p>\n  </section>', 1)
        assert 'class="fund-note"' in rmain, r['slug']
    fslug, fname = r.get('field', ('two-environment', 'Environment'))
    rmain = rmain.replace('?subject=Food%20and%20beverage">Tell us about your project', f'?subject={fname.replace(" ", "%20")}">Tell us about your project')
    rout = re.sub(r'<main>.*</main>', lambda m: rmain, shell, flags=re.S)
    rout = re.sub(r'  <nav class="site".*?</nav>', lambda m: nav(fslug), rout, flags=re.S)
    rout = re.sub(r'<title>.*?</title>', f'<title>{e(r["title"])} | The Wayfaring Group</title>', rout)
    rout = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e((SHOW_BLURBS and BLURBS.get(r["slug"])) or r["title"] + ": a report by The Wayfaring Group.")}">', rout)
    rout = re.sub(r'<style>.*?</style>\n', '', rout, flags=re.S)
    rout = rout.replace('</body>', (book_js_portrait if r.get('portrait') else book_js_letter if r.get('landscape') else book_js) + '</body>')
    open(f'two-report-{r["slug"]}.html', 'w').write(rout)

# Food and Beverage: the sample band invites owners in and links to the book.
fb = open('two-food-and-beverage.html').read()
fnb_shelf = shelf_section(''.join(cover_item(i, r) for i, r in enumerate(FNB_REPORTS)), label='Selected case studies', heading='Market Strategy Reports',
                          lede='Our strategy reports cover the market, the competing restaurants, and the numbers owners need to decide.', sid='strategy')
# Alex, Dec 18 2026: Open and operating comes first, then the strategy reports.
fb, n = re.subn(r'(  <section class="sample")', lambda m: fnb_shelf + m.group(1), fb)
assert n == 1
# Dec 27 2026: Alex asked to remove the sample report box at the bottom of the F&B page.
fb, n = re.subn(r'  <section class="sample".*?</section>\n', '', fb, flags=re.S)
assert n == 1
# Dec 23 2026, evening: Alex's edit notes. The page is organized around three numbered steps. Copy is Alex's, pasted exactly.
fb, n = re.subn(r'\s*<p class="lead-by">.*?</p>', '', fb, count=1, flags=re.S)
assert n == 1
def cut(pat):
    global fb
    m = re.search(pat, fb, flags=re.S); assert m, pat
    fb = fb[:m.start()] + fb[m.end():]
    return m.group(0)
services_sec = cut(r'  <section class="p-sec" aria-labelledby="services">.*?</section>\n')
market_sec = cut(r'  <section class="p-sec" aria-labelledby="market">.*?</section>\n')
shelf_sec = cut(r'  <section class="p-sec shelf-sec" aria-labelledby="strategy">.*?</section>\n')
# moved blocks: outer section becomes a div inside its step, heading demoted to H3
market_sec = market_sec.replace('<p class="sec-lede">Concepts we have opened with Chef Shon Foster.</p>', '<p class="sec-lede">Chef Shon Foster\'s concepts currently in market.</p>')
assert 'currently in market' in market_sec
# Alex, Dec 23 evening: the shelf's intro line read oddly, and Step 1's copy already says what the reports hold, so it is dropped.
shelf_sec, n = re.subn(r'\s*<p>Our strategy reports cover the market.*?</p>', '', shelf_sec, flags=re.S)
assert n == 1
market_blk = (market_sec.replace('<section class="p-sec" aria-labelledby="market">', '<div class="step-sub" aria-labelledby="market">')
              .replace('</section>', '</div>').replace('<h2 id="market">Open and operating</h2>', '<h3 id="market">Open and operating</h3>')
              .replace('<h3 class="mark">', '<h4 class="mark">').replace('</a></h3>', '</a></h4>'))
shelf_blk = (shelf_sec.replace('<section class="p-sec shelf-sec" aria-labelledby="strategy">', '<div class="step-sub shelf-sec" aria-labelledby="strategy">')
             .replace('</section>', '</div>').replace('<h2 id="strategy">Market Strategy Reports</h2>', '<h3 id="strategy">Market Strategy Reports</h3>'))
assert '<h3 id="market">' in market_blk and '<h3 id="strategy">' in shelf_blk
concept_blk = (shelf_section(''.join(cover_item(i, r) for i, r in enumerate(CONCEPT_REPORTS)), label='Selected case studies', heading='Concept Development', lede='', sid='concept-reports')
               .replace('<section class="p-sec shelf-sec" aria-labelledby="concept-reports">', '<div class="step-sub shelf-sec" aria-labelledby="concept-reports">')
               .replace('</section>', '</div>').replace('<h2 id="concept-reports">', '<h3 id="concept-reports">').replace('<ul class="reports">', '<ul class="reports reports-few">').replace('Concept Development</h2>', 'Concept Development</h3>'))
assert '<h3 id="concept-reports">' in concept_blk
INTRO = """  <section class="p-intro" aria-label="Introduction">
    <div class="text">
      <p class="lede">Creating a new restaurant is a balancing act. You need to fit in with the community while bringing something new. Get both right and the locals and the hotel guests end up at the same table. It takes three steps.</p>
    </div>
    <ul class="fields three step-row">
      <li><p class="label">Step 1</p><p class="step-go"><a href="#market-strategy">Market strategy and underwriting</a></p></li>
      <li><p class="label">Step 2</p><p class="step-go"><a href="#concept">Concept and opening</a></p></li>
      <li><p class="label">Step 3</p><p class="step-go"><a href="#asset-management">F&amp;B asset management</a></p></li>
    </ul>
  </section>
"""
STEPS = """  <div id="services">
  <section class="p-sec step" id="market-strategy" aria-labelledby="market-strategy-h">
    <p class="label">Step 1</p>
    <h2 id="market-strategy-h">Market strategy and underwriting</h2>
    <div class="step-copy">
      <p>Restaurants are cultural places of belonging and identity. Fine dining in a Midwest suburb is a different experience from fine dining in SoHo.</p>
      <p>The best way to learn the difference is to go eat, and to talk with the people who run those restaurants and the people who frequent them.</p>
      <p>Market strategy reports lay out the investment case based on a specific market and restaurant layout. Each takes about two months.</p>
    </div>
""" + shelf_blk + """  </section>

  <section class="p-sec step" id="concept" aria-labelledby="concept-h">
    <p class="label">Step 2</p>
    <h2 id="concept-h">Concept and opening</h2>
    <div class="step-copy">
      <p>Restaurants worth mentioning have a point of view. It shows in the brand, the space, the recipes, service ware, and the training. Our concierge process puts them all together in the context of the market insights and financial goals.</p>
    </div>
    <div class="shon">
      <div class="shon-img"><img src="photos/shon-dunes.jpg" alt="Chef Shon Foster in his apron on the red sand dunes near Kanab, Utah" width="1500" height="844" loading="lazy"></div>
      <div class="shon-text">
        <p class="label">Creative director</p>
        <h3 id="shon"><a href="https://www.chefshon.com/" target="_blank" rel="noopener">Chef Shon Foster</a></h3>
        <p>Shon is an award-winning chef<a class="fn-ref" href="#shon-note" aria-describedby="shon-note">*</a> who owns and operates three restaurants in southern Utah. He has made these decisions many times, with his own money. As creative director, he develops the menu with your kitchen and staff in mind. A dish has to make sense on the menu and on a busy night.</p>
        <p class="shon-links"><a href="https://www.instagram.com/chefshon/" target="_blank" rel="noopener">Instagram</a><a href="https://www.linkedin.com/pub/shon-foster/1b/464/27a" target="_blank" rel="noopener">LinkedIn</a><a href="https://www.chefshon.com/" target="_blank" rel="noopener">chefshon.com</a></p>
      </div>
    </div>
    <p class="step-note" id="shon-note">*Golden Spoon Award (Restaurateur of the Year), Utah Restaurant Association, 2026. Chef of the Year, 2023. Executive chef at Amangiri when Travel &amp; Leisure named it one of America's Best Hotels for Foodies.</p>
""" + concept_blk + """  </section>

  <section class="p-sec step" id="asset-management" aria-labelledby="asset-management-h">
    <p class="label">Step 3</p>
    <h2 id="asset-management-h">F&amp;B asset management</h2>
    <div class="step-copy">
      <p>A restaurant keeps changing after it opens. Staff turn over, costs move and a new place opens down the street.</p>
      <p>We stay on as your F&amp;B asset manager, working alongside your operator and checking the restaurant against the pro forma. When costs move or a dish doesn&rsquo;t sell, we catch it early and help you adjust.</p>
    </div>
""" + market_blk + """  </section>
  </div>
"""
fb, n = re.subn(r'  <section class="p-intro".*?</section>\n', lambda m: INTRO + STEPS, fb, count=1, flags=re.S)
assert n == 1
assert 'makes those calls' not in fb and 'From Concept to F&amp;B Asset Management' not in fb
open('two-food-and-beverage.html', 'w').write(fb)
print('wrote two-sample-report.html with', len(pages), 'pages')

# Publications (Dec 18 2026): every paper on one page, grouped by field, linked from each field page and the footer.
GROUPS = [('hc', 'Healthcare', 'two-healthcare'), ('env', 'Environment', 'two-environment')]
blocks = ''
for key, name, slug in GROUPS:
    ps = [p for p in PUBS if key in p.get('fields', ())]
    if ps:
        blocks += f'''  <section class="p-sec pubs" aria-labelledby="pubs-{key}">
    <div><p class="label">Peer-reviewed</p><h2 id="pubs-{key}"><a href="{slug}.html">{name}</a></h2></div>
    <ul>
{pub_items(ps)}    </ul>
  </section>
'''
pmain = f'''<main>
  <section class="p-intro" aria-labelledby="title">
    <div class="text">
      <p class="label">Publications</p>
      <h1 id="title">Peer-Reviewed Publications</h1>
      <p class="lede">Papers we wrote or co-wrote with research teams, grouped by field.</p>
    </div>
  </section>
{blocks}  <section class="p-close" aria-labelledby="close">
    <div class="close-text">
      <h2 id="close">How can we help?</h2>
      <a class="btn" href="mailto:{MAIL}?subject=How%20can%20we%20help%3F">Start a conversation</a>
    </div>
{bpp.panel('steps')}
  </section>
</main>'''
pout = re.sub(r'<main>.*</main>', lambda m: pmain, shell, flags=re.S)
pout = re.sub(r'  <nav class="site".*?</nav>', lambda m: nav('two-publications'), pout, flags=re.S)
pout = re.sub(r'<title>.*?</title>', '<title>Publications | The Wayfaring Group</title>', pout)
pout = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Peer-reviewed publications by The Wayfaring Group, in healthcare and the environment.">', pout)
open('two-publications.html', 'w').write(pout)
print('wrote two-publications.html with', len(PUBS), 'papers')
