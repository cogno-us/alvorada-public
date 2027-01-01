# Alvorada

[Landing page](https://cogno-us.github.io/alvorada-public/) · [Research archive](https://github.com/cogno-us/cognous-institutional-governance/tree/main/research)

This repository publishes the Alvorada landing page. GitHub Pages serves the docs directory on main. Edit the HTML and CSS directly. There is no database or automatic import of research drafts, and only the case pages have a build step.

All pages share one stylesheet, `docs/site.css`. Case pages and the case list are generated: edit `cases/*.md` or `templates/case.html`, then run `build.py`.

## Type rules

Everything is set in Inter, in two weights. Do not add a size, a weight, italics or capitals for style.

| Style | Size / line height | Weight | Used for |
| --- | --- | --- | --- |
| Title | 32 / 40 (26 / 32 on phones) | 600 | The page name, once per page |
| Group heading | 26 / 34 (20 / 28 on phones) | 600 | The four questions in the Framework Index; main headings on The Argument and Research, which have three levels |
| Introduction | 20 / 30 | 400 | One statement under the title |
| Section heading | 20 / 28 | 600 | Each part of a page |
| Item heading | 15 / 24 | 600 | Names, questions, table rows, definitions |
| Text | 15 / 24 | 400 | All reading and menus; lines stop at 640 px |
| Note | 13 / 20 | 400, gray | Dates, sources, counts, labels |

Search boxes use 16 px so that phones do not zoom in. Blue and underlined means a link. Ochre marks the current menu item. A black line starts a part of a page and a light line separates items.

Only the four questions in the Framework Index fold. Everything else is open.

Inter is served from `docs/inter-latin.woff2` under the SIL Open Font License (`docs/inter-LICENSE.txt`).

## History

The previous publication is preserved in [Git history](https://github.com/cogno-us/alvorada-public/tree/897b73a1cc84d2bf8236a6a8050fa4aff6937ccd). Its former routes return a link to the new homepage.
