# Alvorada

[Public edition](https://cogno-us.github.io/alvorada-public/) · [Research and evidence](https://github.com/cogno-us/cognous-institutional-governance)

A curated publication on the governance of AI-dependent institutions by André de Lima. The working research repository remains separate. Nothing is synchronized automatically from it.

## Publishing

GitHub Pages serves the checked-in `docs/` directory on `main`. The site has no runtime dependencies or remote fonts. Use Python 3.10 or newer to regenerate.

1. Edit the essay or case files in `content/`. Preserve stable slugs. Each block starts with four pipe-separated fields and blocks are separated by a line of three hyphens. The renderer supports plain paragraphs and second-level essay headings.
2. For concept, bibliography, case reference and hypothesis changes, update the curated snapshot in `content/research.json`. Its first edition draws on [research revision 96953b3](https://github.com/cogno-us/cognous-institutional-governance/tree/96953b3c6f1259e031ec190cecc38a12169c38fc/research). Review sources and evidence limits before inclusion. For new concepts, add the corresponding practice question to the builder.
3. Run `python3 build.py` then `python3 check.py`. The shared stylesheet and interactive behavior live in `docs/style.css` and `docs/app.js` and are edited directly. Run `node --check docs/app.js` after script edits.
4. Preview with `python3 -m http.server --directory docs`. Check the homepage, search, filters and both exercises. Commit source and generated pages together. Remove obsolete output explicitly when retiring a page.
5. Merge only publication-ready material. The repository and commit history are public.

The tools illustrate proposed methods. They collect no input on a server. Please use the research repository’s public issues for corrections and omit confidential or personal records.
