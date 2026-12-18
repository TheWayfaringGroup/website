# How the site is built

The live site is the top level of this repository. GitHub Pages publishes the `main` branch to thewayfaringgroup.com.

These scripts make it. They run in the `claude-docs` folder of the TWG Website shared drive, where the source pages, photos, video footage and the de-identified sample report live. This folder is a copy kept with the site, refreshed on every build.

| Script | What it does |
|---|---|
| `build-practice-pages.py` | The shared page template and the original practice-page copy. |
| `build-two-door-pages.py` | The Food and Beverage, Healthcare, Environment, Publications, About and sample report pages. Change copy, reports and publications here. |
| `package-site.py` | Gives pages their live names, adds link-preview tags, canonical links and tab icons, writes `sitemap.xml`, `robots.txt` and `404.html`, and copies everything into `../site/`. |
| `build-loop-hospitality.sh` | The Food and Beverage video loop, cut from the restaurants' own reels. |
| `build-loop-people.sh` | The Health and Environment video loop, cut from licensed stock clips. |

The home page (`twg-site-v24.html`, published as `index.html`) is written by hand, and its source is kept here too. `404.html` is made from it automatically. The old `health-and-environment.html` address now points to the Healthcare and Environment pages.

## Rebuild and publish

```bash
cd "<shared drive>/The Wayfaring Group/TWG Website/claude-docs"
python3 build-two-door-pages.py
python3 package-site.py
rsync -a --delete --exclude .git --exclude CNAME ../site/ ~/twg-tools/site-repo/
cd ~/twg-tools/site-repo && git add -A && git commit -m "..." && git push
```

Work on a branch and merge to `main` when the change is approved. Pushing to `main` publishes within a minute or two.

## Video loops

The loop scripts write master files next to their sources in `video/stock/`. The web files in `video/` (`*-loop.mp4`, `*-loop-960.mp4` for phones, `*-loop-still.jpg` posters) are encoded from those masters. Source footage is not in this repository: the stock clips are listed with their licences in `video/stock/SOURCES.md` on the shared drive, and the restaurant reels belong to the restaurants.

## Kept off this repository

Everything here is public. Source reports, client files, the paused case-study pages and anything that could undo the sample report's de-identification stay on the shared drive.
