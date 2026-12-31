# Skills

Agent skills for Claude Code and Codex, in families by workflow: turning work
into tracked tasks and running them, keeping documentation honest against the
code, the daily loop of committing, handing off, and cleaning up, keeping a
research base, and evaluating software.

A skill is a folder of instructions an agent loads when a task matches it. It
does not run code on its own or change how the agent is configured; it tells the
agent how to do one job carefully, and it is inert until something invokes it.

## Layout

One directory per skill, under a subtree per runtime:

```text
skills/
├── claude/
│   └── <skill>/        # SKILL.md + references/, scripts/, assets/
└── codex/
    └── <skill>/        # same SKILL.md, plus agents/openai.yaml
```

Both subtrees hold the same skill bodies. They differ only in the frontmatter
and sidecar metadata each runtime expects, so install from the one that matches
your agent rather than cloning the repo wholesale.

## Installing

Copy the skill directory you want into your runtime's skills directory:

```bash
# Claude Code
cp -r claude/<skill> ~/.claude/skills/<skill>

# Codex
mkdir -p ~/.agents/skills
cp -r codex/<skill> ~/.agents/skills/<skill>
```

For Claude Code, `~/.claude/skills/` makes a skill available everywhere;
`<project>/.claude/skills/` scopes it to one repository. Copy the whole
directory — `references/`, `scripts/`, and `assets/` are part of the skill, and
a `SKILL.md` on its own will fail partway through.

For Codex, `~/.agents/skills/` makes a skill available everywhere;
`<repo>/.agents/skills/` scopes it to one repository, and Codex before 0.95.0
reads only `~/.codex/skills/`, which later versions still read for
compatibility.

Every skill triggers on description match, so you can simply describe the job
("audit the task board", "write a handoff"). The two exceptions are **commit**
and **close-out**, which are deliberately invocation-only — call them as
`/commit` or `/close-out` in Claude Code and `$commit` or `$close-out` in Codex,
so neither fires on its own against a live working tree.

## The skills

### Task board

A file-based task board that lives in the repository, so the plan and the code
travel together and survive losing a session. Start with **task-board-init**;
the rest operate on the board it creates.

| Skill | What it does |
| --- | --- |
| `task-board-init` | Create a board, or adopt scattered planning docs into one |
| `to-task` | Write a grounded, self-contained task spec onto the board |
| `task-interview` | Grill a draft task until its open questions become decisions |
| `focused-implementation` | Take one scoped task to done, in tested slices |
| `orchestrate-implementation` | Group several non-interfering tasks and run them together |
| `supervise-implementation` | Work the board in gated tranches, leasing tasks to fresh workers |
| `tranche-gate` | Analyse a closed tranche or any batch of agent commits, clean it up, and report |
| `to-follow-on` | Carve work off an in-flight task into its own task |
| `task-board-triage` | Reconcile board state with what the repo actually shows |
| `precedent-register-init` | Create a register for the rulings you want agents to reuse |
| `precedent-register-collect` | Carry rulings that apply elsewhere into one central register |
| `precedent-register-digest` | Load a repository's standing rulings into every session |

### Diataxis documentation

Restructure and maintain documentation under the
[Diataxis](https://diataxis.fr) framework, treating existing docs as something
to migrate with an audit trail rather than rewrite. **diataxis-manage-docs**
diagnoses which of the others a repository needs.

| Skill | What it does |
| --- | --- |
| `diataxis-manage-docs` | Diagnose doc maturity and route to the right phase |
| `diataxis-migrate-docs` | Migrate legacy docs into Diataxis, preserving coverage |
| `diataxis-audit-docs` | Check migrated docs for drift, gaps, and coverage |
| `diataxis-update-docs` | Sync docs with shipped behavior since a baseline |
| `diataxis-create-docs` | Write a new page, or bootstrap docs for a sparse repo |
| `diataxis-render-docs` | Render Diataxis Markdown docs as interactive HTML pages |

### Daily workflow

Independent of the other families. Each is useful on its own except
**handoff** and **resume-handoff**, which are the two halves of one cycle —
one writes the document at a context boundary, the other picks it up on the
far side. **close-out** composes three of the others — typed bare it runs
**pause-check** to propose the next agenda, then **post-creation-audit**, then
**handoff** — so install it alongside all three.

| Skill | What it does |
| --- | --- |
| `close-out` | Land the session, then hand off, in one invocation |
| `commit` | Split the working tree into clean, revertible commits |
| `handoff` | Write a handoff doc a fresh session can resume from |
| `pause-check` | Judge whether to keep going or pause at a clean boundary |
| `post-creation-audit` | Test, document, clean up, and land a block of work |
| `resume-handoff` | Resume from a handoff: verify, check in, then act |
| `spike` | Throwaway prototype in scratch space to answer one question |
| `working-conventions` | Standing checks before heavy runs, installs, questions, helpers, tests, and commits |

### Research base

Keep research in the repository as a base with declared layers: private raw
sources, committed findings that cite them, and a generated index. Start with
**research-base-init**; the others work on the base it sets up.

| Skill | What it does |
| --- | --- |
| `research-base-init` | Adopt or create a research base in a repository |
| `synthesize-research` | Turn raw sources into cited, confidence-marked findings and ideas |
| `research-base-audit` | Re-verify a base's living claims against their authorities |
| `capture-knowledge` | File one item learned in a session into a central knowledge base |

### Software evaluation

Evaluate code or a design, then decide what to do about it. The two are halves
of one cycle: **evaluate-software** writes a report of verified findings, and
**advise-from-evaluation** turns that report into ranked advice. Neither
changes the code.

| Skill | What it does |
| --- | --- |
| `evaluate-software` | Evaluate code or a design against per-language and per-concept modules |
| `advise-from-evaluation` | Turn an evaluation report into ranked advisories |

### Interface design

Decide what an interface should be, raise its details, then build it to that
decision. They are separate jobs: **design-ui** frames the screen, sketches
three directions for you to pick from, and hands over a specification and one
mock-up, but never writes your project's code. **polish-ui** takes a page whose
design is decided, thinks through its details, and hands you the raised page
with a list of the faults still on it. **find-design-references** looks at real
designs for a style, a page, one detail or a whole site, and says what to take
from each. **ui-build-reference** is what the agent building it keeps at hand.

| Skill | What it does |
| --- | --- |
| `design-ui` | Decide what a page or screen should be, from three directions to a specification |
| `find-design-references` | Find real designs that answer a design question, and record what to take from each and why it fits |
| `polish-ui` | Raise the details of a decided page, repair its faults, and have a new critic compare the two versions |
| `ui-build-reference` | Patterns, an accessibility floor and page checks for building a decided design |

## Conventions these skills assume

Several skills encode opinions. They are stated in each skill's `references/`
so you can see and change them:

- **Commit format** — `type(topic): summary` over a four-type vocabulary
  (`fix`, `feat`, `test`, `chore`). Used by `commit` and
  `post-creation-audit`.
- **Authorship** — the commit convention defaults to recording no agent as
  author or co-author. It is a stated default with its reasoning, not a mandate;
  invert that section if your project requires AI-contribution disclosure.
- **Task frontmatter** — the board skills share one task schema and filing
  rule. Changing it means changing it for all of them.

Read the skill before installing it. These are instructions your agent will
follow on your repository, and they are short enough to review.

## About these bundles

The directories here are generated from a separate authoring repository, where
each skill is written once and projected onto both runtimes. That is why the
two subtrees are identical apart from frontmatter, and it means edits made
directly to a bundle here would be overwritten by the next publish — adjust
your installed copy instead.

## License

[MIT](LICENSE). Use, adapt, and redistribute these skills freely; keep the
copyright notice.
