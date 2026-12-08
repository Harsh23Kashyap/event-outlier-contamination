# UI spec: training contamination and the context Poisson outlier detector

## Audience and job

Readers who know anomaly detection or point processes, including the paper's authors. The page has one job: show what the paper claimed about omission and commission outliers in event streams, what we reproduced, what happened when the training data were contaminated, and let a reader open any of the 8 replicates, compare two of them and export the readings.

## Direction

- Product: a study page and a replicate bench for one question about clean training data in event outlier detection.
- Character: steady, clinical, exact.
- World: a bedside monitor strip on chart paper. Events are ticks on a time line; the paper's two outlier kinds are a missing tick (omission) and an extra tick (commission). The page borrows the strip, the faint grid and the single ink colour, not the glow of a monitor screen.

## Type pairing

Avenir Next for headings, labels and buttons (weights 500 and 600), Palatino for running text (400, line height 1.6, measure 68ch), Menlo for every number and AUROC reading with tabular figures. System fonts only, so nothing is fetched. Scale: 14, 16, 20, 25, 32 px, all multiplied by the reader's text size.

## Palette with contrast

Light: paper #F7F5F0, raised #FFFFFF, ink #23271F, muted #545A50, grid line #858A7B (axis and borders; the grid uses it at 35% opacity), accent monitor green #27482E, contaminated tick ochre #8A5A12. Dark: paper #161A16, raised #1E231E, ink #E9ECE4, muted #B4BAAE, line #6B7468, accent #9CCBA6, ochre #E0B36A. Every text and line pair with its ratio is in palette.json; text pairs pass 4.5:1 and line pairs pass 3:1.

## Spacing

4 px base, steps 8, 16, 24, 32, 48. Sections separated by 48. Cards pad 24. Controls at least 44 px tall.

## Layout archetype

Monitor strip first screen: the question and the finding with its denominator in the left column, one saved replicate's clean and contaminated readings in the right column, the control result under the finding, and one action (open the replicate bench). Then the paper half, our half with the paired-tick chart, the replicate bench, and closed disclosures for methods, limits, evidence and sources. At 200% text everything stacks to one column.

## Signature visualisation

The paired-tick replicate strip: 8 rows, one per replicate, on a single omission AUROC axis. Each row has a green tick for the clean-trained reading and an ochre tick for the beta 0.3 reading, joined by a short hairline. It is the one measured chart, drawn only from the validated rows.

## Control states

Buttons and radio chips: rest (hairline border), hover (raised surface step, only under hover-capable pointers), focus-visible (2 px accent outline, 2 px offset), selected (accent fill, paper text), disabled (muted text, dashed border). Loading: status line with aria-busy. Error: plain sentence and a Retry button.

## Motion

One user-started walk through replicates 1 to 8, 1.2 s per step, finite, pausable, paused when the tab is hidden. Under reduced motion the Play button is hidden and the seed chips do the same job. No load animations.

## Copy tone

Plain sentences with the denominator next to every number. Headings name the setting they describe (Poisson setting, beta 0.3, clean-trained). No hype, no exclamation marks. Model-generated or scraped text: none on this page (synthetic event sequences only), so no redaction was needed.

## References used

- Unslop signs (Damir Sokolovsky, CC BY 4.0, commit 620163e): decided the quiet chrome, the single accent and the removal of tracked uppercase labels.
- Paper chart recorder strips: decided the faint grid, the tick marks and the green ink.
- The paper's own definitions (an omission is an expected event that is missing, scored over a blank interval; a commission is an event that arrived when it was not expected): decided that the chart speaks in ticks on a line rather than bars.
- Edward Tufte's slopegraph: decided the paired clean to contaminated reading per replicate on a shared axis.
