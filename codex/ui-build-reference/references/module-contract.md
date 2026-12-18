# Module contract

What a module of the design library is, so a builder can choose modules
without reading them whole and every module can be checked the same way.
A module holds the guidance for one design foundation, written as patterns:
each names the context it applies in, the problem, the forces in tension,
the solution, and how far the evidence carries it, and links to the larger
and smaller patterns around it. Apply a module's patterns in sequence, from
the largest scale down, never as a checklist.

## Layout

```text
references/modules/
├── index.yaml              # the router's module index
└── <module-id>/
    ├── module.yaml         # the header and the patterns
    ├── research.md         # the module's own findings file
    ├── examples.md         # a worked example per pattern, read on demand
    └── ...                 # any guidance the patterns need, loaded on demand
```

- **`index.yaml`** holds one `modules:` list of module ids. Every id listed
  has a directory, and every directory is listed: the index and the library
  agree in both directions, so the router never offers a module that does not
  exist or misses one that does. An empty list is a valid library.
- **A module is self-contained.** Its files link only to each other and to
  the web. It ships inside a public bundle, so it never links into the
  repository it was authored in, never names a private knowledge base or one
  of its records, and never carries an absolute home path.

## The header

`module.yaml` declares each of these fields. Every field is required.

| Field | Value |
| --- | --- |
| `id` | kebab-case, equal to the module's directory name, unique in the library |
| `foundation` | the one design foundation the module covers, from the list below |
| `platforms` | a list of kebab-case platform names, or exactly `[platform-neutral]` |
| `triggers` | a mapping writing all three trigger kinds below; at least one is non-empty |
| `stages` | the stages the module serves, a non-empty subset of `make` and `critique` |

**Foundations**, as design systems cut them: `layout-and-hierarchy`,
`typography`, `colour`, `depth`, `motion`, `shape`, `imagery` and `voice`.
More than one module may cover a foundation, for different platforms.

`platform-neutral` is for guidance that holds on any screen, such as colour
contrast. It is never listed with a platform. A platform name, such as `web`,
`ios` or `android`, marks guidance that depends on that platform's
conventions or controls.

**Triggers** name the work the module bears on. The skill's body does not read
them today: it names each module beside the work it serves. Each kind is a list
of strings, and every header writes all three, as `[]` where empty, so a header
that omits a kind is refused:

- `files`: glob patterns over the paths the task touches, such as
  `**/*.css`.
- `design-md`: a token group or a section of the project's DESIGN.md whose
  presence calls for the module, such as `colors` or `Motion`.
- `brief-words`: words in the request that name the module's subject, such
  as `palette` or `animation`.

When a module loads is the router's rule, in the skill's body, not a header
field.

**Stages**: `make`, which builds or changes an interface, and `critique`,
which judges a rendered one. A module that serves only one stage says so.

## Patterns

`module.yaml` also holds a `patterns:` list, at least one entry, ordered from
the largest scale to the smallest. Each pattern declares every one of these
fields, except the two marked optional:

| Field | Value |
| --- | --- |
| `id` | `<module-id>/<name>`, both halves kebab-case, unique in the library |
| `context` | where the pattern applies: the situation that calls for it |
| `problem` | what goes wrong there without it, in a sentence or two |
| `forces` | a non-empty list of the pressures in tension, one string each |
| `solution` | what to do, as an instruction that resolves the forces |
| `evidence` | `directional`, `evidenced` or `strong`, as below |
| `links` | a mapping with `larger` and `smaller`, each a list of pattern ids |
| `references` | at least one external http(s) URL the pattern rests on |
| `findings` | at least one bare id of a finding in this module's `research.md` |
| `dial` | optional: the settings that tune the solution, as below |
| `tells` | optional: the signs of generated work it guards against, as below |

**`evidence`** is the weakest confidence mark among the findings the pattern
cites. It is stated here, because an agent applying the pattern reads
`module.yaml` and not the findings file, and it is checked against the
findings file, so the two cannot disagree. A pattern resting partly on a
`directional` finding is held as a lead, not as a rule, and the project's
own settings outrank it.

**`links`** place the pattern among the others: `larger` lists the patterns
it helps complete, and `smaller` the patterns that complete it. Every id
names a pattern in this library, in any module, and never the pattern
itself; either list may be empty. A link need not be returned by the
pattern it names.

**`references` and `findings`** sit side by side, as in the findings file's
design: `findings` names the research the pattern rests on, by the bare ids
its findings file gives, and `references` keeps the URL in reach of the
agent applying it, which may be a deeper link than the finding's source.

**`dial`** names, as a non-empty list of kebab-case strings, the settings
in the project's DESIGN.md that tune the solution: a token group, such as
`colors` or `typography`, or one of the owner's dials that is not a token,
such as `colourfulness`. Where the project sets the dial, the setting wins
over the pattern's default.

**`tells`** lists signs that an interface was generated rather than
designed, which the pattern's solution avoids. Each entry is a mapping with
a `tell`, one sentence naming what can be seen, and a `base-rate`, the
http(s) URL of a source that measures how often the tell appears in
generated pages against pages people made. A tell without a measured base
rate is a taste, not a tell, and is refused: put it in the solution's prose
instead.

## The findings file

`research.md` is the module's own research: the findings its patterns rest
on, with their sources. A module carries its research with it and depends on
no research held anywhere else. Its YAML frontmatter holds two lists:

- `sources`: each with an `id`, a `title`, an http(s) `url` and a `date`,
  `YYYY-MM-DD`, the date the source was published or read. At least one.
- `findings`: each with an `id`, a `claim`, a `confidence` mark and the
  `sources` it cites by id. At least one.

The confidence mark says how far the cited sources carry the claim:

- `directional`: the sources point this way but do not settle it.
- `evidenced`: a source states or demonstrates it directly.
- `strong`: several independent sources, or a primary specification, agree.

Every finding is cited by at least one pattern's `findings`. A finding that
supports no pattern, such as one that only explains why a pattern is absent,
belongs in the prose body instead.

The body below the frontmatter is free prose: how the findings were reached,
and what they do not cover.

## The examples file

`examples.md` holds a worked example of each pattern, so a reader can see
the forces resolved before applying it. It is read on demand, when a
pattern's `solution` leaves a case unclear; the router does not load it with
the patterns.

- **One section per pattern id.** Each section's heading is a level-two
  heading holding the pattern's full id, `<module-id>/<name>`, and nothing
  else. Every pattern in `module.yaml` has a section, and every section names
  a pattern: the two agree in both directions. The sections follow the
  patterns' order in `module.yaml`.
- **A bad and a good example in each section.** The bad example shows the
  problem with the forces unresolved; the good example is the nearest version
  that applies the solution. Each is introduced by a line reading `**Bad.**`
  or `**Good.**`, and is short: a snippet of markup or style, or a sentence
  describing what a screen shows.
- **Examples are invented for the purpose.** They quote no real product and
  no private material, and they follow the module's link rule.

A heading inside a fenced code block is code, not a section. Every module
carries the file: a module without it is refused, as one without
`research.md` is.

## How the contract is checked

A static contract suite in the authoring repository checks every module
against this document: each header field present with an allowed value, each
pattern with every required field, its `evidence` equal to the weakest mark
among its findings, its links resolving to other patterns in the library, an
optional `dial` of kebab-case names and each `tells` entry carrying its base
rate; a findings file citing at least one dated source; patterns and findings
linked both ways; an examples file with a section for each pattern, in the
patterns' order, and none for anything else; no link out of the module, no
private knowledge base named and no home path; unique module and pattern ids;
and an index that matches the directories both ways.
