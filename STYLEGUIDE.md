# Alvorada style guide

How alvorada-ai.org looks and why. The pictures are drawn with the site's own stylesheet, [`docs/site.css`](docs/site.css).

**Contents:** [Principles](#principles) · [Grid](#grid) · [Type](#type) · [Color](#color) · [Chips](#chips) · [Links and controls](#links-and-controls) · [Lines and space](#lines-and-space) · [Building blocks](#building-blocks) · [Page types](#page-types) · [Small screens](#small-screens) · [Accessibility](#accessibility) · [Making a change](#making-a-change)

## Principles

1. **One grid.** Everything on every page starts on the same few vertical lines.
2. **Size and weight show importance.** Nothing else does: no italics, no capitals for style, no decoration.
3. **Color has one job.** It names a layer of the framework.
4. **Show, don't hide.** Only the four questions in the Framework Index fold. Everything else is open.
5. **Space and lines separate things.** No boxes, shadows, gradients or rounded corners.

## Grid

![The twelve columns and what goes in each zone](styleguide/grid.png)

- Twelve equal columns with 24 px between them, at most 1,160 px wide, with 20 px margins.
- **Columns 1–3:** headings. **Columns 4–9:** reading text. **Columns 10–12:** notes.
- Text is set flush left and ragged right.
- Lists of concepts and cases may use all twelve columns, but their own columns start on the same lines.
- Leave a zone empty rather than stretch something to fill it.

## Type

![Every text style at its real size](styleguide/type.png)

One typeface, Inter, served from the site itself.

| Style | Size / line height | On phones | Weight | Used for |
| --- | --- | --- | --- | --- |
| Title | 40 / 44 | 30 / 34 | 600 | The page name, once per page |
| Group heading | 26 / 32 | 22 / 28 | 600 | The four questions in the Framework Index; main headings on The Argument and Research |
| Introduction | 20 / 28 | same | 400 | One statement under the title |
| Section heading | 20 / 24 | same | 600 | Each part of a page, each question, each case |
| Item heading | 15 / 24 | same | 600 | Names, table rows, definitions |
| Text | 15 / 24 | same | 400 | All reading, and the menu |
| Note | 13 / 20 | same | 400, gray | Dates, sources, counts, column headings |
| Chip | 13 / 18 | same | 500 | Categories only |

- Sizes are in pixels. Nothing is smaller than 13 px.
- Search boxes use 16 px, because phones zoom in on anything smaller.
- Write headings and labels in sentence case. Named concepts such as Authority Drift keep their capitals.
- Semibold inside a paragraph is for a term being defined or the one sentence a reader must not miss.

## Color

![The four layer colors and the four neutrals](styleguide/color.png)

| Layer | Question | Color | Text on it | Contrast |
| --- | --- | --- | --- | --- |
| Descriptive | What happened? | Blue `#2f5d9c` | White | 6.6:1 |
| Explanatory | Why did it happen? | Yellow `#e3b341` | Black | 9.7:1 |
| Normative | What should people be able to expect? | Red `#b8453a` | White | 5.3:1 |
| Prescriptive | What can we do? | Green `#2f6e59` | White | 6.0:1 |

| Neutral | Value | Used for |
| --- | --- | --- |
| Ink | `#0f1113` | Text, links, main lines |
| Gray | `#5b5e63` | Notes |
| Rule | `#cdc9bd` | Light lines |
| Paper | `#f3f1ec` | Background |

- A layer color appears only on that layer's chip and on the 6 px bar above its question.
- Always show the layer's name with its color. Some readers can't tell the colors apart.
- Never use red for errors or green for success.
- One exception: the outline around a control selected by keyboard is blue.

## Chips

![Layer, rating and case chips](styleguide/chips.png)

A chip names a category. It is never a button for doing something, and never a decoration.

| Kind | Width | Text | Look |
| --- | --- | --- | --- |
| Layer | 100 px | Centered | The layer's color |
| Evidence rating | 100 px | Left | Strong is black, Moderate gray, Emerging outlined, Open dashed, Principle light |
| Case fact | 184 px | Left, with any count at the right edge | Outlined; black when selected |

- Chips of one kind are always the same width, so they line up in columns. Long names wrap inside the chip.
- Selecting a case chip filters the case list. Selecting it again clears the filter.
- On concept pages, and above the four questions, a layer chip links to that layer in the Framework Index.

## Links and controls

![Forward, back and up carets](styleguide/carets.png)

- **Links** are black and underlined. The line thickens under the pointer. If something is not underlined, it is not a link; the menu, the logo and chips are the exceptions.
- **A concept name is underlined only when it has a full discussion.**
- **Carets** show direction, never decoration. A forward caret follows the words, a back caret comes before them, and an up caret returns to a list on the same page. They are drawn by the classes `next`, `prev` and `up`, 7 × 11 px with a 2 px line, and the underline stops at the words. Don't type arrows.
- **Links to other sites** have no mark. Name the source in the link.
- **The current menu item** has a thicker underline.
- **Buttons** that act on the page, such as "Open all four", look like links.
- **Search boxes** are white with a thin black border, 44 px tall, with a label above.

## Lines and space

| Line | Means |
| --- | --- |
| 1 px, black | A part of the page starts here |
| 1 px, light | The next item or section starts here |
| 6 px, layer color | One of the four questions starts here |

| Space | Between |
| --- | --- |
| 72 px | Parts of an overview page (48 on phones) |
| 48 px | Sections of an article |
| 12 px | Paragraphs |
| 6 px | Chips |

## Building blocks

**Title block.** The title spans the page. The chip and position sit on the left, and the introduction starts on the text line.

![Title block](styleguide/title-block.png)

**Four questions.** Always in this order, always with their colors.

![Four questions](styleguide/four-questions.png)

**Framework Index row.** The question, then the layer's name at the same size in gray, then the count as a note. The chip on the right belongs to the second question, not to the concept.

![Framework Index](styleguide/index-rows.png)

**Case entry.** What it is on the left, what happened in the middle, topics on the right.

![Case entry](styleguide/case-entry.png)

## Page types

| Page | Left | Middle | Right |
| --- | --- | --- | --- |
| Home, The Framework | Headings | Text and lists | Lists may continue |
| Concept | Section headings | The discussion, research background and references | Related concepts, related case, next concept |
| Case | Section headings | The account, references and revision history | Case information |
| The Argument | The claim | One or two sentences | The rating, linked to its evidence |
| Research | The claim and its rating | The evidence | Related concepts, cases and references |
| Framework Index | Concept | What to do | Second question and its layer |
| Cases | Title, date, type and sector | Summary | Topics |

**Names.** Write each concept exactly as its page title does, such as Authority Drift and Delegation Slope. End browser titles with "| Alvorada".

**Footer.** Every page states that AI is used throughout the site and gives the contact address.

**Menu.** A section joins the menu when it has something to read. Articles and Tools are ready but stay out of the menu and search results until then.

On a concept page, the statement of limits under "Research foundations" stays first and visible. It tells readers how firm the claim is.

## Small screens

- Below 960 px, everything becomes one column in reading order, and notes follow the text.
- Below 600 px, titles shrink and case chips sit in two equal columns.
- All menu links are always visible. There is no menu button.
- Nothing scrolls sideways, down to 320 px.

## Accessibility

The target is WCAG 2.2 AA. The site has not yet been tested with a screen reader, so don't describe it as accessible until it has.

- Text has a contrast of at least 4.5:1.
- Every page with content has one title, a "Skip to content" link and a visible outline on the selected control.
- Headings go in order. Choose the level by structure, not by size.
- Menu links, buttons and search boxes are at least 44 px tall.
- Pages can be read without JavaScript. Only search and filters need it.

## Making a change

1. Use an existing style. If none fits, change this guide first.
2. Edit [`docs/site.css`](docs/site.css). Don't add styles to single pages.
3. Run `python3 build.py`. It rebuilds the case pages and makes sure browsers load the new styles.
4. Check at 320, 390, 768 and 1280 px.
5. If the look changed, run `python3 styleguide/render.py` to redraw the pictures here, and update the numbers.

Merging to `main` publishes the site.
