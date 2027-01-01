# Alvorada

[Landing page](https://cogno-us.github.io/alvorada-public/) · [Research archive](https://github.com/cogno-us/cognous-institutional-governance/tree/main/research)

This repository publishes the Alvorada landing page. GitHub Pages serves the docs directory on main. Edit the HTML and CSS directly. There is no database or automatic import of research drafts, and only the case pages have a build step.

All pages share one stylesheet, `docs/site.css`. Case pages and the case list are generated: edit `cases/*.md` or `templates/case.html`, then run `build.py`. Also run `build.py` after any change to `site.css` or `registry.js`: it updates the version in every page's links, so that browsers load the page and its styles together.

## Design rules

**Grid.** Every page uses the same twelve columns. Headings sit in columns 1–3, reading text in 4–9 and notes in 10–12. Below 960 px everything becomes one column. Text is set flush left. Use white space and lines to separate things, not boxes or shadows: a black line starts a part and a light line separates items.

**Type.** Inter, flush left. Do not add a size, italics or capitals for style.

| Style | Size / line height | Weight | Used for |
| --- | --- | --- | --- |
| Title | 40 / 44 (30 / 34 on phones) | 600 | The page name, once per page |
| Group heading | 26 / 32 (22 / 28 on phones) | 600 | The four questions in the Framework Index; main headings on The Argument and Research |
| Introduction | 20 / 28 | 400 | One statement under the title |
| Section heading | 20 / 24 | 600 | Each part of a page, each question, each case |
| Item heading | 15 / 24 | 600 | Names, table rows, definitions |
| Text | 15 / 24 | 400 | All reading and menus |
| Note | 13 / 20 | 400, gray | Dates, sources, counts |
| Chip | 13 / 18 | 500 | Categories only |

Search boxes use 16 px so that phones do not zoom in.

**Color.** Color always means a layer of the framework, and always comes with the layer's name. Everything else is black, gray or paper. Underlined means a link.

| Layer | Color |
| --- | --- |
| Descriptive | Blue `#2f5d9c` |
| Explanatory | Yellow `#e3b341`, with black text |
| Normative | Red `#b8453a` |
| Prescriptive | Green `#2f6e59` |

**Chips.** A chip names a category. Layer and rating chips are 100 px wide and case chips 184 px, so they line up in columns. Colored chips are layers. Black, gray and light chips rate evidence on the Research page. Outlined chips are case facts, and selecting one filters the cases.

Only the four questions in the Framework Index fold. Everything else is open.

Inter is served from `docs/inter-latin.woff2` under the SIL Open Font License (`docs/inter-LICENSE.txt`).

## History

The previous publication is preserved in [Git history](https://github.com/cogno-us/alvorada-public/tree/897b73a1cc84d2bf8236a6a8050fa4aff6937ccd). Its former routes return a link to the new homepage.
