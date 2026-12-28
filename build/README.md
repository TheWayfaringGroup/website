# How the site is built

The live site is the top level of this repository. GitHub Pages publishes the `main` branch to thewayfaringgroup.com.

These scripts make it, and this repository holds the current copy of them. Edit them here.

Older copies exist in the `claude-docs` folder of the TWG Website shared drive and in `~/twg-tools/site-repo` on Alex's computer. Both stopped on 18 December 2026 and are out of date. Do not build from either one without first bringing it up to date from this repository.

| Script | What it does |
|---|---|
| `build-practice-pages.py` | The shared page template and the original practice-page copy. |
| `build-two-door-pages.py` | The Food and Beverage, Healthcare, Environment, Publications, About and sample report pages. Change copy, reports and publications here. |
| `package-site.py` | Gives pages their live names, adds link-preview tags, canonical links and tab icons, writes `sitemap.xml`, `robots.txt` and `404.html`, and copies everything into `../site/`. |

The home page (`twg-site-v24.html`, published as `index.html`) is written by hand, and its source is kept here too. `404.html` is made from it automatically. The old `health-and-environment.html` address now points to the Healthcare and Environment pages.

## Rebuild and publish

The scripts expect a working folder that also holds the page sources, styles, photos and video (the `claude-docs` layout). Before a build, pull this repository and copy the scripts in `build/` into that folder, so the build starts from the newest copy.

For a change to wording only, edit the text in `build-two-door-pages.py` and the matching page at the top level in the same commit, so the two agree.

```bash
cd "<working folder with the claude-docs layout>"
python3 build-two-door-pages.py
python3 package-site.py
rsync -a --delete --exclude .git --exclude CNAME ../site/ ~/twg-tools/site-repo/
cd ~/twg-tools/site-repo && git add -A && git commit -m "..." && git push
```

Work on a branch and merge to `main` when the change is approved. Pushing to `main` publishes within a minute or two.

## Video loops

The pages open on still photographs, and no live page shows a video loop. The two scripts that cut the loops (`build-loop-hospitality.sh` and `build-loop-people.sh`) were removed from this folder on 28 December 2026 at Alex's request to clear out unused files. To bring them back, restore them from this repository's history: `git checkout b0bd0e5 -- build/build-loop-hospitality.sh build/build-loop-people.sh`. Source footage was never in this repository: the stock clips are listed with their licences in `video/stock/SOURCES.md` on the shared drive, and the restaurant reels belong to the restaurants.

The Netlify copy of the site is gone, so the `_redirects` file it used was removed on the same day.

## Kept off this repository

Everything here is public. Source reports, client files, the paused case-study pages and anything that could undo the sample report's de-identification stay on the shared drive.
