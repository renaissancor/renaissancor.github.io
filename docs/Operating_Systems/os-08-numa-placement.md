---
title: "NUMA Placement for a Memory-Bound Server"
tags: [numa, cpuset, hyperthreading, docker, cgroups, measurement]
---

# NUMA Placement for a Memory-Bound Server

## Pinning to one NUMA node made a memory-bound scan server slower

The intuition: keep every thread on one NUMA node and its memory stays local, so scans run faster. Measured, it went the other way.

Setup: a 2-socket host with 4 NUMA nodes, each 24 cores / 48 hardware threads and about 251 GB. An in-memory DuckDB server (48 threads, about 92 GB of uncompressed columnar tables) answered the same batches of dashboard queries, five rounds with a fresh date window each, order alternated. One copy was pinned to node 0's 48 hardware threads; the other had a plain 48-CPU quota and could run anywhere.

| Batch | Pinned to one node | Unpinned, 48-CPU quota |
| --- | --- | --- |
| 24 queries | 2.42 s | 2.12 s |
| 25 queries | 1.36 s | 1.12 s |
| 15 queries | 0.92 s | 0.98 s |

Medians. Unpinned was 12–18% faster on the heavy batches and the same on the light one.

Two reasons, inferred rather than measured. Pinned, 48 threads share 24 physical cores, and hyperthread siblings add little to a scan that waits on memory. And locality was never complete: the node had too little free memory, so 40% of the tables landed on other nodes anyway. Unpinned, memory spread over all four nodes and all four memory controllers, and the threads over more cores.

Two placement controls that are easy to confuse: a CPU quota (`cpus` in Docker, a CFS time budget) says how much, a cpuset says where. Neither reserves the CPUs; other processes still run there.

**Open:** split the gain — 24 threads on 24 pinned cores against 48 pinned threads — and repeat with a node that has room for all the memory.
