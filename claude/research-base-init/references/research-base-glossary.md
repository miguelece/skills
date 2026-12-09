# The research base glossary

The words a research base's instructions use, each with a one-line gloss and a
pointer to the section that holds its rule. **An entry glosses and points; it
never states the rule.** The rule stays where the pointer leads, so a change
to it is made there once. Where one word means more than one thing, each sense
has an entry of its own.

A pointer names its owner in code, then the heading in italics. The owner is
`research-base-model.md`, which ships beside this file; `board-model.md`,
which the task-board skills carry; or a skill by name, meaning its `SKILL.md`.

A base can carry these entries in its own `README.md`: `scripts/index.py`
writes them between the glossary markers wherever the markers are present, as
*What is derived, and what is not* in `research-base-model.md` says.

## Terms

### research base

A directory of records inside the repository it serves, holding the material
its decisions are drawn from.

Rule: `research-base-model.md`, *The rule*.
Related: [layer](#layer), [index (generated)](#index-generated).

### layer

One directory of a base, declared in its `base.json`, holding records of one
kind.

Rule: `research-base-model.md`, *Declaring the layers*.
Related: [tracked and untracked layer](#tracked-and-untracked-layer),
[regime](#regime).

### tracked and untracked layer

Whether a layer's records are committed or kept private, an axis apart from
regime.

Rule: `research-base-model.md`, *Kind and tracking are independent axes*.
Related: [layer](#layer), [capture](#capture).

### regime

Whether a record describes a moment or claims the present.

Rule: `research-base-model.md`, *Two regimes, and they are not two content
types*.
Related: [living](#living), [frozen](#frozen).

### living

The regime of a record that claims the present.

Rule: `research-base-model.md`, *Living — the record claims the present*.
Related: [regime](#regime), [authority](#authority), [audit](#audit).

### frozen

The regime of a record that describes a moment.

Rule: `research-base-model.md`, *Frozen — the record describes a moment*.
Related: [regime](#regime), [living](#living).

### authority

What a living record names for an audit to re-verify it against.

Rule: `research-base-model.md`, *Citations, and which direction they are
pinned in*.
Related: [living](#living), [audit](#audit).

### audit

Re-verifying living records against their authorities.

Rule: `research-base-model.md`, *Audit means re-verification, not
reconciliation*; `research-base-audit`, *3. Re-verify each claim against its
authority*.
Related: [authority](#authority), [living](#living).

### finding

A record that claims something is true: the synthesis a base exists to
produce.

Rule: `synthesize-research`, *Procedure*.
Related: [idea](#idea), [digest (operation)](#digest-operation).

### idea

A decision record that proposes something to do and logs what became of it.

Rule: `research-base-model.md`, *Outflow: from evidence to decisions*;
`synthesize-research`, *Filing an idea*.
Related: [finding](#finding), [outflow](#outflow).

### outflow

The path from a base's evidence to the decisions it led to.

Rule: `research-base-model.md`, *Outflow: from evidence to decisions*.
Related: [idea](#idea), [finding](#finding).

### capture

One item a session files into a base's private layer, as input to a digest.

Rule: `capture-knowledge`, *2. Decide what is captured*.
Related: [undigested](#undigested), [digest (operation)](#digest-operation).

### undigested

A capture no digest has dealt with yet.

Rule: `research-base-model.md`, *What is derived, and what is not*.
Related: [capture](#capture), [decline](#decline).

### decline

A capture a digest set aside, named on the base's decline list.

Rule: `synthesize-research`, *When this applies*; `research-base-model.md`,
*What is derived, and what is not*.
Related: [undigested](#undigested), [digest (operation)](#digest-operation).

### digest (operation)

The pass that works through a base's undigested captures.

Rule: `synthesize-research`, *When this applies*.
Related: [digest (board kind)](#digest-board-kind),
[digest (precedent register)](#digest-precedent-register),
[capture](#capture).

### digest (board kind)

A task's `kind` that marks a ticket doing a digest.

Rule: `board-model.md`, *`kind` — ticket, spec or digest*.
Related: [digest (operation)](#digest-operation), [tranche](#tranche).

### digest (precedent register)

A generated summary of a repository's precedent register, loaded into every
session.

Rule: `precedent-register-digest`, *Install*; `board-model.md`, *The precedent
register*.
Related: [digest (operation)](#digest-operation).

### index (generated)

The tables of a base's records that a script writes into its `README.md`.

Rule: `research-base-model.md`, *What is derived, and what is not*.
Related: [layer](#layer), [research base](#research-base).

### tranche

A batch of board tickets a supervisor leases, integrates and closes together.

Rule: `supervise-implementation`, *Opening a tranche*.
Related: [lease](#lease), [gate (tranche gate)](#gate-tranche-gate).

### lease

One attempt at a ticket, handed to a worker within a tranche.

Rule: `supervise-implementation`, *Leasing*.
Related: [tranche](#tranche).

### gate (task field)

A task's `gate` field, naming whom the task waits on.

Rule: `board-model.md`, *`gate` — which person is this waiting on*.
Related: [gate (tranche gate)](#gate-tranche-gate).

### gate (tranche gate)

The review of a closed tranche's commits that comes before the owner's.

Rule: `tranche-gate`, *Gate a tranche*.
Related: [gate (task field)](#gate-task-field), [tranche](#tranche).
