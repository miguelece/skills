# Images, textures and patterns

How to decide whether a section needs a picture, find one that is free to use,
and make it belong to the page. Do it after the direction is chosen and before
the mock-up is drawn, so the layout is made for the picture.

**Gist:** decide section by section, prefer something a person made over shapes
drawn in code, give every picture the same treatment, and measure the words
that lie over it.

## 1. Decide, section by section

Write one line for each section, including the ones that get nothing.

| Give it | When | Example |
| --- | --- | --- |
| **A picture that informs** | The subject is real and the person needs to see it | The product, the place, the work itself |
| **Atmosphere** | A large area feels empty and the idea has a mood or a passage of time to carry | An old print of a sunset in the ground of an evening section |
| **A pattern** | Its repeat says something about the subject | A surveyor's contour lines behind a land service |
| **Nothing** | The person is working, comparing or filling in | Tables, forms, most of a tool |

- **The test:** take the picture away. If neither the meaning nor the mood is
  lost, leave it out. People study pictures that inform and skip filler.
- **Where the settings say `imagery: none`,** follow them. Where nothing is
  settled, propose what you chose and say why.
- **Drawn shapes are for diagrams, marks and controls.** Do not assemble a
  scene or an illustration from circles and gradients.
- **Use the project's own pictures first.** A real product, place or person
  needs the project's photograph. Where there is none, say what must be
  photographed, and never pass another picture off as it.

## 2. Find one that is free to use

Look for a thing from the idea's own world: an engraving, a map, a chart, a
botanical plate, a photograph of a material. Read the licence on the item
itself, since one collection holds several.

| Source | Good for | Take only |
| --- | --- | --- |
| [Cleveland Museum of Art][cma] | Prints, drawings, textiles | Items whose `share_license_status` is `CC0` |
| [The Met][met] | The same, and wider | Items where `isPublicDomain` is true |
| [Rijksmuseum][rijks] | Prints, maps, ornament | Items marked public domain or CC0 |
| [NASA][nasa] | Sky, earth, machines | Pictures with no logo and no recognisable person |
| [Wikimedia Commons][commons] | A named species, place or thing | Files in the public domain, or under CC0, CC BY or CC BY-SA |
| [iNaturalist][inat] | A named species, photographed where it was found | Photos whose `license_code` is `cc0` or `cc-by`, from an observation of `research` grade |
| [ambientCG][acg], [Poly Haven][ph] | Paper, stone, cloth, wood | Anything there; all of it is CC0 |

None of these needs a key. CC BY and CC BY-SA ask for a credit, a link to
the licence and a note of what was changed, cropping and colour included. A
changed CC BY-SA picture has to carry the same licence. Four need care when a
script searches them:

- **Cleveland** may refuse a script's default client; use `curl`.
- **The Met** searches at `/public/collection/v1.1/search`, a page of results
  at a time. The older `/v1/search` is retired; `/v1/objects/` still answers.
  A search for public domain works returns some that are not, so read
  `isPublicDomain` on each object.
- **Wikimedia Commons** searches at `commons.wikimedia.org/w/api.php`, with
  `generator=search` and `gsrnamespace=6` for files alone. `prop=imageinfo` with
  `iiprop=url|extmetadata` gives each file's address, its licence under
  `LicenseShortName` and `LicenseUrl`, and its maker under `Artist`. Name the
  script in its user agent, or it may be refused. The site asks for a contact
  there too: never give the person's details without their yes.
- **iNaturalist** searches at `api.inaturalist.org/v1/observations`, with the
  scientific name in `taxon_name`, `quality_grade=research` and
  `photo_license=cc0,cc-by`. One observation can hold photos under other
  licences, so read `license_code` on each; `attribution` holds the credit. The
  address given is of a thumbnail: put `large` or `original` in place of
  `square`.

If an address has moved, read the source's own documentation. Search slowly,
and stop if it begins to refuse.

- **Look at five or more before choosing.** Open each at full size. A title
  does not say whether the lines are clean or the paper is stained.
- **Ask whom it shows, and whom it leaves out.** An old print of people at work
  may show only men, or a trade nobody does by hand now. Choose another, or say
  so in the specification for the owner to decide.
- **Check that a picture shows the kind its caption names.** A title can be
  wrong. Where you are not sure, say so in the specification.
- **Generate one only when nothing found will do,** and only with a generator
  the person has already set up. Say in the specification that it is
  generated. Check hands, lettering, screens and reflections.
- **Do not use** a picture with no stated licence, a photograph of a
  recognisable person as if they were a customer, or another company's mark.
- **In the mock-up, link to the source's own file.** Download it only on the
  person's yes. The build ships its own copy.

## 3. Make it belong

Pictures from several places look like one set only when all get the same
treatment. Choose one, and use it for the whole design.

- **Crop hard.** Keep one subject. Cut away frames, captions, margins, stains
  and the edge of the scan.
- **Give it the page's colour.** Map dark to light onto two of the design's
  own colours, or keep only the lines.
- **Let it fade into the ground.** Mask its edges, so no straight edge of the
  picture shows unless the design wants a framed one.
- **Vary the scale.** One picture leads; the others are quieter.
- **Draw an addition in the picture's own way, or leave it out.** Anything added
  to a found picture, such as roots, ground or a shadow, is seen as part of it.
  Match its line, shading and detail. Where that cannot be done, take the part
  from the same source or change the idea.
- **Mix kinds of picture on purpose.** An engraving, a photograph and flat
  shapes on one page are a contrast people see. Let the mix return, with one
  rule for which kind does what. A mix that happens once looks like a mistake.
- **Give a photograph a way into a drawn page.** Hold it in something that
  belongs there, such as a mount or a printed card, or give it the page's
  colour. A bare rectangle on the ground is a hard join.
- **Keep what it shows whole.** Where a panel or a column covers part of a
  picture, move the crop until the subject is clear of it, or let the panel
  cover only ground.

**A logo is not given the treatment.** Use the version made for the ground you
chose. Where there is none and the mark is hard to see there, set it on a patch
of a ground it was made for, and list the missing version under *Not decided*.
Never redraw or recolour it.

**To cut a subject out of its background,** clip the linked picture with
`clip-path: polygon()`, its points in percentages so that it holds at every
size, and look at its edge at twice the size. Tell the builder to cut it out
properly in the copy that ships.

**To keep only the lines of an engraving,** turn its darkness into
transparency. The paper disappears and the ink takes any colour and strength.
It works on a linked file, with no image tool:

```html
<svg width="0" height="0" aria-hidden="true"><filter id="lines"
  color-interpolation-filters="sRGB"><feColorMatrix values="
    0 0 0 0 .80
    0 0 0 0 .84
    0 0 0 0 .95
    -.5 -.5 -.5 0 1.12"/></filter></svg>
```

The last column of the first three rows is the colour of the ink. In the last
row, raise `1.12` to keep fainter lines and lower it to drop more of the paper.
Set the strength with `opacity` and the edges with a gradient `mask-image`.
Use light ink on dark ground and dark ink on light, changing over where the
ground does.

## 4. Check it

- **Measure words against the brightest and darkest pixels behind them,** at
  every width, not against the ground's colour. Page checks that read colours do
  not see pictures. Photograph the page with the words hidden, read the pixels
  where each word lay, and take the worst. Do the same for words on glass, with
  the busiest content behind it. Where a word falls short, make the picture
  fainter or move it, before adding a panel.
- **Look for what gives a scan away:** a straight edge, a grey border, a
  caption, a repeat in a tile.
- **See it at each width.** A picture that reads at 1440 can be one
  meaningless corner on a phone. Crop again for the phone, or leave it out.
- **Show it to the critic** with the rest. It asks whether each picture does
  the work its line claims.

## 5. Write it down

Under *Pictures* in the specification, one row a section: the picture or
*none*, the work it does, its title, maker and address, its licence, and the
credit it needs. Then tell the builder:

- ship a copy from the project, cropped and treated, never a link;
- AVIF or WebP, about 200 KB or less for a large picture and 40 KB for a tile;
- an empty `alt` for atmosphere, and real words for a picture that informs.

## What it rests on

| Point | Source | Standing |
| --- | --- | --- |
| Pictures that inform are studied and filler is ignored | [NN/g][nng-photos] | Seen in eyetracking, about 2010 |
| Words over a picture need a local fix, tested at its worst spot | [NN/g][nng-text] | The authors' advice |
| 4.5 to 1, or 3 to 1 for large text | [WCAG 2.2][wcag] | Standard |
| One treatment makes mixed pictures a set | [NN/g][nng-set] | The authors' advice |
| A small difference looks like a mistake, not a choice | [Smashing Magazine][smash] | The author's advice |
| A photograph needs a way into a drawn page | None found | Judgement |
| The sizes, and the test of taking it away | None found | Judgement |

[cma]: https://openaccess-api.clevelandart.org/
[met]: https://metmuseum.github.io/
[rijks]: https://data.rijksmuseum.nl/docs/search
[nasa]: https://images.nasa.gov/
[commons]: https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia
[inat]: https://api.inaturalist.org/v1/docs/
[acg]: https://docs.ambientcg.com/
[ph]: https://polyhaven.com/our-api
[nng-photos]: https://www.nngroup.com/articles/photos-as-web-content/
[nng-text]: https://www.nngroup.com/articles/text-over-images/
[nng-set]: https://www.nngroup.com/articles/imagery-in-visual-design/
[smash]: https://www.smashingmagazine.com/2014/09/design-principles-connecting-and-separating-elements-through-contrast-and-similarity/
[wcag]: https://www.w3.org/TR/WCAG22/
