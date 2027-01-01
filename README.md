# Alvorada

[alvorada-ai.org](https://alvorada-ai.org/) · [Research archive](https://github.com/cogno-us/cognous-institutional-governance/tree/main/research)

This repository publishes the Alvorada site. GitHub Pages serves the docs directory on main. Edit the HTML and CSS directly. There is no database or automatic import of research drafts, and only the case pages have a build step.

All pages share one stylesheet, `docs/site.css`. Case pages and the case list are generated: edit `cases/*.md` or `templates/case.html`, then run `build.py`. Run `build.py` after any change: it updates the cases on the homepage, the sitemap, each page's link preview and the version in every page's style links, so that browsers load the page and its styles together.

## Design rules

See the [style guide](STYLEGUIDE.md) for the grid, type, colors, chips and page layouts.

Inter is served from `docs/inter-latin.woff2` under the SIL Open Font License (`docs/inter-LICENSE.txt`).

## History

The previous publication is preserved in [Git history](https://github.com/cogno-us/alvorada-public/tree/897b73a1cc84d2bf8236a6a8050fa4aff6937ccd). Its former routes return a link to the new homepage.
