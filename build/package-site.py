"""Package the two-door site for launch (Dec 2026).

Run after build-two-door-pages.py:  python3 package-site.py
Writes ../site/, the folder published to GitHub Pages (see build-README.md).
Pages get clean names; cache-busting ?v= numbers are dropped; the page-turn
library is served from js/ instead of a public CDN.
"""
import datetime, glob, os, re, shutil

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(SRC, '..', 'site')
PAGEFLIP = os.path.join(SRC, 'vendor', 'page-flip.browser.js')   # page-flip 2.0.7, MIT

PAGES = {                      # source file -> live file
    'twg-site-v24.html': 'index.html',
    'two-food-and-beverage.html': 'food-and-beverage.html',
    'two-healthcare.html': 'healthcare.html',
    'two-environment.html': 'environment.html',
    # Dec 24 2026, Alex: publications page and its links removed (page source still built in build-two-door-pages.py, not packaged).
    'two-about.html': 'about.html',
    'two-sample-report.html': 'sample-report.html',
}
FILES = ['twg.css', 'twg-nav.js', 'fonts/TWGBodoni-Medium.ttf',
         'logo/TWG_Logo_B.svg', 'logo/TWG_Logo_B_White.svg', 'logo/TWG_Logo_B_Compact.svg', 'logo/TWG_Logo_400.png']
DIRS = ['sample-report', 'og']

# N4 report pages (two-report-<slug>.html, built only for finished reports) go live as report-<slug>.html.
for f in sorted(glob.glob(os.path.join(SRC, 'two-report-*.html'))):
    PAGES[os.path.basename(f)] = os.path.basename(f)[4:]
SITE = 'https://thewayfaringgroup.com/'
# Dec 27 2026: Alex saw old video frames in text-message link previews. New share images, with new names so apps fetch them fresh:
# the yellow header with the logo for home and About, each field page's hero photo, and page 1 of each report.
OG_IMAGE = {'index.html': 'home-v2.jpg', 'about.html': 'home-v2.jpg', 'food-and-beverage.html': 'food-and-beverage-v3.jpg',
            'healthcare.html': 'healthcare-v2.jpg', 'environment.html': 'environment-v2.jpg',
            'publications.html': 'home-v2.jpg', 'sample-report.html': 'sample-report-v3.jpg'}
for _f in glob.glob(os.path.join(SRC, 'two-report-*.html')):
    _dst = os.path.basename(_f)[4:]
    OG_IMAGE[_dst] = _dst.replace('.html', '.jpg')
# Dec 27 2026, evening: new Rooftop title on page 1, so a new image name for link previews.
OG_IMAGE['report-rooftop-strategy.html'] = 'report-rooftop-strategy-v2.jpg'
OG_IMAGE['report-pandemic-prevention.html'] = 'report-pandemic-prevention-v2.jpg'
# Footer columns (Dec 17 2026): each practice with its samples underneath, then About us and Contact us.
# Three fields (Dec 18 2026): Healthcare links its publications, Environment its reports, About the full publications list.
HCP = open(os.path.join(SRC, 'two-healthcare.html'), encoding='utf-8').read()
ENV = open(os.path.join(SRC, 'two-environment.html'), encoding='utf-8').read()
HC_SAMPLES = ('pubs', 'Publications') if 'id="pubs"' in HCP else ('shelf', 'Reports') if 'id="shelf"' in HCP else ('case', 'Recent work')
ENV_SAMPLES = ('shelf', 'Reports') if 'id="shelf"' in ENV else ('case', 'Recent work')
assert f'id="{HC_SAMPLES[0]}"' in HCP and f'id="{ENV_SAMPLES[0]}"' in ENV, 'footer: field samples'
# Dec 18 2026 (Alex): under each field, the kinds of case studies, from each field page's "What we do".
# Dec 25 2026, on Alex's ask: Healthcare and Environment list their reports.
# Dec 22 2026: Alex said to fix these before going live, so each points at its field page's What we do section until case-studies.html exists.
FOOT_NAV = """  <nav class="foot-nav" aria-label="Footer">
    <div class="foot-col">
      <p class="foot-head"><a href="two-food-and-beverage.html">Food and Beverage</a></p>
      <p><a href="food-and-beverage.html#market-strategy">Market strategy and underwriting</a></p>
      <p><a href="food-and-beverage.html#concept">Concept and opening</a></p>
      <p><a href="food-and-beverage.html#asset-management">F&amp;B asset management</a></p>
    </div>
    <div class="foot-col">
      <p class="foot-head"><a href="two-healthcare.html">Healthcare</a></p>
      <p><a href="two-report-food-rx.html">Food Prescription Program Evaluation</a></p>
      <p><a href="two-report-ed-communication.html">Communication and Patient Satisfaction in the ED</a></p>
      <p><a href="two-report-ed-interpretation.html">Language Interpretation and Patient Satisfaction in the ED</a></p>
      <p><a href="two-report-pandemic-prevention.html">Human Behavior and Pandemic Prevention</a></p>
    </div>
    <div class="foot-col">
      <p class="foot-head"><a href="two-environment.html">Environment</a></p>
      <p><a href="two-report-belize-nbs.html">What Is a Nature-Based Solution in Belize?</a></p>
      <p><a href="two-report-kane-county.html">Branding a Gateway Town</a></p>
      <p><a href="two-report-st-thomas-visions.html">Visions of the Future in St. Thomas</a></p>
    </div>
    <div class="foot-col">
      <p class="foot-head"><a href="two-about.html">About us</a></p>
    </div>
  </nav>"""
ICONS = ['favicon.svg', 'favicon.ico', 'apple-touch-icon.png']   # from TWG_Mark.svg (Dec 2026)

def head_tags(html, dst):
    """Canonical address, link-preview card (Open Graph and Twitter) and tab icons, built from the page's own title and description."""
    title = re.search(r'<title>(.*?)</title>', html, re.S).group(1)
    desc = re.search(r'<meta name="description" content="([^"]*)">', html).group(1)
    url = SITE if dst == 'index.html' else SITE + dst
    tags = '\n'.join([
        f'<link rel="canonical" href="{url}">',
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="icon" href="/favicon.ico" sizes="32x32">',
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="The Wayfaring Group">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{desc}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{SITE}og/{OG_IMAGE.get(dst, "home-v2.jpg")}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
    ])
    if dst == 'index.html':
        # Structured data (Dec 17 2026): tells search engines the firm's name, logo, email and city. Nothing here shows on the page.
        # Add the LinkedIn company page URL to sameAs once it exists. No phone or street address: the site shows neither.
        tags += '\n' + '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"ProfessionalService","name":"The Wayfaring Group","url":"https://thewayfaringgroup.com/",
"logo":"https://thewayfaringgroup.com/logo/TWG_Logo_400.png","image":"https://thewayfaringgroup.com/og/home-v2.jpg",
"description":"Research and strategy for better decisions in food and beverage, health, and the environment.",
"email":"contact@thewayfaringgroup.com",
"address":{"@type":"PostalAddress","addressLocality":"Salt Lake City","addressRegion":"UT","addressCountry":"US"},
"sameAs":[]}
</script>'''
    html, n = re.subn(r'(<meta name="description" content="[^"]*">)', lambda m: m.group(1) + '\n' + tags, html, count=1)
    assert n == 1, dst
    return html

if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)

used = set()
for src, dst in PAGES.items():
    html = open(os.path.join(SRC, src), encoding='utf-8').read()
    html = re.sub(r'\?v=\d+', '', html)
    # Footer (Dec 2026): a short site map beside the contact lines, and a copyright line.
    html, n = re.subn(r'\n  <p class="contact">(.*?)</p>', lambda m: '\n' + FOOT_NAV + '\n  <div class="foot-col contact">\n    <p class="foot-head">Contact us</p>\n    <p>'
                      + m.group(1) + '</p>\n  </div>', html, count=1, flags=re.S)
    assert n == 1, ('footer', dst)
    html = html.replace('</footer>', f'  <p class="copy">&copy; {datetime.date.today().year} The Wayfaring Group</p>\n</footer>', 1)
    for a, b in PAGES.items():
        html = re.sub(r'(["\'/])' + re.escape(a) + r'(?=["#\'])', lambda m: m.group(1) + b, html)
    html = html.replace('https://cdn.jsdelivr.net/npm/page-flip@2.0.7/dist/js/page-flip.browser.js',
                        'js/page-flip.browser.js')
    left = [a for a in PAGES if a in html]
    assert not left, (dst, left)
    html = html.replace('href="index.html"', 'href="/"')
    html = head_tags(html, dst)
    used.update(re.findall(r'(?:src|href|poster)="((?:video|photos|reports)/[^"]+)"', html))
    open(os.path.join(OUT, dst), 'w', encoding='utf-8').write(html)

for f in FILES + sorted(used):
    os.makedirs(os.path.dirname(os.path.join(OUT, f)) or OUT, exist_ok=True)
    shutil.copy2(os.path.join(SRC, f), os.path.join(OUT, f))
for f in ICONS:
    shutil.copy2(os.path.join(SRC, f), os.path.join(OUT, f))
for d in DIRS:
    shutil.copytree(os.path.join(SRC, d), os.path.join(OUT, d))
os.makedirs(os.path.join(OUT, 'js'))
shutil.copy2(PAGEFLIP, os.path.join(OUT, 'js', 'page-flip.browser.js'))

# Netlify: send unknown addresses home rather than to a bare 404.
open(os.path.join(OUT, '_redirects'), 'w').write('https://thewayfaringgroup.netlify.app/*  https://thewayfaringgroup.com/:splat  301!\n/*  /index.html  404\n')
# GitHub Pages: the custom domain, no Jekyll processing, and a 404 page that shows the home page.
open(os.path.join(OUT, 'CNAME'), 'w').write('thewayfaringgroup.com\n')
open(os.path.join(OUT, '.nojekyll'), 'w').write('')
# Search Console: verified as a Domain property by the business Google account through DNS. No file needed.
# The build itself, kept with the site (Dec 2026). Everything here is public: no source reports or client files.
BUILD = {'twg-site-v24.html': 'twg-site-v24.html', 'build-practice-pages.py': 'build-practice-pages.py', 'build-two-door-pages.py': 'build-two-door-pages.py',
         'package-site.py': 'package-site.py', 'build-README.md': 'README.md',
         'video/stock/build-loop-hospitality.sh': 'build-loop-hospitality.sh', 'video/stock/build-loop-people.sh': 'build-loop-people.sh'}
os.makedirs(os.path.join(OUT, 'build'))
for a, b in BUILD.items():
    shutil.copy2(os.path.join(SRC, a), os.path.join(OUT, 'build', b))

# Search engines: a page list and a robots file that points to it.
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{SITE if d == "index.html" else SITE + d}</loc></url>\n' for d in PAGES.values()) + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
# The old Health and Environment address (Dec 18 2026): a short page pointing to the two pages that replaced it. Not in the sitemap.
open(os.path.join(OUT, 'health-and-environment.html'), 'w', encoding='utf-8').write('''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Healthcare and Environment | The Wayfaring Group</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="twg.css">
</head>
<body>
<main class="p-intro"><div class="text">
  <p class="label">This page has moved</p>
  <h1>Healthcare and Environment now have their own pages</h1>
  <p class="lede"><a href="healthcare.html">Healthcare</a> &middot; <a href="environment.html">Environment</a> &middot; <a href="/">Home</a></p>
</div></main>
</body>
</html>
''')
home = open(os.path.join(OUT, 'index.html'), encoding='utf-8').read()
open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(home.replace('<head>', '<head>\n<base href="/">', 1))
print('packaged', len(PAGES), 'pages and', len(FILES) + len(used), 'files into', os.path.normpath(OUT))
