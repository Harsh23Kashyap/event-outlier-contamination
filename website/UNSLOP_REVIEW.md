# Unslop review

Sign list: unslop by Damir Sokolovsky, CC BY 4.0, commit 620163e (references/signs.md). Screenshots looked at: qa/screenshots/desktop-home.png from the first QA run, and the top and middle of qa/screenshots/phone-text-250.png from the second run (3 images in all).

## Direction

- Product: a study page and a replicate bench for one question about clean training data in event outlier detection.
- Character: steady, clinical, exact.
- World: a monitor strip on chart paper; events are ticks on a line.

## Signs found and fixed

- Equal cards side by side, 3 then 1 orphan (Components): the four extension result cards now sit in a 2 by 2 grid at desktop width and one column when narrow.
- One chart that dominated the page (Components, balance): the paired-tick chart rendered at full column width with 20 px labels; it is now capped at 46rem so its labels match body text.
- Saved example strip too small to read (Visuals): the single-replicate strip now uses its own narrower drawing, so its labels and ticks read at the card's size.
- Mixed type in the evidence table (Type): method names were set in the mono face; labels now use the heading face and only readings stay mono with tabular figures.
- Automatic hyphenation broke words in running text ("ar-rived", "low-er"): turned off for paragraphs, list items and table cells.
- The load status line sat in body size above the title: now small, muted heading face.

## Signs checked and absent

No gradients, glows, gradient text, blobs or glass cards. One accent (monitor green) used on the primary action, the selected chips and the clean ticks; ochre marks only the contaminated reading. Heading weights 500 and 600, sentence case, no tracked uppercase labels. No emoji or icons. No hype words, exclamation marks or badges. No load animation; the only motion is the user-started replicate walk, hidden under reduced motion.

## Left as is

- Number formats: the paper-facing claims keep the paper's three-place style (.706), the bench shows four places (0.8007) so a reader can see changes near 0.001. Both use tabular mono figures.
- The 8 seed chips wrap to two rows at desktop width beside the other controls; at 200% and 250% text they wrap further without overflow (QA checked).

## QA

First run: 38 of 40 checks passed; Lighthouse failed on layout shift (CLS 0.22 mobile, 0.14 desktop) because the whole app was hidden until data loaded. Fix: the static copy renders at once and the chart, strip and tables reserve their space. Second run after the fixes above: 40 of 40 passed. Third run after the status line change: 40 of 40 passed.
