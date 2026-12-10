---
sources:
  - id: pg-isolation
    title: "PostgreSQL documentation: Transaction Isolation"
    url: https://www.postgresql.org/docs/current/transaction-iso.html
    date: 2026-12-03
  - id: pg-consistency
    title: "PostgreSQL documentation: Data Consistency Checks at the Application Level"
    url: https://www.postgresql.org/docs/current/applevel-consistency.html
    date: 2026-12-03
  - id: pg-transactions
    title: "PostgreSQL tutorial: Transactions"
    url: https://www.postgresql.org/docs/current/tutorial-transactions.html
    date: 2026-12-03
  - id: pg-commit
    title: "PostgreSQL documentation: COMMIT"
    url: https://www.postgresql.org/docs/current/sql-commit.html
    date: 2026-12-03
  - id: pg-constraints
    title: "PostgreSQL documentation: Constraints"
    url: https://www.postgresql.org/docs/current/ddl-constraints.html
    date: 2026-12-03
  - id: mysql-locking-reads
    title: "MySQL 8.4 Reference Manual: Locking Reads"
    url: https://dev.mysql.com/doc/refman/8.4/en/innodb-locking-reads.html
    date: 2026-12-03
  - id: mysql-isolation
    title: "MySQL 8.4 Reference Manual: Transaction Isolation Levels"
    url: https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html
    date: 2026-12-03
  - id: sqlite-transactions
    title: "SQLite documentation: Transaction"
    url: https://www.sqlite.org/lang_transaction.html
    date: 2026-12-03
  - id: sqlite-many-queries
    title: "SQLite documentation: Many Small Queries Are Efficient In SQLite"
    url: https://www.sqlite.org/np1queryprob.html
    date: 2026-12-03
  - id: django-expressions
    title: "Django 6.1 documentation: Query Expressions"
    url: https://docs.djangoproject.com/en/stable/ref/models/expressions/
    date: 2026-12-03
  - id: django-querysets
    title: "Django 6.1 documentation: QuerySet API reference"
    url: https://docs.djangoproject.com/en/stable/ref/models/querysets/
    date: 2026-12-03
  - id: django-transactions
    title: "Django 6.1 documentation: Database transactions"
    url: https://docs.djangoproject.com/en/stable/topics/db/transactions/
    date: 2026-12-03
  - id: django-optimization
    title: "Django 6.1 documentation: Database access optimization"
    url: https://docs.djangoproject.com/en/stable/topics/db/optimization/
    date: 2026-12-03
  - id: django-fetch-modes
    title: "Django 6.1 documentation: Fetch modes"
    url: https://docs.djangoproject.com/en/stable/topics/db/fetch-modes/
    date: 2026-12-03
  - id: sqlalchemy-versioning
    title: "SQLAlchemy 2.0 documentation: Configuring a Version Counter"
    url: https://docs.sqlalchemy.org/en/20/orm/versioning.html
    date: 2026-12-03
  - id: sqlalchemy-session
    title: "SQLAlchemy 2.0 documentation: Session Basics"
    url: https://docs.sqlalchemy.org/en/20/orm/session_basics.html
    date: 2026-12-03
  - id: sqlalchemy-loading
    title: "SQLAlchemy 2.0 documentation: Relationship Loading Techniques"
    url: https://docs.sqlalchemy.org/en/20/orm/queryguide/relationships.html
    date: 2026-12-03
  - id: prisma-transactions
    title: "Prisma ORM 7 documentation: Transactions"
    url: https://www.prisma.io/docs/orm/v7/prisma-client/queries/transactions
    date: 2026-12-03
  - id: prisma-8-transactions
    title: "Prisma ORM 8 documentation: Transactions"
    url: https://www.prisma.io/docs/orm/prisma-client/queries/transactions
    date: 2026-12-03
  - id: prisma-query-optimization
    title: "Prisma ORM 7 documentation: Query optimization"
    url: https://www.prisma.io/docs/orm/v7/prisma-client/queries/advanced/query-optimization-performance
    date: 2026-12-03
  - id: postgrest-transactions
    title: "PostgREST documentation: Transactions"
    url: https://docs.postgrest.org/en/stable/references/transactions.html
    date: 2026-12-03
  - id: supabase-api
    title: "Supabase documentation: Data REST API"
    url: https://supabase.com/docs/guides/api
    date: 2026-12-03
  - id: psycopg-transactions
    title: "Psycopg 3 documentation: Transactions management"
    url: https://www.psycopg.org/psycopg3/docs/basic/transactions.html
    date: 2026-12-03
  - id: node-postgres-transactions
    title: "node-postgres documentation: Transactions"
    url: https://node-postgres.com/features/transactions
    date: 2026-12-03
  - id: go-transactions
    title: "Go documentation: Executing transactions"
    url: https://go.dev/doc/database/execute-transactions
    date: 2026-12-03
  - id: typeorm-transactions
    title: "TypeORM documentation: Transactions"
    url: https://typeorm.io/docs/transactions
    date: 2026-12-03
  - id: graphql-performance
    title: "GraphQL documentation: Performance"
    url: https://graphql.org/learn/performance/
    date: 2026-12-03
  - id: pgx
    title: "pgx v5 package documentation"
    url: https://pkg.go.dev/github.com/jackc/pgx/v5
    date: 2026-12-03
findings:
  - id: written-back-values-lose-updates
    claim: >-
      When two threads each read a field, change it in code and save it, the
      second saves a result based on the old value and the first one's change
      is lost. A change the database works out itself uses the value stored at
      the time of the write, so nothing is lost.
    confidence: strong
    sources: [django-expressions, mysql-locking-reads]
  - id: plain-reads-hold-nothing
    claim: >-
      A plain `SELECT` does not stop another transaction changing the rows it
      read, even inside a transaction. PostgreSQL's default level is read
      committed and MySQL's is repeatable read, and both leave this open. A
      locking read blocks changes to the rows it returns until the transaction
      ends. PostgreSQL's serializable level needs no such lock, provided the
      writes and the reads that matter all use it, and its repeatable read
      refuses to update a row changed since the snapshot. SQLite refuses the
      write of a transaction whose read is out of date.
    confidence: strong
    sources:
      - pg-isolation
      - pg-consistency
      - mysql-locking-reads
      - mysql-isolation
      - sqlite-transactions
  - id: conditional-writes-detect-change
    claim: >-
      An update that also matches on the version read changes no row when
      another transaction got there first. The code learns of the conflict
      from the count of rows changed. Prisma's documentation uses this to stop
      a seat being booked twice, and SQLAlchemy's version counter raises an
      error.
    confidence: strong
    sources: [prisma-transactions, sqlalchemy-versioning]
  - id: only-a-constraint-stops-duplicates
    claim: >-
      `get_or_create` and `update_or_create` can insert several copies of a
      row when run at once, unless the database enforces that the columns are
      unique. A unique constraint does, though by default PostgreSQL still
      allows copies that hold a null in one of its columns.
    confidence: strong
    sources: [django-querysets, pg-constraints]
  - id: transactions-are-all-or-nothing
    claim: >-
      A transaction joins several steps so that if something goes wrong
      partway, none of them takes effect. Without one, each statement commits
      by itself.
    confidence: strong
    sources: [pg-transactions, go-transactions]
  - id: clients-differ-in-when-they-commit
    claim: >-
      Whether two writes share a transaction depends on the client. Django
      commits each query at once unless a transaction is active, and PostgREST,
      which Supabase's REST API is built on, gives each request its own. A
      Psycopg connection and a SQLAlchemy session keep one transaction open
      until they commit, and a Prisma nested write is one transaction.
    confidence: strong
    sources:
      - django-transactions
      - postgrest-transactions
      - supabase-api
      - psycopg-transactions
      - sqlalchemy-session
      - prisma-transactions
  - id: a-transaction-belongs-to-one-connection
    claim: >-
      A transaction covers only the statements sent through its own connection.
      Those sent through the pool or the shared client run outside it and
      commit by themselves. The documentation of node-postgres, Go, TypeORM and
      Prisma each warns against it.
    confidence: strong
    sources:
      - node-postgres-transactions
      - go-transactions
      - typeorm-transactions
      - prisma-8-transactions
  - id: a-normal-exit-commits
    claim: >-
      Django's `atomic` block and Prisma's transaction callback commit when
      they end normally and roll back when an exception leaves them, so a
      failure caught inside is hidden from them. In PostgreSQL a failed
      statement aborts the transaction and a later `COMMIT` saves nothing.
    confidence: strong
    sources:
      - django-transactions
      - prisma-transactions
      - prisma-8-transactions
      - pg-commit
  - id: queries-in-a-loop-cost-a-round-trip-each
    claim: >-
      A query run in a loop can become many queries where one was needed, each
      a message to the server and back. Django and Prisma both document one
      query for the set, and bulk methods for writes. SQLite runs inside the
      program's own process, where many small queries are not a problem.
    confidence: strong
    sources:
      - django-optimization
      - prisma-query-optimization
      - graphql-performance
      - sqlite-many-queries
  - id: some-queries-are-sent-together
    claim: >-
      A pgx `Batch` sends its queries to the server at once. DataLoader
      collects requests made close together into one, and Prisma 7 does the
      same for `findUnique` calls made in the same tick, but not for
      `findMany`.
    confidence: strong
    sources: [pgx, graphql-performance, prisma-query-optimization]
  - id: relations-load-on-first-use
    claim: >-
      SQLAlchemy loads a relation when it is first read unless told otherwise,
      and Django does so by default, so reading one on each of N objects costs
      N more queries. Both can load it for all the objects at once. SQLAlchemy
      does not load again what the session already holds.
    confidence: strong
    sources: [sqlalchemy-loading, django-fetch-modes]
---

# Database access: findings behind the checks

Researched 2026-12-03, from each database's own documentation first, then the
documentation of the clients the triggers name. Each `date` is the day the page
was read. Prisma ORM 8 is the current documentation and a release candidate, so
the version 7 pages are cited beside it.

Judgements the sources do not settle:

- **A transaction alone does not clear a read followed by a write.** At
  PostgreSQL's and MySQL's default levels another run can still change the row.
  The checks ask whether the read is held, and the header of `module.yaml` says
  what holds one.
- **Undoing the first write in code does not make two writes one.** No page
  read says so. It follows from the PostgreSQL tutorial's case of a system
  failure between the two, when no code is left to undo anything.
- **An exception caught in PostgreSQL is not partial work.** Once a statement
  has failed there, the whole transaction is lost, which is another defect.
  A failure outside the database still leaves the transaction able to commit.

## The triggers

The library reads Python, TypeScript and Go, so the triggers name relational
database clients for those three:

- **Python:** SQLAlchemy, SQLModel, Django, Peewee, Tortoise ORM, Psycopg,
  asyncpg, PyMySQL, mysqlclient, aiosqlite, Supabase and the standard
  library's `sqlite3`.
- **TypeScript and JavaScript:** Prisma, Supabase, Drizzle, TypeORM, Sequelize,
  MikroORM, Kysely, Knex, node-postgres, pg-promise, Postgres.js, mysql2,
  better-sqlite3 and sqlite3.
- **Go:** pgx, pq, the MySQL driver, two SQLite drivers, sqlx, GORM, ent and
  Bun.

A package may be written with capitals in a Python manifest, so the common
spellings are listed too. `schema.prisma` loads the module for a Prisma client
in any language.

The Python clients are looked for twice: in a dependency file, and as an
import in a `.py` file or a notebook cell. A Python project can reach a
database while declaring no dependency at all, but its code cannot avoid
importing the client, and the standard library's `sqlite3` is in no dependency
file, so only its import can name it. An import entry names what code imports:
`MySQLdb` for mysqlclient, `tortoise` for Tortoise ORM, and both `psycopg` and
`psycopg2`, since the second is not a submodule of the first.

The built-in SQLite modules of the JavaScript runtimes, Node's `node:sqlite`
and Bun's `bun:sqlite`, are looked for as imports too, since no `package.json`
names a runtime's built-in, so only the code's import can name it. Their
entries are `javascript:node:sqlite` and `javascript:bun:sqlite`, read in any
JavaScript or TypeScript source file.

The Prisma markers also match a MongoDB project, which no check judges: Prisma
names the database in the schema's `datasource` block, and neither marker reads
it. They are kept because a marker on the schema's provider would miss a
relational project whose schema has another name or sits in several files, as
Prisma allows, and a skipped module reads like a clean result.

Left out:

- **A file name such as `db.py`**, which says too little to stand in for a
  client.
- **MongoDB, DynamoDB, Firestore and Redis clients.** Their transactions and
  their queries follow other rules, and none of the sources covers them.
- **SQL Server and Oracle clients**, whose isolation levels were not read.

What the triggers still miss:

- **A client loaded without an import statement**, through `importlib` or
  `__import__` with a computed name, or code run from a string.
- **A client named only in a dependency file the triggers do not read**, such
  as `setup.py`, `setup.cfg` or a `Pipfile`, with no `.py` file or notebook
  importing it.
- **A JavaScript or TypeScript client loaded through a computed specifier**,
  such as `require(name)` or `import(name)` with a name built at run time,
  since only a string-literal specifier names what is loaded.
- **A client imported only in a Vue or Svelte component's `<script>` block**,
  since the import trigger reads JavaScript and TypeScript source files, and a
  component file is neither.

## What this does not cover

- **A database write and a message published beside it**, a defect of
  messaging.
- **Schema migrations**, which are a subject of their own.
- **A serializable transaction that is never retried.** It fails with an error,
  so nothing is lost unseen.
- **A transaction held open during a slow call to another service.** It makes
  other runs wait, and leaves no data wrong.
- **A save that writes back columns the code never changed.** It can undo
  another run's change, but whether an ORM does it depends on its settings.
- **A design document.** The defects show in code, and a design seldom says
  enough to tell.
