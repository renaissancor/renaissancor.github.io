# SQL Clients and Read-Only Guards

## Without a commercial IDE, use one free client per engine

When a universal commercial IDE is not available, a set of free single-engine clients works
better than one replacement, because a production window then never looks like a lab one:

| Job | Client | Licence |
|---|---|---|
| Production MySQL, read-only queries | DBeaver Community | Apache 2.0 |
| Everyday MySQL | Sequel Ace (macOS) | MIT |
| Postgres, learning and administration | pgAdmin 4 | PostgreSQL licence |
| Agents and scripts | plain `psql` / `mysql` | — |

pgAdmin is a good *learning* tool: an ERD, server dashboards, a log viewer and role screens are
all one click away. Postico is the nicer native browser but needs a paid licence for work.

mycli and pgcli are terminal clients for people (autocomplete, colours). For agents the plain
clients are better: `psql -A -t -c` and `mysql --batch -e` print stable plain text, while the
friendlier tools open a pager that can hang a non-interactive shell.

## The grant is the real read-only guard; session settings are not

Every client-side read-only switch lives in the session: Postgres
`default_transaction_read_only = on`, MySQL `SET SESSION TRANSACTION READ ONLY`, a client's
"read-only connection" checkbox. Any of them can be turned off by the same session. Only an
account whose `SHOW GRANTS` lists `SELECT` alone cannot write.

Keep the session settings anyway — they stop mistakes, not people. And note what a broad
`GRANT SELECT ON *.*` does *not* limit: it reads every schema, so when copying data the column
list is the only privacy control.

## A "Production" mode that disables auto-commit can hurt a live MySQL server

Some clients' production profile turns auto-commit off. Then a plain `SELECT` opens a
transaction that stays open until you commit, and the tables it touched keep a metadata lock;
the live application's next `ALTER TABLE` waits behind it. On a live server, auto-commit with a
read-only session is the safer setting.

**Open:** whether a `READ ONLY` transaction in MySQL still holds metadata locks on the tables
it read until it ends.
