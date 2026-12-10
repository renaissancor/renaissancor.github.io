---
title: "DELETE and Space Reclamation"
---

# DELETE and Space Reclamation

## `DELETE` frees no disk on either engine, and the LSM is the one that eventually gives it back

Delete 90% of a 100GB table and check disk usage ten seconds later. Both engines are using **more** disk than before, not less.

Postgres has three states, and they are easy to collapse into two:

1. **After `DELETE`, before vacuum.** The tuple is entirely still on the page, flagged dead via `xmax`, because MVCC owes it to any older transaction still running. Index entries remain. Every affected page is dirtied and written, and the deletes go to WAL. Table file unchanged, total disk up.
2. **After (auto)vacuum.** Dead tuples and their index entries are removed, and the space becomes reusable **by that table, in those pages**. The file does not shrink — `VACUUM` truncates only if the free space happens to sit at the physical end, which after a scattered delete it does not.
3. **After `VACUUM FULL`, `CLUSTER`, or `pg_repack`.** The table is rewritten into a new smaller file and the space returns to the OS. `VACUUM FULL` takes an `ACCESS EXCLUSIVE` lock and needs room for a second copy; `pg_repack` is the online equivalent.

Autovacuum reaches stage 2 and stops. Nothing reaches stage 3 on its own.

An LSM engine writes one **tombstone** per deleted key — a WAL append and a memtable insert, the fastest write path either engine has. Every original SSTable is untouched, because SSTables are immutable, so disk usage rises here too. Compaction later merges the levels, drops keys that have a tombstone above them, writes smaller files and unlinks the old ones, and the space genuinely comes back. A tombstone can only be discarded once it reaches the bottom level, or an older version underneath resurrects.

Hence the inversion: the append-only engine that never deletes anything ends at about 10GB, while the in-place engine that deletes properly ends with a 100GB file holding 10GB of live data.

## The reason is stable addresses, not laziness

Compaction rewrites files wholesale, so shrinking is free — you simply write a smaller file. Postgres cannot, because index leaves hold a `ctid`, a physical (page, offset) address. Relocating live rows to close gaps would break every pointer aimed at them, so reclamation means rewriting the table *and* all its indexes.

**Stable addresses buy predictable reads and cost cheap reclamation. Immutability costs write amplification and buys free reclamation.** Same coin, both sides.

This is not a Postgres quirk. InnoDB is clustered and behaves identically: `DELETE` sets a delete-marked flag, old versions go to the undo log, and a background **purge** thread removes them later. Freed space is reusable within the page, empty pages return to the tablespace free list, and the `.ibd` file does not shrink — `OPTIMIZE TABLE` is the rebuild. Historically, with `innodb_file_per_table=OFF`, `ibdata1` could only ever grow, and dump-and-reload was the only escape.

One qualification worth not over-learning: stage-2 space is not wasted if the table grows again, since it simply gets refilled. This only bites on a large one-time deletion where you actually want the disk back.

## Read cost during that window inverts too

A point read of a deleted key is **cheap** on an LSM — the tombstone is recent, so it sits high in the levels behind a Bloom filter, and the old data is never reached. It is **expensive** on Postgres before vacuum: full descent, `ctid`, heap fetch, visibility check, and zero rows returned. You pay the complete cost of a successful lookup for nothing.

Range scans reverse it. Scanning a range that is mostly tombstones means reading and skipping every one of them, a known production pathology — Cassandra will abort a query that crosses a tombstone threshold.

## Measured, and the index was the surprise

Postgres 16, defaults, `autovacuum_enabled = off` on the table. One million rows of `(id int primary key, payload text)` — roughly 97 bytes per row in the heap, 21 in the index.

| stage | heap | index | live | dead |
|---|---|---|---|---|
| baseline, 1M rows | 97 MB | 21 MB | 1,000,000 | 0 |
| after `DELETE WHERE id%10<>0` | **97 MB** | 21 MB | 100,000 | 900,000 |
| after `VACUUM` | **97 MB** | 21 MB | 100,000 | **0** |
| refill 900k rows, ids `i+2000000` | 97 MB | **41 MB** | 1,000,000 | 0 |
| refill 900k rows, ids into the gap | 97 MB | **21 MB** | 1,000,000 | 0 |
| after `VACUUM FULL` (190k rows) | 18 MB | 4192 kB | 190,000 | 0 |

`VACUUM` reclaimed 900,000 dead tuples and the file size did not change by a byte. Only `VACUUM FULL` returned anything to the operating system.

The unexpected result is in the last two refills. Both insert 900,000 rows into the vacancies; both leave the heap at exactly 97 MB. But refilling with *higher* keys nearly doubles the index, and refilling with the deleted keys does not touch it.

Two mechanisms combine. The delete left one live entry in every ten, so no btree page emptied completely — and Postgres recycles only a fully empty btree page, never merging underfull ones. All 21 MB stayed allocated at about 10% occupancy. Then keys `2000001..2900000` sort past the entire existing range, so they demand new pages at the right edge of the tree. The free space existed; it was in the wrong place.

**Heap free space is location-agnostic — the free space map will hand a 90%-empty page to any row. Index free space is location-bound, because a key must go where it sorts.** The stable-address constraint, measured.

This is an ordinary production shape rather than a contrived one: a time-series table that deletes old rows and inserts monotonically increasing ids will bloat its index indefinitely while the heap looks healthy. It is why `REINDEX` exists separately from `VACUUM`.


**Open:** does the index bloat survive a non-monotonic key (uuid, hash)? Prediction: no, since new keys scatter into existing pages — but that is a guess. And confirm in the source that Postgres btree never merges underfull pages, rather than inferring it from one result. Original measurement plan, now done — `pg_total_relation_size` before a 90% delete, after it, after `VACUUM`, and after `VACUUM FULL`, expecting a change only at the last step.

## The read side: merge-on-read deletes cost every scan until compaction, and they cost more than decompression

Tombstones make deletes cheap to write and expensive to read. Iceberg's merge-on-read is the same trade on a lakehouse: a positional delete file marks rows as gone, and every reader opens the data files *and* the delete files and drops the marked positions, on every query, until compaction rewrites the data.

A daily batch that reloads a day by appending a fresh copy and masking the old one with a delete file doubles the rows each scan touches. One weekday of an event table, 7.3 M live rows: two identical data files (63 row groups, 213 MB ZSTD each) plus a delete file covering the whole first file. Decoding five columns (`count(*), sum(hash(...))`) in DuckDB 1.5 on 64 threads, files already cached in RAM:

| Read | Time |
| --- | --- |
| Both data files directly with `read_parquet`, 14.6 M rows, no deletes | 0.1 s |
| The same files through the Iceberg scan, with the delete file | 20–22 s |

Decompressing *twice* the data took 0.1 s; the delete-aware scan took 200 times longer, and only 18–22 of 64 cores were busy. Across the table, 59% of stored rows were marked deleted. In the slowest query, the scans took 67 s of the total and every join, group and sort together took under 2 s.

A remote-file cache does not help here: it holds the compressed bytes, so it removes only the download (76 s → 41 s on the second run, 1.8 GB → 0.7 MB received). Copying the live rows into in-memory tables once (270 M rows, about 2 minutes, 30 GB) took the same query to 0.5 s, because the copy is the one scan that pays for the deletes.

**Open:** why the positional-delete scan is this slow and this serial — loading the delete file per data file, one thread per file, or the scan itself — and whether compaction alone brings direct reads near the 0.1 s case.

## The same scans also run past the engine's memory limit

A DuckDB `memory_limit` bounds the buffer manager, not the process. Four delete-file Iceberg scans at once, with `memory_limit` at 16 GB inside a 24 GB container, took the process to 24.4 GB, all of it anonymous memory: no spill files, no page cache, and DuckDB never spilled because by its own count it was under the limit. The container's cap killed the server, twice in a few minutes of real traffic. Memory fell back to 1.5 GB after the queries, so it is transient, not a leak.

Lowering the engine limit therefore does not reliably prevent the kill. Fewer concurrent scans, a larger cap, or not scanning per query do.

**Open:** what allocates outside the buffer manager during a delete-file scan, and whether plain `read_parquet` of the same files does the same.

## The in-memory copy is about 7× the bytes downloaded

Loading every table a dashboard reads into DuckDB's in-memory database fetches, per Parquet file, the footer and then only the needed columns' chunks by HTTP range request, plus the delete files whole. Rows masked by delete files are still fetched, then dropped. The live rows are stored in DuckDB's own columnar layout, uncompressed by default for an in-memory database.

| Full load, three runs | Value |
| --- | --- |
| Received from the object store | 13.6 GB |
| Resident in RAM | 92–96 GB |
| Time | 216–245 s, about 60 MB/s |

Thread count barely moved it (48 threads 216–245 s, 64 threads 239–260 s): the load is bound by the Iceberg read, like the queries were.

**Open:** what `ATTACH ':memory:' (COMPRESS)` saves in RAM and costs per query.
