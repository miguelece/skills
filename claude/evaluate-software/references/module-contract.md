# Module contract

What a module of the evaluation library is, so the router can choose modules
without reading them whole and every module can be checked the same way. The
shape follows the rule metadata of established analysers, recorded in
[prior-art.md](prior-art.md): a rule carries its own rationale, references,
severity and language scope, and a result carries its location and evidence.

## Layout

```text
references/modules/
├── index.yaml              # the router's module index
└── <module-id>/
    ├── module.yaml         # the header and the checks
    ├── research.md         # the module's own findings file
    ├── examples.md         # two examples per check, read on demand
    └── <name>.md           # a guidance file, where a check names a part of it
```

- **`index.yaml`** holds one `modules:` list of module ids. Every id listed
  has a directory, and every directory is listed: the index and the library
  agree in both directions, so the router never offers a module that does not
  exist or misses one that does.
- **A module is self-contained.** Its files link only to each other and to
  the web. It ships inside a public bundle, so it never links into the
  repository it was authored in and never carries an absolute home path.

## The header

`module.yaml` declares each of these fields. Every field is required.

| Field | Value |
| --- | --- |
| `id` | kebab-case, equal to the module's directory name, unique in the library |
| `languages` | a list of kebab-case language names, or exactly `[language-neutral]` |
| `concept` | one kebab-case name for what the module evaluates, such as `testing` |
| `triggers` | a mapping writing all six trigger kinds below; at least one is non-empty |
| `inputs` | the input kinds the module supports, a non-empty subset of the four below |
| `phases` | the phases the module serves, a non-empty subset of the two below |

`language-neutral` is for a module about a concept no language owns, an
architecture or a design practice. It is never listed with a language.

**Triggers** say when the router loads the module. Each kind is a list of
strings, and every header writes all six, as `[]` where empty, so a header
that omits a kind is refused. Every kind matches within the scope only, and
the scope leaves out an installed environment, since the packages installed
there are not the project's code: a directory holding a `pyvenv.cfg`, a
`site-packages` or `dist-packages` directory, or a `node_modules` directory,
at any depth, or a Go `vendor` directory, one with a `vendor/modules.txt`
file. Each one's root directory is recorded in `input.excluded`, and a scope
the request itself names inside one is read as asked:

- `files`: glob patterns over paths, such as `**/test_*.py`.
- `manifests`: a manifest file, optionally with a marker inside it, written
  `file:marker`, such as `pyproject.toml:[tool.pytest.ini_options]`.
- `design-markers`: words that mark a design document as the module's
  subject, for the two design input kinds. One matches wherever it appears
  in the design read, as a word in the prose or as a heading.
- `design-headings`: plain strings that mark a design document as the
  module's subject, for the two design input kinds, matching only when one
  appears as a heading of the design read, never as a word in the prose.
  Use it where a common word, such as *Decision*, would load the module on
  nearly any design text. An entry is written without a `#` prefix.
- `documented-commands`: a documentation file that holds a command its
  author wrote for a reader to run, written `file:purpose`, such as
  `README.md:start`. It matches a file of that name at any depth that holds
  a fenced shell block with one command line, among any others there, that
  the file says does what the purpose names, such as starting the service.
  A README is not a manifest: no tool executes it, so the trigger is its
  own kind, and the router runs the line unchanged, from that file's
  directory.
- `imports`: a module that code imports, written `language:module`, such as
  `python:sklearn`. It names the import name, which is what code writes, not the
  package name a manifest lists (`sklearn`, not `scikit-learn`). For Python it
  matches an `import` or `from ... import` statement naming that module or a
  submodule of it, in a `.py` file or in a notebook's code cell. Two more script
  types are read too: a `.pyw` script is read as a `.py` file, since it is the
  same Python, run without a console window; and an IPython `.ipy` script is
  read as a notebook's code cell is, since it holds imports beside magics and
  shell escapes as a cell may, its magics and shell escapes matching nothing.
  Two cases at its edges do not match. A `.pyi` stub does not match, since a
  stub declares types for a checker and holds no code to judge. A notebook magic
  is not an import statement, so a `%run` matches nothing itself, and the file
  it runs matches only as a file of its own in the scope, since the trigger
  reads files by kind rather than following what runs. An entry's language is
  the text before its first colon, so `javascript:node:sqlite` names
  `node:sqlite`. A `javascript` entry covers JavaScript and TypeScript alike,
  since TypeScript writes its imports in JavaScript's grammar and resolves the
  same specifiers. It matches, in a `.js`, `.mjs`, `.cjs`, `.jsx`, `.ts`,
  `.mts`, `.cts` or `.tsx` file, an `import` declaration, a side-effect import
  among them; an `export ... from`; TypeScript's `import x = require('x')`; and
  a `require()` call or a dynamic `import()` with a string-literal specifier.
  Each matches the specifier or a subpath of it, as Python's matches a
  submodule. Two cases do not match: a type-only import or export, which
  TypeScript erases, so it loads nothing; and a `.d.ts`, `.d.mts` or `.d.cts`
  declaration file, which declares types and holds no code, as a stub does. Use
  it where code must import a library to do what the module judges, so the
  module loads where the repository declares no dependency. For a diff, the
  import may sit anywhere in the repository at the diff's head, as a manifest is
  read, since the evidence a check rests on may lie outside the changed lines.

**Input kinds**, as the report schema enumerates them:

- `diff`: a change between two revisions. A finding sits in the changed
  lines, while the evidence it rests on, a configuration file, a helper's
  body or a declaration, may be read anywhere in the repository at the new
  revision. A check may narrow this in its own `evidence`, as one reported
  only when the diff changes the setting it reads.
- `repository`: a whole codebase at one revision.
- `design-from-code`: the design a codebase embodies, read from it.
- `design-document`: a design written down, before or without code.

**Phases**: `static`, which reads without running anything, and `dynamic`,
which stands the application up and observes it. A check has no phase of its
own: the router loads a module's checks whole once its header matches a phase
of the run, so dynamic checks live in a module of their own, declaring
`phases: [dynamic]`. Such a module serves neither design input kind, since a
design has nothing to start.

## Checks

`module.yaml` also holds a `checks:` list, at least one entry. Each check
declares every one of these fields, `severity` only on a defect check:

| Field | Value |
| --- | --- |
| `id` | `<module-id>/<name>`, both halves kebab-case, unique in the library |
| `statement` | the defect, in one sentence, as it would be reported |
| `evidence` | what a finding must show before it is reported |
| `severity` | `critical`, `high`, `medium`, `low` or `info` |
| `rationale` | why the defect matters: what goes wrong if it ships |
| `references` | at least one external http(s) URL the check rests on |
| `findings` | at least one bare id of a finding in this module's `research.md` |

A check states a defect unless it declares the optional field `kind`, whose
one allowed value is `inventory`. A check of kind `inventory` states no
defect: it lists a use the code makes, which a reader plans from, and its
results go in the report's `inventory` list, never in `findings`. Its
`statement` says what is listed, in one sentence, as an entry would read,
and its `rationale` why the listing matters: what a reader plans from it.
It carries no `severity`, which measures how bad a defect is, and one that
does is refused; a check without `kind` keeps `severity` required. Its
`evidence`, `references` and `findings` are a defect check's, and the
sentences below on unresolved cases and version gates apply to it as
written.

`references` and `findings` sit side by side. `findings` names the research
the check rests on, by the ids the findings file gives it, never prefixed with
the module id, since a finding id is unique only within its module.
`references` keeps the URL in reach of the agent running the check, which
reads `module.yaml` and not the findings file, and it may be a deeper link
than the finding's source records.

The `evidence` field is the check's verification rule: a finding that cannot
show it is not reported. It keeps every form, the code shape that makes a
place a candidate, and may leave a long condition to a part of a guidance
file, named as `file.md#part`, as *Guidance files* says. A part it names is
part of it. The severity scale is the report schema's, mapped to
SARIF levels there.

A case a check's `evidence` names as unresolved is recorded in the report's
`unresolved` list, with the reason it could not be decided: it is never
reported as a finding, and never read as a pass.

A check whose verdict depends on a tool's version names, in its `evidence`,
where that version is read and what is reported when it cannot be read; a
case it cannot decide is named as unresolved, and goes in `unresolved`.

## The findings file

`research.md` is the module's own research: the findings its checks rest on,
with their sources. A module carries its research with it and depends on no
research held anywhere else. Its YAML frontmatter holds two lists:

- `sources`: each with an `id`, a `title`, an http(s) `url` and a `date`,
  `YYYY-MM-DD`, the date the source was published or read. At least one.
- `findings`: each with an `id`, a `claim`, a `confidence` mark and the
  `sources` it cites by id. At least one.

The confidence mark says how far the cited sources carry the claim:

- `directional`: the sources point this way but do not settle it.
- `evidenced`: a source states or demonstrates it directly.
- `strong`: several independent sources, or a primary specification, agree.

That scale is about a research claim. It is distinct from a report finding's
`confidence`, which says how sure one run is of one detection.

Every finding is cited by at least one check's `findings`. A finding that
supports no check, such as one that only explains why a check is absent,
belongs in the prose body instead.

The body below the frontmatter is free prose: how the findings were reached,
and what they do not cover.

## The examples file

`examples.md` holds worked examples of the module's checks: one section per
check, so a reader can see each defect before judging a finding of it. It is
read on demand, when a check's `statement` or `evidence` leaves a case
unclear; the router does not load it with the checks, and no check names a
part of it.

- **One section per check id.** Each section's heading is a level-two
  heading holding the check's full id, `<module-id>/<name>`, and nothing
  else. Every
  check in `module.yaml` has a section, and every section names a check: the
  two agree in both directions, as checks and findings do. The sections
  follow the checks' order in `module.yaml`, so a reader who knows where a
  check sits finds its example in the same place.
- **A bad and a good example in each section.** The bad example shows the
  defect the check's `statement` names and satisfies its `evidence`. The
  good example is the nearest correct version, and does not trigger the
  check. Each is introduced by a line reading `**Bad.**` or `**Good.**`, so
  no heading repeats between sections, and is short, usually one code block.
- **A listed and an unlisted example for a check of kind `inventory`.** It
  states no defect, so its section shows a use its `statement` lists,
  introduced by `**Listed.**`, and the nearest one it does not list,
  introduced by `**Not listed.**`, never a bad and a good one.
- **Examples are invented for the purpose.** They quote no real codebase and
  no private material, and they follow the module's link rule: no link out
  of the module and no home path.

A heading inside a fenced code block is code, not a section. Every module
carries the file: a module without it is refused, as one without
`research.md` is.

## Guidance files

A guidance file holds the conditions of a module's checks that are too long to
read beside the forms they decide, and the ones that several checks share. It
is a Markdown file beside `module.yaml`, named for what it holds, such as
`token-rules.md`. Most modules need none.

- **A check keeps its forms; a long condition moves.** A reviewer who has only
  the check must still find every place that could show the defect, so a form
  never stands in a guidance file alone. The check says in a few words what a
  moved condition is about, names the part that holds it, and says that a place
  is decided only after the parts it names are read.
- **A part is a level-two heading** holding a kebab-case id and nothing else,
  which stands once in its file, such as `## declared-starts`.
- **A check names a part in its `evidence`**, in backticks, as
  `token-rules.md#declared-starts`. A part names another part of its own file
  as `#declared-starts`. What a part names belongs to every check that reaches
  it. A sentence that sends the reader away from a part does not write its
  name so, and the text before a file's first part names none.
- **Every name leads somewhere, and every part is reached.** A check names
  only files and parts the module holds; each part is named by a check, or by
  a part that a check reaches; and no guidance file goes unnamed.
- **The file is opened when a check needs it**: at the first place in the code
  that shows what the check describes, before that place is kept or dropped.
  The subagent that verifies candidates is given its path.
- **`evidence` that holds a list is written `|-`**, which keeps its lines.

A condition read from a part carries the same force as one in the `evidence`.
That holds for an unresolved case and for a version gate too: where the version
is read may stand in a part the check reaches.

## How the contract is checked

A static contract suite in the authoring repository checks every module
against this document: each header field present with an allowed value, each
check with a rationale and an external reference, a findings file citing at
least one dated source, checks and findings linked both ways (each check's
`findings` naming only ids its `research.md` records, and each finding there
cited by some check), an examples file with a section for each check, in
the checks' order, and none for anything else, each guidance file and part
that a check names present, each part id kebab-case and written once in its
file, no part that no check reaches and no guidance file that no check names,
no link out of the module and no home path, unique module and check ids, an
index that matches the directories both ways, and each check whose `evidence`,
read with the parts it reaches, names a version gate naming where the version
is read and what is reported when it cannot be read.
