# The palette

The colours Gunnar's sites and apps share: [hilling.it](https://github.com/guhilling/hilling-it-website)
and [TaskFest](https://github.com/guhilling/ai-assisted-todolist), on the web and in the apps.
They come from the hilling.it logo.

The rules (Gunnar, 2026-11-02, 2026-11-07 and 2026-12-10):
- Use these colours. A new one is added here, and only after asking Gunnar.
- Every logo but the sites' own keeps its own colours.
- The greys are plain greys, without a tint. Black replaced near-black, and charcoal dark-grey, on
  2026-12-10 (Gunnar); both left the palette once hilling.it and TaskFest had moved.
- Green is the logo's. On hilling.it it stays in the logo. TaskFest uses it as its own colour, in
  `logo-green-dark` wherever it has to be read on a light background.

`palette.json` is where a colour is set. `python3 palette/generate.py` writes `palette.css` (custom
properties named `--palette-<name>`), the overview and the tables below from it, with a swatch in
`swatches/` for each colour, and CI fails when any of them is stale. The groups come from each
colour's hue, so a new colour finds its own; each group goes from light to dark.
Which colour a site uses for what, and the colours only one site needs, are each site's own
documentation: [hilling.it's](https://github.com/guhilling/hilling-it-website/blob/main/doc/colours.md)
and [TaskFest's](https://github.com/guhilling/ai-assisted-todolist/blob/main/doc/decisions/frontend.md#colours-and-faces-from-hillingits-new-site).

![The colours, a row for each group of similar ones](overview.svg)

<!-- palette:start -->
### White and greys

| | Name | Value | For | On white | On black |
| --- | --- | --- | --- | --- | --- |
| ![#ffffff](swatches/white.svg) | `white` | `#ffffff` | Light backgrounds; text on the blue. | 1.0:1 | 21.0:1 |
| ![#f2f2f2](swatches/light-grey.svg) | `light-grey` | `#f2f2f2` | Quiet surfaces and lines on light backgrounds; text on dark ones. | 1.1:1 | 18.8:1 |
| ![#a9a9a9](swatches/mid-grey.svg) | `mid-grey` | `#a9a9a9` | Secondary text on dark backgrounds. | 2.4:1 | 8.9:1 |
| ![#656565](swatches/grey.svg) | `grey` | `#656565` | Secondary text on light backgrounds; the edge of a form field. | 5.8:1 | 3.6:1 |
| ![#383838](swatches/charcoal.svg) | `charcoal` | `#383838` | Quiet surfaces and lines on dark backgrounds, set apart from black (1.8:1). | 11.7:1 | 1.8:1 |
| ![#000000](swatches/black.svg) | `black` | `#000000` | Text on light backgrounds; dark backgrounds; shadows and backdrops, with transparency. | 21.0:1 | 1.0:1 |

### Red

| | Name | Value | For | On white | On black |
| --- | --- | --- | --- | --- | --- |
| ![#f3685e](swatches/pale-red.svg) | `pale-red` | `#f3685e` | The light red, just lighter (same hue and saturation): errors on dark grey surfaces. | 3.0:1 | 7.0:1 |
| ![#f04438](swatches/light-red.svg) | `light-red` | `#f04438` | Errors on dark backgrounds. | 3.8:1 | 5.6:1 |
| ![#b42318](swatches/red.svg) | `red` | `#b42318` | Errors on light backgrounds. | 6.6:1 | 3.2:1 |

### Orange

| | Name | Value | For | On white | On black |
| --- | --- | --- | --- | --- | --- |
| ![#f28b4b](swatches/logo-dot.svg) | `logo-dot` | `#f28b4b` | The dot in the logo, on light backgrounds. | 2.5:1 | 8.6:1 |
| ![#be510e](swatches/logo-dot-dark.svg) | `logo-dot-dark` | `#be510e` | The logo's dot, just darker (same hue and saturation): orange text, and the edge of an orange surface, on light backgrounds. | 4.8:1 | 4.4:1 |

### Green

| | Name | Value | For | On white | On black |
| --- | --- | --- | --- | --- | --- |
| ![#7eae2a](swatches/logo-green.svg) | `logo-green` | `#7eae2a` | The logo's green. On light backgrounds only as decoration: it fails contrast there. | 2.6:1 | 8.0:1 |
| ![#58791d](swatches/logo-green-dark.svg) | `logo-green-dark` | `#58791d` | The logo's green, just darker (same hue and saturation): green text on light backgrounds. | 5.0:1 | 4.2:1 |

### Blue

| | Name | Value | For | On white | On black |
| --- | --- | --- | --- | --- | --- |
| ![#a6d8f5](swatches/light-blue.svg) | `light-blue` | `#a6d8f5` | Links, accents and buttons on dark backgrounds. | 1.5:1 | 13.8:1 |
| ![#0067a6](swatches/logo-blue.svg) | `logo-blue` | `#0067a6` | The logo's blue: links, accents and buttons on light backgrounds. | 6.0:1 | 3.5:1 |
<!-- palette:end -->

Contrast is WCAG's: text needs 4.5:1 (AA), lines and shapes 3:1.

## The faces

Not colours, but shared the same way: Quicksand for the logo and the wordmarks, Space Grotesk for
headings and Inter Tight for running text, all from Google Fonts under the SIL Open Font License,
self-hosted rather than loaded from Google.
