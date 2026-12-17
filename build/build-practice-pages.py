#!/usr/bin/env python3
"""Builds the three practice pages from one template, so they share structure.
Edit the copy in PAGES below, then run:  python3 build-practice-pages.py
Copy comes from the v9 practice pages, updated for the current home page (Nov 2026)."""
import os
from html import escape

HOME = 'twg-site-v22.html'   # becomes index.html at launch
MAIL = 'contact@thewayfaringgroup.com'

PAGES = [
  dict(
    slug='hospitality', tag='Hospitality', subject='Hospitality', scene='steps',
    title='Turning Hotel Restaurants into Neighborhood Spots',
    desc='Underwriting, branding, operations, and asset management for hotel restaurants.',
    lede='A hotel restaurant has to win over guests and make the numbers work. We take it from concept and underwriting through opening and long-term management.',
    photo='hero-shon', photo_w=1500, photo_pos='72% 22%',
    alt='Chef Shon Foster in an apron, standing on a ridge above the Coral Pink Sand Dunes near Kanab, Utah',
    lead_name='award-winning chef Shon Foster',
    lead_rest='',
    video='hospitality-loop',   # cut by video/stock/build-loop-hospitality.sh from the restaurants' own Instagram reels
    video_label='The Boise Post rooftop over downtown Boise, the Sego kitchen, cocktails at Wood.Ash.Rye and Cielito, a host greeting guests, the Cielito rooftop at night, and dinner at the table',
    credit='Footage from Cielito, The Boise Post, Sego, and Wood.Ash.Rye.',
    services_h='From Concepting to Long-Term Management',
    # Five stages, each a question the outlet has to answer (from the IntroDeck "Asset Programming" slide).
    process=[
      ('Vision and Position', 'Who are the guests, what does this outlet do for the property, and what should it earn?'),
      ('Infrastructure and Space', 'How does the space support the concept and the revenue goals for the long term?'),
      ('Brand Identity', 'What look and personality will win over locals as well as hotel guests?'),
      ('Menu and Service', 'Which recipes and service style best express the brand and make the visit worth repeating?'),
      ('Long-Term Management', 'How does the outlet keep performing, and what changes when it falls short?'),
    ],
    services=[
      ('Underwriting', 'Site fieldwork, a custom comp set, and a pro forma with a base case, an upside, and a downside we can defend.'),
      ('Branding', 'A concept built from that evidence: a brand book, menu and recipe development, and design collaboration.'),
      ('Operations', 'Pre-opening training, seasonal menus, and staff training, so the concept holds together in practice.'),
      ('Asset management', 'Performance reviews after opening, and adaptive strategies that keep each outlet on track to meet or beat its targets.'),
    ],
    how_h='Fieldwork first',
    how=[
      'Good concepts start in the field: the trade area, the competitive set, and the guests a property already has. The concept and the pro forma come out of that evidence together, so an owner underwrites a plan built on its own market.',
      'Interviews, intercept surveys, and comp visits sit under every recommendation. The people who do the fieldwork build the model and write the report.',
    ],
    case='A full-service hotel in a Mountain West master-planned community asked what its food and beverage should become. Guest research and comp fieldwork shaped the concept, operating scenarios tested it, and the ownership group got a strategy it could underwrite.',
    case_note='Full strategy report, concept through pro forma.',
    sample=('See the work for yourself.', 'We share de-identified strategy reports with owners and operators on request.', 'Sample report request'),
    outlets_h='In market',
    outlets=[
      ('Cielito', 'Scottsdale, Arizona', 'cielito'),
      ('The Boise Post', 'Boise, Idaho', 'boise-post'),
      ('Anthera', 'Springdale, Utah', 'anthera'),
      ('Añu', 'Springdale, Utah', 'anu'),
      ('Sego', 'Kanab, Utah', 'sego'),
      ('Wood.Ash.Rye', 'St. George, Utah', 'wood-ash-rye'),
    ],
  ),
  dict(
    slug='healthcare', tag='Healthcare', subject='Healthcare', scene='funnel',
    title='Showing What Works in Healthcare',
    desc='Program evaluation, stakeholder engagement, and health services research for health organizations.',
    lede='Funders want proof a program works, and staff want to know how to make it work better. The evidence for both comes from outcomes data and the people a program serves.',
    photo='hero-healthcare', alt='Patients waiting in a hospital waiting room, seen from behind',
    services_h='Evidence a board can act on',
    services=[
      ('Program evaluation', 'Whether a program works, for whom, under what conditions, and at what cost.'),
      ('Stakeholder engagement', 'Interviews and working sessions with patients, staff, and partners, so the findings reflect the people a program serves.'),
      ('Health services research', 'Studies of how care is organized, delivered, and paid for, designed around the decision a board or funder has to make.'),
    ],
    how_h='Two kinds of evidence, one analysis',
    steps=[
      ('Frame', 'Define the questions the decision actually turns on.'),
      ('Collect', 'Outcomes data shows what changed. Interviews and observation show why.'),
      ('Integrate', 'Both go into the same analysis, so the numbers and the reasons agree.'),
      ('Report', 'What is working, what is not, and what to do next, in plain language.'),
    ],
    case='A community health program needed to show funders what was working and strengthen what was not. Outcomes data, paired with in-depth participant interviews, gave the program and its funders findings they could act on.',
    case_note='Mixed-methods program evaluation.',
  ),
  dict(
    slug='community-engagement', tag='Community engagement', subject='Community engagement', scene='bowl',
    title='Bringing Communities into Decision Making',
    desc='Engagement and facilitation so infrastructure and environmental designs work for the people who live with them.',
    lede='Infrastructure lasts decades, and a comment period lasts weeks. Engaging residents, agencies, and other stakeholders early puts what they know into the design while it can still change.',
    photo='hero-community-engagement', alt='A hand on a satellite map of a Belize caye covered in sticky notes during a community workshop',
    services_h='What an engagement can include',
    services=[
      ('Listening sessions and walking interviews', 'Research happens where people are: kitchens, docks, and job sites.'),
      ('Surveys built for analysis', 'Questions designed for the decision at hand, not for box-checking.'),
      ('Facilitation', 'Working sessions between residents, engineers, and agencies.'),
      ('A record on file', 'A transparent account of what was said and what changed.'),
    ],
    how_h='What residents know',
    how=[
      'Good engagement records what people value, where the tradeoffs sit, and what they know about a place that a site visit will miss.',
      'That knowledge reaches the technical team as material engineers can work with: weighted priorities, mapped concerns, and documented local knowledge.',
    ],
    case='A coastal resilience effort needed community priorities inside the engineering process rather than appended to it. Participatory research and facilitated sessions turned what residents know into criteria the engineers could use.',
    case_note='Participatory research and facilitation.',
  ),
]

def nav(current):
    cur = ' aria-current="page"'
    items = ''.join(
        f'          <li><a href="{p["slug"]}.html"{cur if p["slug"] == current else ""}>{p["tag"]}</a></li>\n'
        for p in PAGES)
    return f'''  <nav class="site" aria-label="Site">
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-menu"><span aria-hidden="true"></span>Menu</button>
    <ul class="menu" id="site-menu">
      <li class="has-sub">
        <button class="sub-btn" type="button" aria-expanded="false" aria-controls="sub-practices">What we do</button>
        <ul class="sub" id="sub-practices">
{items}        </ul>
      </li>
      <li><a href="mailto:{MAIL}">Start a conversation</a></li>
    </ul>
  </nav>'''

SQUIG = '<svg class="squig" viewBox="0 0 200 40" fill="none" aria-hidden="true"><path class="draw" pathLength="1" d="M4 26 C24 8 44 10 60 22 S104 38 128 20 S176 6 196 18" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round"/></svg>'
SCENES = {
  'steps': '<div class="stp s1"></div><div class="stp s2"></div><div class="stp s3"></div>',
  'funnel': '<div class="fwall fl"></div><div class="fwall fr"></div><div class="shelf"></div>',
  'bowl': '<div class="bowl"></div><div class="bowl-in"></div>',
}

def panel(kind):
    return f'''    <div class="p-panel" aria-hidden="true">
      {SQUIG}
      <div class="scene v-{kind}">{SCENES[kind]}<div class="ball"><div class="ball-i"></div></div></div>
    </div>'''

def page(p):
    e = escape
    services = ''.join(f'      <li><h3>{e(h)}</h3><p>{e(t)}</p></li>\n' for h, t in p['services'])
    cls = 'services three-up' if len(p['services']) == 3 else 'services'
    if p.get('process'):
        steps_html = ''.join(f'      <li><span class="num" aria-hidden="true">{i}</span><h3>{e(h)}</h3><p>{e(q)}</p></li>\n'
                             for i, (h, q) in enumerate(p['process'], 1))
        services_block = f'''    <ol class="process">
{steps_html}    </ol>'''
    else:
        services_block = f'''    <ul class="{cls}">
{services}    </ul>'''
    if 'steps' in p:
        steps = ''.join(f'      <li><h3>{e(h)}</h3><p>{e(t)}</p></li>\n' for h, t in p['steps'])
        how = f'''  <section class="p-sec" aria-labelledby="how">
    <h2 id="how">{e(p["how_h"])}</h2>
    <ul class="services four-up">
{steps}    </ul>
  </section>'''
    else:
        paras = ''.join(f'        <p>{e(t)}</p>\n' for t in p['how'])
        how = f'''  <section class="p-sec split" aria-labelledby="how">
    <h2 id="how">{e(p["how_h"])}</h2>
    <div class="prose">
{paras}    </div>
  </section>'''
    outlets = ''
    if p.get('outlets'):
        def tile(n, c, key):
            # Logos come from the v12 home page draft (photos/concepts/logo-*.png); the name shows as text if a logo is missing.
            logo = f'photos/concepts/logo-{key}.png'
            mark = (f'<img src="{logo}" alt="{e(n)}" loading="lazy">' if os.path.exists(logo)
                    else f'<span class="name">{e(n)}</span>')
            return f'      <li><h3 class="mark">{mark}</h3><p class="label">{e(c)}</p></li>\n'
        items = ''.join(tile(*o) for o in p['outlets'])
        outlets = f'''  <section class="p-sec" aria-labelledby="market">
    <h2 id="market">{e(p["outlets_h"])}</h2>
    <ul class="outlets">
{items}    </ul>
  </section>

'''
    W = p.get('photo_w', 1920)
    vcls = ' has-video' if p.get('video') else ''
    pos = f' style="object-position:{p["photo_pos"]}"' if p.get('photo_pos') else ''
    if p.get('video'):
        v = p['video']
        media = (f'    <video class="loop" autoplay muted loop playsinline preload="metadata" poster="video/{v}-still.jpg" width="1600" height="900" aria-label="{e(p["video_label"])}">\n'
                 f'      <source src="video/{v}-960.mp4" type="video/mp4" media="(max-width: 900px)">\n'
                 f'      <source src="video/{v}.mp4" type="video/mp4">\n'
                 f'    </video>\n'
                 f'    <button class="loop-toggle" type="button" aria-pressed="false" aria-label="Pause video"></button>\n')
    else:
        media = (f'    <img src="photos/{p["photo"]}-{W}.jpg" srcset="photos/{p["photo"]}-960.jpg 960w, photos/{p["photo"]}-{W}.jpg {W}w" '
                 f'sizes="100vw" width="{W}" height="{round(W*9/16)}" alt="{e(p["alt"])}" fetchpriority="high"{pos}>\n')
    lead = (f'  <p class="lead-by">Led by {e(p["lead_name"])}{(", " + e(p["lead_rest"])) if p.get("lead_rest") else "."}</p>\n'
            if p.get('lead_name') else '')
    credit = f'  <p class="credit">{e(p["credit"])}</p>\n' if p.get('credit') else ''
    sample = ''
    if p.get('sample'):
        sh, sp, ss = p['sample']
        sample = f'''  <section class="sample" aria-labelledby="sample">
    <div>
      <h2 id="sample">{e(sh)}</h2>
      <p>{e(sp)}</p>
    </div>
    <a class="btn" href="mailto:{MAIL}?subject={ss.replace(' ', '%20')}">Request a sample report</a>
  </section>
'''
    others = ' '.join(f'<a href="{o["slug"]}.html">{o["tag"]}</a>' for o in PAGES if o['slug'] != p['slug'])
    subj = p['subject'].replace(' ', '%20')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["tag"])} | The Wayfaring Group</title>
<meta name="description" content="{e(p["desc"])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Jost:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="twg.css?v=9">
</head>
<body>
<!-- Built by build-practice-pages.py: edit the copy there, not here. -->

<header class="head">
  <a href="{HOME}" aria-label="The Wayfaring Group, home"><img class="logo" src="logo/TWG_Logo_B.svg" alt="The Wayfaring Group" width="288" height="120"></a>
{nav(p["slug"])}
</header>

<main>
  <section class="p-intro" aria-labelledby="title">
    <div class="text">
      <p class="label">{e(p["tag"])}</p>
      <h1 id="title">{e(p["title"])}</h1>
      <p class="lede">{e(p["lede"])}</p>
    </div>
  </section>
  <div class="p-photo{vcls}">
{media}  </div>
{lead}
  <section class="p-sec" aria-labelledby="services">
    <h2 id="services">{e(p["services_h"])}</h2>
{services_block}
  </section>

{outlets}{how}
{sample}
  <section class="case" aria-labelledby="case">
    <p class="label" id="case">Recent work</p>
    <div>
      <p class="body">{e(p["case"])}</p>
      <p class="note">{e(p["case_note"])}</p>
    </div>
  </section>

  <section class="p-close" aria-labelledby="close">
    <div class="close-text">
      <h2 id="close">Bring us a question.</h2>
      <p class="others"><span>Also:</span> {others}</p>
      <a class="btn" href="mailto:{MAIL}?subject={subj}">Ask about {e(p["tag"].lower())}</a>
    </div>
{panel(p["scene"])}
  </section>
</main>

<footer class="foot">
  <div>
    <a href="{HOME}" aria-label="The Wayfaring Group, home"><img class="name" src="logo/TWG_Logo_B_Compact.svg" alt="The Wayfaring Group" width="218" height="120"></a>
  </div>
  <p class="contact"><a href="mailto:{MAIL}">contact@TheWayfaringGroup.com</a><br>Salt Lake City, Utah</p>
{credit}</footer>

<script src="twg-nav.js?v=4"></script>
</body>
</html>
'''

if __name__ == '__main__':
    for p in PAGES:
        with open(f'{p["slug"]}.html', 'w') as f:
            f.write(page(p))
        print('wrote', f'{p["slug"]}.html')
