# Election atlas

An interactive, one-page PDF with **Government**, **Governor**, **State Senate**,
**State House**, and **U.S. Senate** tabs. Select any state to open its card and
keep that state selected while switching views.

The interactive PDF is **4.43 MB**, reduced from 23.72 MB by removing duplicate
embedded fonts and PDF objects. Vector artwork and native controls are preserved.

**[Download the interactive PDF](election-atlas.pdf?raw=1)** ·
**[Download the Overleaf source ZIP](election-atlas-source.zip?raw=1)** ·
[Overleaf project](https://www.overleaf.com/project/6b09ea329a7b04b9ca7be109)

Download the PDF and open it in **desktop Chrome** for interaction. GitHub's
preview and Overleaf's preview display the page but do not support its native
view-switching controls. Do not use Print to PDF or flatten the file.
Use Clear selection or the close button to dismiss a card; Escape does not
trigger these PDF controls in Chrome.

![Government tab overview](preview.png)

## Source and build

The LaTeX entry point is [`senate-map-latex.tex`](senate-map-latex.tex). Its name
comes from the original Senate figure; it now builds all five views on one page.
All required code, data, and vector artwork are included. Python and a network
connection are not needed to compile the supplied LaTeX source. The optional
compression step below uses Python and pypdf.

For Overleaf, import `election-atlas-source.zip`, select `senate-map-latex.tex`
as the main document, and use **pdfLaTeX**. The ZIP is the exact source package
used for the verified Overleaf build.

For a local build, install TeX Live or MiKTeX with `geometry`, `graphicx`,
`xcolor`, `eso-pic`, `lmodern`, and `hyperref`, then run from this directory:

```sh
mkdir -p build
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=election-atlas senate-map-latex.tex
```

The new PDF is `build/election-atlas.pdf`. To reproduce the smaller download,
run the lossless deduplication step after compiling:

```sh
python -m pip install -r requirements-compression.txt
python compress_pdf.py build/election-atlas.pdf election-atlas.pdf
```

The checked-in `election-atlas.pdf` is the optimized copy of the verified Overleaf
download. Overleaf's direct PDF download may be larger; the source ZIP remains
the original LaTeX package. Compression removes repeated font and resource
objects without rasterizing, flattening, or changing the artwork. Build metadata
and compression may differ between TeX engines.

| File | Purpose |
| --- | --- |
| `senate-map-latex.tex` | Page layout and LaTeX entry point |
| `government-interactive.tex` | Five tabs, state selection, result cards, and source-link controls |
| `pdf-native-controls.tex`, `pdf-state-navigation.tex` | Native PDF form and navigation helpers |
| `government-bases.pdf`, `government-cards.pdf` | Vector map and result-card artwork used during compilation |
| `atlas-data.json` | Display data and underlying election records |
| `research-government.json`, `research-override-rules.json` | Sourced government-control and override-rule research |
| `election-atlas.pdf` | Finished one-page interactive document |
| `compress_pdf.py`, `requirements-compression.txt` | Reproducible lossless PDF compression |
| `validation-summary.json`, `SHA256SUMS` | Verification summary and published artifact checksums |

## Verification

The optimized PDF was checked for one page, all 250 state/view
combinations, all 25 ordered tab transitions, all 50 state and abbreviation
selections, eight Northeast callouts, source links, and Clear/Close controls.
The native PDFium checks exercised 599 event sequences and compared all 255
embedded artwork appearances with the source assets. All 240,928 checks passed.
All 42 captured desktop and narrow-width images are pixel-identical to the
original Overleaf download.
Desktop and narrow-width renders were inspected. PDF pages have a fixed layout;
small screens require zooming and mobile form support varies.

Verify the published PDF and source archive on macOS with:

```sh
shasum -a 256 -c SHA256SUMS
```

## Views

- Government: projected 2027 trifectas, divided government, and nonpartisan
  government. Hatching means the same party or documented alignment reaches
  both chambers' ordinary-bill veto override thresholds.
- Governor: every incoming or continuing 2027 governor, with solid party fills.
  Cards retain the 2026 election candidates, vote counts, and winning margins;
  states without a 2026 governor election show the continuing governor.
- State Senate: projected chamber control and that chamber's override threshold.
- State House: projected House or Assembly control and its override threshold.
- U.S. Senate: 2026 election results, including special elections. Hatching means
  a partisan flip; gray means no election. Cards retain the existing candidates,
  vote counts, margins, and source qualifications.

State-government cards focus the selected Senate or House row. Clicking a
Governor, State Senate, or State House row also switches to that view.

## Data and rules

The state-government national baseline is MultiState's November 20, 2026
projection, with later coalition reports retained in the source records.
Research was checked November 27, 2026. Cards distinguish snapshots and checks;
the data are not presented as uniformly certified results.

Ordinary in-session full-bill veto thresholds assume all authorized seats filled,
all members present and voting, and unity within the counted governing bloc.
Special appropriation, emergency, revenue, and post-adjournment procedures are
not generalized to ordinary bills. Exact constitutional denominators and
qualifications remain in `research-override-rules.json`.

Alaska uses a joint 40-of-60 vote. Its bipartisan governing coalitions have
11 Senate and 25 House members; neither chamber alone has an override quota.
Nebraska has one formally nonpartisan chamber and no State House. Its 30
Republican-affiliated senators numerically meet the 30-vote rule; affiliation
alone is not treated as a documented governing bloc. Vermont's Democratic and
Progressive counts remain separate, with their documented alignment used for
the threshold comparison.

`atlas-data.json` contains the display model, all underlying government records,
and the existing Governor and U.S. Senate election records. Sources in each card
link to relevant data or the state's ordinary-bill override rule.
