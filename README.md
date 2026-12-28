# AI Workflow Lab

Practical AI workflows for small businesses and creators in the US — original guides, tested prompts and a daily AI news digest with linked sources.

Live site: https://ai-workflow-lab-smoky.vercel.app/

## What's here
- Static site (HTML/CSS, no framework): home, 10 original articles in `articles/`, Daily AI News (`news.html` + `news.json`), About / Contact / Privacy / Terms, `sitemap.xml`, `robots.txt`, OG image.
- `build_site.py` regenerates every page. Edit the article/news data inside it, then run:

```bash
python3 build_site.py
```

Requires Python 3 + Pillow (`pip install pillow`) for the OG image.

## Deploy (Vercel, free Hobby)
1. Import this repository in Vercel (Add New → Project → Import Git Repository).
2. Framework preset: **Other**. No build command, no output directory (root is the site).
3. Deploy. Every push to `main` redeploys automatically.

If the production domain changes, update `SITE` at the top of `build_site.py`, rebuild and push (canonical/sitemap/robots depend on it).

## Ads
Ad slots are marked in the HTML with `<!-- AdSense slot: ... -->` comments and an "Advertisement" placeholder box. No publisher ID is included. After AdSense approval, paste the real unit code into those slots and add the `ads.txt` line AdSense provides.

## Daily update
One new guide + one original news digest (summaries written from scratch, sources linked — never copied) per day, via `build_site.py`, then commit + push.
