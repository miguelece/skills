---
sources:
  - id: reinecke-gajos-2014
    title: >-
      Quantifying visual preferences around the world (Reinecke and Gajos,
      CHI 2014)
    url: https://kgajos.seas.harvard.edu/papers/reinecke14visual.pdf
    date: 2014-04-26
  - id: schloss-palmer-2011
    title: >-
      Aesthetic response to color combinations: preference, harmony, and
      similarity (Schloss and Palmer, Attention, Perception, and
      Psychophysics 73)
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488/
    date: 2010-11-10
  - id: mdn-oklch
    title: "oklch(), MDN Web Docs"
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/oklch
    date: 2026-08-27
  - id: mdn-color-interpolation
    title: "<color-interpolation-method>, MDN Web Docs"
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/color-interpolation-method
    date: 2026-11-25
  - id: css-color-4
    title: "CSS Color Module Level 4, HSL Colors (W3C)"
    url: https://www.w3.org/TR/css-color-4/#the-hsl-notation
    date: 2026-12-08
  - id: wcag-contrast-minimum
    title: "Understanding SC 1.4.3: Contrast (Minimum), WCAG 2.2"
    url: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
    date: 2026-12-08
  - id: wcag-non-text-contrast
    title: "Understanding SC 1.4.11: Non-text Contrast, WCAG 2.2"
    url: https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
    date: 2026-12-08
  - id: wcag-use-of-color
    title: "Understanding SC 1.4.1: Use of Color, WCAG 2.2"
    url: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html
    date: 2026-12-08
  - id: laws-of-ux-von-restorff
    title: "Von Restorff Effect, Laws of UX"
    url: https://lawsofux.com/von-restorff-effect/
    date: 2026-12-08
  - id: apple-dark-mode
    title: "Dark Mode, Apple Human Interface Guidelines"
    url: https://developer.apple.com/design/human-interface-guidelines/dark-mode
    date: 2026-12-08
  - id: material-color
    title: >-
      Color theming, Material Components for Android (docs/theming/Color.md)
    url: https://github.com/material-components/material-components-android/blob/master/docs/theming/Color.md
    date: 2026-12-08
  - id: carbon-color
    title: "Color overview, Carbon Design System"
    url: https://carbondesignsystem.com/elements/color/overview/
    date: 2026-12-08
  - id: carbon-theme-tokens
    title: >-
      Theme token files, Carbon Design System
      (packages/themes/tokens/themes)
    url: https://github.com/carbon-design-system/carbon/tree/5541fb890ec53b871b1a745688bb837aa94b7d38/packages/themes/tokens/themes
    date: 2026-12-09
  - id: carbon-button-styles
    title: >-
      Button styles, Carbon Design System
      (packages/styles/scss/components/button/_button.scss)
    url: https://github.com/carbon-design-system/carbon/blob/5541fb890ec53b871b1a745688bb837aa94b7d38/packages/styles/scss/components/button/_button.scss
    date: 2026-12-09
  - id: atlassian-elevation
    title: "Elevation, Atlassian Design System"
    url: https://atlassian.design/foundations/elevation
    date: 2026-12-08
  - id: primer-color-usage
    title: "Color usage, Primer"
    url: https://primer.style/product/getting-started/foundations/color-usage/
    date: 2026-12-08
findings:
  - id: colourfulness-preference-varies-by-audience
    claim: >-
      Websites that appealed to most people had medium to high
      colourfulness, but the colourfulness at which appeal peaked varied
      strongly by group: women liked colourful sites more than men, a
      higher education lowered the preference, and Northern European
      countries preferred less colour than English-speaking ones.
      Complexity predicted appeal more than colourfulness did.
    confidence: evidenced
    sources: [reinecke-gajos-2014]
  - id: harmony-rises-with-hue-similarity
    claim: >-
      Pair preference and pair harmony both rise as the hues of the two
      colours grow more similar; contrasting and complementary hue pairs
      are generally neither preferred nor rated harmonious. Preferred pairs
      also carry a large lightness contrast, while harmonious pairs are
      lower in saturation.
    confidence: evidenced
    sources: [schloss-palmer-2011]
  - id: a-figure-is-preferred-on-a-contrasting-hue
    claim: >-
      For a coloured figure on a coloured ground, preference for the figure
      rises as its hue contrast with the ground increases, the opposite of
      the pattern for pairs judged as a whole.
    confidence: evidenced
    sources: [schloss-palmer-2011]
  - id: oklch-lightness-is-perceived-lightness
    claim: >-
      The lightness of `oklch()` is the colour's perceived lightness,
      unlike HSL's, which is relative to other colours. In HSL, changing the
      hue changes the visual lightness and hues are not evenly spaced: a
      blue and a yellow both at 50% HSL lightness look very different in
      lightness.
    confidence: strong
    sources: [mdn-oklch, css-color-4]
  - id: gradients-name-their-interpolation-space
    claim: >-
      CSS lets a gradient name the colour space it interpolates in, with
      `in <space>` such as `in oklab` or `in oklch` and an optional hue
      method; left unnamed, interpolation defaults to Oklab.
    confidence: evidenced
    sources: [mdn-color-interpolation]
  - id: contrast-is-a-luminance-ratio-per-pair
    claim: >-
      Contrast is the ratio of relative luminance between two colours,
      computed so that hue is not a key factor. Text needs at least 4.5 to
      1, large-scale text, 18 point or 14 point bold, at least 3 to 1; the
      visual information that identifies a control and its states, and the
      parts of a graphic needed to understand it, need at least 3 to 1
      against adjacent colours.
    confidence: strong
    sources: [wcag-contrast-minimum, wcag-non-text-contrast]
  - id: colour-is-never-the-only-cue
    claim: >-
      Colour must not be the only visual means of conveying information,
      indicating an action, prompting a response or distinguishing a visual
      element.
    confidence: strong
    sources: [wcag-use-of-color]
  - id: the-item-that-differs-is-remembered
    claim: >-
      When several similar items are present, the one that differs from the
      rest is the most likely to be remembered: the isolation, or Von
      Restorff, effect. This is stated by a secondary source summarising
      the 1933 study, which was not read.
    confidence: evidenced
    sources: [laws-of-ux-von-restorff]
  - id: dark-mode-is-its-own-token-set
    claim: >-
      A dark appearance is its own set of colours behind the same roles:
      Apple says dark colours are not necessarily inversions of the light
      ones, and asks for a bright and a dim variant of each custom colour;
      Material gives each colour role its own dark value; Primer's
      functional tokens change with the colour mode, though its base scales
      are the light ones reversed.
    confidence: strong
    sources: [apple-dark-mode, material-color, primer-color-usage]
  - id: dark-surfaces-lighten-as-they-rise
    claim: >-
      In a dark appearance, raised surfaces are lighter. Material's dark
      surface containers run from neutral tone 4 to 22, lowest to highest;
      Carbon's dark themes make each added layer one step lighter;
      Atlassian lightens raised and overlay surfaces because shadows are
      harder to see; Apple's elevated dark backgrounds are brighter than its
      base ones.
    confidence: strong
    sources: [material-color, carbon-color, atlassian-elevation, apple-dark-mode]
  - id: dark-mode-keeps-the-contrast-floors
    claim: >-
      The contrast minimums hold in the dark appearance too. Apple asks for
      a ratio no lower than 4.5 to 1 in all appearances, and for custom
      colours to strive for 7 to 1, especially in small text; WCAG's
      minimum applies to the visual presentation of text with no exception
      for a colour mode.
    confidence: strong
    sources: [apple-dark-mode, wcag-contrast-minimum]
  - id: dark-accents-take-a-lighter-tone
    claim: >-
      An accent used for links and interactive text or lines takes a
      lighter step of its ramp in the dark theme. Material's baseline
      scheme gives the primary colour tone 40 in the light theme and tone
      80 in the dark one; Carbon's `link-primary` goes from Blue 60 in its
      `white` theme to Blue 40 in `g100`, and its `interactive`, for
      clickable elements and links, from Blue 60 to Blue 50.
    confidence: strong
    sources: [material-color, carbon-theme-tokens]
  - id: filled-primary-control-is-split
    claim: >-
      The systems disagree on the filled primary control. Material's dark
      primary, tone 80, takes its on-primary at a dark tone 20 for the text
      and icons on top of it; Carbon's `button-primary`, the primary
      button's background, stays Blue 60 in `g100` as in `white`, and its
      button styles set the label in `text-on-color`, white in both.
    confidence: directional
    sources: [material-color, carbon-theme-tokens, carbon-button-styles]
  - id: near-black-or-black-is-split
    claim: >-
      The systems disagree on the darkest ground. Material's dark surface is
      neutral tone 6 and Carbon's darkest theme background is Gray 100,
      `#161616`, both short of black; Primer's dark scale starts at black.
    confidence: directional
    sources: [material-color, carbon-color, primer-color-usage]
---

# Research: colour

The findings above are what this module's patterns rest on. Each was written
afresh from the source it cites, read on the date given where the source
carries no date of its own. Every web page was read from its own text, saved
and searched for the passage a claim rests on: the study of appeal from its
PDF, Schloss and Palmer from the full article, Apple's page through its
published data, Material from its documentation's source, Carbon's theme
tokens from their JSON files and its button styles from their source, both
at the commit cited, and the rest from their published HTML.

## How the findings were reached

- **Colourfulness** comes from one study of first impressions of 430
  websites, rated by almost 40,000 people. Its peak sits at medium colour
  or above on average but moves with the audience, so the module makes
  colourfulness the owner's dial and defaults to its middle level only
  where the dial is not set.
- **Pairs** come from Schloss and Palmer's experiments, which separate three
  judgements that earlier work confused: preference for a pair, its harmony,
  and preference for a figure on a ground. Similar hues win the first two,
  contrasting hues the third, which is why the pairing pattern treats large
  neighbouring areas and small figures differently.
- **The dark token set** rests on what five design systems agree on, with
  depth reduced to surface tone. The systems agree that a dark mode is its
  own set, that surfaces lighten as they rise, and that the contrast floors
  hold. The lighter accent is stated in Material's token table for its
  primary and in Carbon's theme token files for links and interactive
  elements. They split on black against near-black, and the lean to
  near-black is the choice of two systems against one. They split too on
  the filled primary control, which Material lightens under a dark label
  and Carbon keeps at its light step under a white one. The two split
  parts sit in a `directional` pattern of their own, which leans to
  near-black, allows either fill and asks for the pair to be checked, so
  the dark token set's agreed parts keep the `strong` mark of their
  findings.
- **Why links and fills differ** is this module's own reading by WCAG's
  formula, not a reason Carbon states: Blue 60 on Gray 100 is about 3.6 to
  1, enough for a fill's 3 to 1 but short of text's 4.5 to 1, and white on
  Blue 60 is about 5.0 to 1, so the button holds while a Blue 60 link
  would not.

## What the findings do not cover

- **Desaturating accents in a dark mode** has no source read that states
  it, so the dark pattern leaves it out.
- **Colour that stands for data** has no finding here, so the accent
  pattern's lines on it are judgement. Chart makers differ on steps of one
  hue: some use them for any sets to keep colour low, others only for data
  with an order.
- **Shadows beside lighter surfaces**, which Atlassian keeps in its dark
  mode, belong to depth and wait for that module.
- **Gamut mapping** of high-chroma OKLCH colours outside sRGB, and how
  legacy gradient syntax interpolates, were not read.
- **APCA**, the contrast method proposed for a later WCAG, is not the
  current standard and is not used.
- **Colour meaning and mood by hue** has no screen evidence read; the
  module chooses colour by lightness and chroma, and leaves hue to the
  brand and to convention. The "60-30-10" split has no source found.
- **Whether dark mode is easier on the eyes** is not settled by the studies
  known, so the module treats the dark appearance as the record's choice,
  not a recommendation.
- **Contrast thresholds and colour not being the only cue** belong to the
  floor every interface meets. The patterns here give their detail and do not
  restate them as rules elsewhere.
