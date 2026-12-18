---
sources:
  - id: css-fonts-4
    title: "CSS Fonts Module Level 4, W3C"
    url: https://www.w3.org/TR/css-fonts-4/
    date: 2026-12-08
  - id: wcag-text-spacing
    title: "Understanding SC 1.4.12: Text Spacing (Level AA), WCAG 2.2"
    url: https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html
    date: 2026-12-08
  - id: wcag-visual-presentation
    title: "Understanding SC 1.4.8: Visual Presentation (Level AAA), WCAG 2.2"
    url: https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html
    date: 2026-12-08
  - id: apple-typography
    title: "Typography, Apple Human Interface Guidelines"
    url: https://developer.apple.com/design/human-interface-guidelines/typography
    date: 2026-12-08
  - id: material-compose-typography
    title: "Material Design 3 in Compose, Android Developers (typography)"
    url: https://developer.android.com/develop/ui/compose/designsystems/material3
    date: 2026-12-08
  - id: carbon-typography
    title: "Typography, Carbon Design System"
    url: https://www.carbondesignsystem.com/building-blocks/foundations/typography/overview
    date: 2026-09-29
  - id: carbon-type-sets
    title: "Type sets, Carbon Design System"
    url: https://www.carbondesignsystem.com/building-blocks/foundations/typography/type-sets
    date: 2026-09-29
  - id: govuk-type-scale
    title: "Type scale, GOV.UK Design System"
    url: https://design-system.service.gov.uk/styles/type-scale/
    date: 2026-12-08
  - id: butterick-point-size
    title: "Point size, Butterick's Practical Typography"
    url: https://practicaltypography.com/point-size.html
    date: 2026-12-08
  - id: butterick-line-length
    title: "Line length, Butterick's Practical Typography"
    url: https://practicaltypography.com/line-length.html
    date: 2026-12-08
  - id: butterick-line-spacing
    title: "Line spacing, Butterick's Practical Typography"
    url: https://practicaltypography.com/line-spacing.html
    date: 2026-12-08
  - id: butterick-headings
    title: "Headings, Butterick's Practical Typography"
    url: https://practicaltypography.com/headings.html
    date: 2026-12-08
  - id: butterick-mixing-fonts
    title: "Mixing fonts, Butterick's Practical Typography"
    url: https://practicaltypography.com/mixing-fonts.html
    date: 2026-12-08
  - id: butterick-alternate-figures
    title: "Alternate figures, Butterick's Practical Typography"
    url: https://practicaltypography.com/alternate-figures.html
    date: 2026-12-08
  - id: butterick-all-caps
    title: "All caps, Butterick's Practical Typography"
    url: https://practicaltypography.com/all-caps.html
    date: 2026-12-08
  - id: butterick-letterspacing
    title: "Letterspacing, Butterick's Practical Typography"
    url: https://practicaltypography.com/letterspacing.html
    date: 2026-12-08
  - id: butterick-kerning
    title: "Kerning, Butterick's Practical Typography"
    url: https://practicaltypography.com/kerning.html
    date: 2026-12-08
  - id: model-prompting-guide
    title: >-
      A model vendor's per-model prompting guide, section Frontend design
      defaults (Anthropic)
    url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5
    date: 2026-12-08
findings:
  - id: x-height-sets-apparent-size-and-legibility
    claim: >-
      At one font size, apparent size and legibility vary between faces. In
      scripts with upper and lower case, the x-height divided by the font
      size, the aspect value, is a determining factor of legibility, though
      too large an x-height cramps diacritics; a fallback face with a
      different aspect value reads less well, which `font-size-adjust`
      corrects by scaling it to the first face's x-height. Faces set at the
      same point size do not appear the same size, so size is judged by eye.
    confidence: strong
    sources: [css-fonts-4, butterick-point-size]
  - id: light-weights-cost-legibility
    claim: >-
      Light, thin and ultralight weights can be hard to see, especially at
      small sizes; Apple advises regular to bold weights, and larger than
      the recommended sizes for a custom face with a thin weight. Carbon
      suggests light, regular and semibold, with semibold for section
      headers and not for long text.
    confidence: strong
    sources: [apple-typography, carbon-typography]
  - id: custom-faces-must-keep-text-settings
    claim: >-
      Apple's system families support an extensive range of weights, sizes,
      styles and languages, and respond to Dynamic Type and to accessibility
      settings such as Bold Text; a custom face must be legible at the
      recommended minimum sizes and implement the same behaviours.
    confidence: evidenced
    sources: [apple-typography]
  - id: unguided-models-fall-back-on-default-styles
    claim: >-
      A model vendor's prompting guide reports that, asked for frontend
      work without design direction, the model it covers falls back on a
      few default styles, some of them typographic, and that a general
      instruction to avoid a generic look mostly swaps one default for
      another; instructions naming the specific patterns to avoid work,
      extended after checking which styles the first result used.
    confidence: evidenced
    sources: [model-prompting-guide]
  - id: few-faces-in-one-interface
    claim: >-
      Use few typefaces: Apple advises minimising them even in a highly
      customised interface, since mixing many obscures hierarchy and
      readability and feels inconsistent. Butterick finds mixing optional,
      one face going far through size, weight and italic, with most
      documents tolerating a second face, few a third and almost none four.
    confidence: strong
    sources: [apple-typography, butterick-mixing-fonts]
  - id: pair-faces-that-differ-clearly-in-fixed-roles
    claim: >-
      Any two faces that are identifiably different can be mixed; the rule
      of pairing only a serif with a sans serif is not true, and lower
      contrast between faces can work better than higher. Mixing works best
      when each face has a consistent role, rarely within one paragraph,
      and faces by the same designer combine reliably.
    confidence: evidenced
    sources: [butterick-mixing-fonts]
  - id: hierarchy-from-size-and-weight
    claim: >-
      Weight, size and colour build hierarchy within a face. A bold weight
      has more emphasis than a lighter one at the same size, but a much
      larger light size can outrank a bold one, so weight and size are
      balanced together.
    confidence: strong
    sources: [apple-typography, carbon-typography]
  - id: scales-are-few-named-roles
    claim: >-
      Design systems publish a small scale of named styles, each a size,
      weight and line height: Material 3 has display, headline, title, body
      and label in three sizes each, fifteen styles, of which a product
      will likely not need all; Apple's text styles form a hierarchy by
      role; GOV.UK aligns any new style to a point already on its scale;
      Carbon derives its sizes from one equation starting at 12 pixels.
    confidence: strong
    sources:
      - material-compose-typography
      - apple-typography
      - govuk-type-scale
      - carbon-typography
  - id: body-text-sizes-on-screen
    claim: >-
      Published body sizes sit at 14 to 19 CSS pixels: Carbon's productive
      set at 14 and expressive at 16, Material 3's body styles at 14 and 16,
      GOV.UK's body at 19 with 16 for small text. Butterick recommends 15 to
      25 pixels for websites. Apple's default text size is 17 points on iOS
      and 13 on macOS, with minimums of 11 and 10.
    confidence: strong
    sources:
      - carbon-type-sets
      - material-compose-typography
      - govuk-type-scale
      - butterick-point-size
      - apple-typography
  - id: line-height-falls-as-size-rises
    claim: >-
      In the published scales line height falls as a ratio as size rises:
      Material 3 sets body large at 16 on 24 and display large at 57 on 64,
      and GOV.UK sets body at 19 on 25 and its largest heading at 48 on 50.
    confidence: strong
    sources: [material-compose-typography, govuk-type-scale]
  - id: headings-shrink-on-narrow-screens
    claim: >-
      GOV.UK's scale shrinks headings on small screens, 48 to 32 pixels and
      36 to 27, while body text stays at 19; Carbon's expressive headings
      change size at breakpoints, while its productive headings stay fixed.
    confidence: strong
    sources: [govuk-type-scale, carbon-type-sets]
  - id: product-and-expressive-sets-differ
    claim: >-
      Carbon keeps a productive type set, condensed for focus on tasks, and
      a larger expressive set for editorial and marketing design, which
      would be distracting if used in product.
    confidence: evidenced
    sources: [carbon-typography]
  - id: text-follows-the-readers-size
    claim: >-
      Text should scale with the reader's chosen size: Apple asks that the
      hierarchy stay distinct when people adjust text size and that layouts
      adapt to every size, and GOV.UK outputs relative units so type
      resizes better when zoomed.
    confidence: strong
    sources: [apple-typography, govuk-type-scale]
  - id: measure-in-characters-per-line
    claim: >-
      Line length is best measured in average characters per line, aiming
      at 45 to 90 including spaces, two to three alphabets; longer lines
      make the return to the next line harder to track.
    confidence: evidenced
    sources: [butterick-line-length]
  - id: reading-mechanism-caps-width-and-sets-spacing
    claim: >-
      WCAG's AAA visual presentation criterion asks for a mechanism by which
      blocks of text are no wider than 80 characters, 40 in CJK, not
      justified, with line spacing at least one and a half within
      paragraphs; content need not use these values itself.
    confidence: strong
    sources: [wcag-visual-presentation]
  - id: line-spacing-near-a-third-of-the-size
    claim: >-
      For most text the optimal line spacing is 120 to 145 percent of the
      point size, set in CSS as a unitless line height; faces that run small
      need less.
    confidence: evidenced
    sources: [butterick-line-spacing]
  - id: leading-follows-the-column
    claim: >-
      Looser leading helps in wide columns and long passages, tighter
      leading fits text into constrained rows, and three or more lines
      should avoid tight leading even where height is limited.
    confidence: evidenced
    sources: [apple-typography]
  - id: layouts-survive-reader-text-spacing
    claim: >-
      WCAG's AA text spacing criterion requires no loss of content or
      function when a reader sets line height to 1.5 times the font size,
      paragraph spacing to twice it, letter spacing to 0.12 times it and
      word spacing to 0.16 times it; content need not use these values.
    confidence: strong
    sources: [wcag-text-spacing]
  - id: headings-few-levels-subtle-cues
    claim: >-
      Limit headings to three levels, two being better. Emphasise them best
      with space above and below; use bold rather than italic, a size only
      slightly larger than the text, no all caps, no underline, no title
      case and no centring, with hyphenation suppressed.
    confidence: evidenced
    sources: [butterick-headings]
  - id: tabular-figures-for-aligned-columns
    claim: >-
      Tabular figures share one width, so columns of numbers line up, while
      proportional figures space more evenly in body text; not every face
      has every figure set, and a line of zeros matching a line of ones in
      length shows a face's figures are tabular. Lining figures suit all
      caps. CSS enables them with `font-variant-numeric: tabular-nums`,
      whose example uses proportional figures in paragraphs and tabular
      ones so that columns line up.
    confidence: strong
    sources: [butterick-alternate-figures, css-fonts-4]
  - id: capitals-for-short-labels-only
    claim: >-
      At body sizes capitals read harder than lowercase, whose varied
      outline helps recognise words. Capitals suit headings shorter than one
      line, headers, footers, captions and labels, and small sizes, never
      whole paragraphs, and always take added letter spacing and kerning.
    confidence: evidenced
    sources: [butterick-all-caps]
  - id: track-capitals-not-lowercase
    claim: >-
      Text in all caps or small caps takes 5 to 12 percent extra letter
      spacing, 0.05 to 0.12 em in CSS, particularly at small sizes.
      Lowercase does not ordinarily need it, though typographers add some
      below about 9 points and remove some at headline sizes.
    confidence: evidenced
    sources: [butterick-letterspacing]
  - id: keep-kerning-on
    claim: >-
      A face's built-in kerning adjusts specific letter pairs and is
      adequate outside professional typesetting; always turn it on.
    confidence: evidenced
    sources: [butterick-kerning]
---

# Research: typography

The findings above are what this module's patterns rest on. Each was written
afresh from the page it cites, fetched directly and read in its own text,
on the date given where the page carries no date of its own. Apple's
guidance was read through its published data, and the CSS and WCAG texts
from the W3C's own pages.

## How the findings were reached

- **No face is named.** The patterns give the criteria a face is judged by and
  how two faces pair, and leave the face to the record. A list of faces to use
  becomes a fixed menu, and a list of faces to avoid goes stale as models
  change. Naming the running agent's own defaults belongs to the step that
  explores a design; the prompting guide is cited only as evidence that such
  defaults exist and that naming them works better than a general warning.
- **Line length.** Butterick gives 45 to 90 characters and WCAG's AAA
  mechanism 80 at most. The pattern's 45 to 80 satisfies both.
- **Line height.** Butterick gives 120 to 145 percent, and WCAG's text
  spacing criterion tests a reader's override at 1.5. The pattern's 1.3 to
  1.5 sits in both, leaning to 1.5 for long passages as Apple's leading
  guidance does, and the layout must survive 1.5 whatever it sets.
- **All caps.** Some guidance bans capitals outright; Butterick allows them
  for text shorter than a line, with added letter spacing. The pattern
  follows Butterick, since the sources read state the cost for sentences
  and paragraphs, not for short labels.
- **Heading sizes.** Butterick asks for the smallest visible size step and
  rejects modular scales, while the design systems publish display sizes
  three or four times the body. The scale pattern keeps large sizes for
  expressive surfaces, as Carbon's split does, and the heading pattern
  applies Butterick's restraint within content.

## What the findings do not cover

- **Material Design's own type pages** render on the client and returned no
  text to a fetch, so Material 3's scale is cited from the Android
  developer page that reproduces it.
- **Licence** is a practical precondition of any face; no source read
  measures it, and the choice pattern names it without a finding.
- **Reading-speed studies of typefaces** were not read: the study that
  compared many faces per reader refused a direct fetch. No pattern claims
  that one face reads fastest.
- **How much more space goes above a heading than below** is not stated by
  the pages read; the layout module's grouping and gap patterns place a
  heading by proximity.
- **Text contrast** is the colour module's, and **label wording and
  capitalisation as voice** wait with the voice foundation.
