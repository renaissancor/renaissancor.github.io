---
title: "io-uring-net-engine: Details"
---

# io-uring-net-engine: Details

## The hardest part: setting it up in the right order

Before the `io_uring` server can talk to a single player, it has to put itself together. It starts several threads (parts of the program that run at the same time), gives each one memory, and connects them. If that happens in the wrong order, a thread can reach for something that isn't there yet. Sometimes that crashes. Sometimes it goes wrong without any error, which is worse.

Besides the main thread, there are workers, which will look after players, and an acceptor, which will let new players in. They will hand things to each other through queues. The main thread keeps a control block for each of them, a small record of what that thread is doing.

At one point I stopped working on the project because of this. For every piece, I had to decide who uses it, where it's stored, when it's created, and who creates it.

### First: what lives where

| Kind of memory | In a few words | What I keep there |
|---|---|---|
| Read-only data (`.rodata`) | Part of the program file. Nobody can change it. | Fixed text, such as log messages. |
| Read-only after setup | Written by the main thread before the thread that uses it starts, then only read. My own rule; nothing enforces it. | Each thread's number and name, and the addresses of its queues. |
| The main thread's stack | The main function's own working memory. It outlives all the other threads. | The queues and the control blocks. |
| `.bss` | Memory that exists, filled with zeros, from the moment the program starts. | Nothing of mine yet. The queues are planned to move here when they get bigger. |
| Thread-local | Every thread gets its own copy, so there's nothing to share or lock. | Each thread's role (worker, acceptor or main), its working state, and the record of its own supply of memory for messages. |

Thread-local memory has a trap. The copy is created the first time a thread asks for it, so if the main thread asked for "the worker's state" by mistake, it wouldn't get the worker's copy. It would silently get a new, empty one. Now every thread is given a [role](https://github.com/renaissancor/io-uring-net-engine/blob/main/server-uring/src/detail/thread_role.h) first, and [asking for another role's state](https://github.com/renaissancor/io-uring-net-engine/blob/main/server-uring/src/worker_engine.cpp) stops the program.

### Then: when the queues appear

Threads will pass things to each other only through queues that have exactly one writer and one reader (SPSC: single producer, single consumer). With only one thread at each end, nobody has to wait for a turn, so a queue doesn't need a lock. All the queues together are the [mesh](https://github.com/renaissancor/io-uring-net-engine/blob/main/server-uring/src/mesh.h).

Each worker has two: one will bring it new players from the acceptor, and the other will report back when a player leaves.

A queue has to exist before the threads at either end of it. That gives this order, in [`main.cpp`](https://github.com/renaissancor/io-uring-net-engine/blob/main/server-uring/src/main.cpp):

1. Block the stop signals (Ctrl-C), so that only the main thread will receive them.
2. Create all the queues and the workers' control blocks, and give each worker the addresses of its queues.
3. Start the workers. Each one takes its role first, then creates its own thread-local memory and state, and only then says it's running. The main thread waits for all of them.
4. Give the acceptor its queue addresses and start it the same way. It will be the one sending players to the workers, so they have to be ready first.
5. Wait for a stop signal. Then stop the acceptor, and after it the workers.

The number of threads is [fixed when the program is compiled](https://github.com/renaissancor/io-uring-net-engine/blob/main/server-uring/src/roster.h), so the number of queues is known before it ever runs.

### Then: how each thread is controlled

The main thread never touches a worker's own state. It only sees the worker's [control block](https://github.com/renaissancor/io-uring-net-engine/blob/main/server-uring/src/thread_ctl.h), which says whether the thread is starting, running, finishing up or stopped. The main thread can ask a worker to stop, but only the worker can say that it has.

The first version had no "starting" state, and the first test hung. The stop request had arrived while the thread was still starting. The thread then marked itself as running, wiped out the request, and ran forever. Now a thread can only go from starting to running if nobody has asked it to stop in the meantime. [Notes from that day](https://github.com/renaissancor/io-uring-net-engine/blob/main/design-notes/2026-05-25-handle-engine-split.md)

The start-up and shutdown work today: the threads start in order and stop cleanly. The queues are in place, but nothing travels through them yet, and the workers and the acceptor have nothing to do until they're told to stop. There's also no plan for failure yet. If a worker never says it's running, the main thread waits forever.

## Why it's built this way

Players in the same place affect each other. If two of them grab the same item, somebody has to decide who was first. That part of a game server is hard to split between threads, so each room will belong to one worker.

That worker will read its players' messages straight from `io_uring`, apply them, and send the replies. I chose this to keep the delay low: a message won't have to wait in a second queue between a network thread and a game thread. I can't measure yet whether that pays off.

The price is that one room will never be able to use more than one processor core.

## Making the `epoll` server good first

If I compared `io_uring` with a lazy `epoll` server, `io_uring` would get credit for fixes that have nothing to do with it. So the `epoll` server had to get better first.

The biggest change was a mode that doesn't send each chat message the moment it arrives. It collects them and sends each player one bundle, 30 times a second. It isn't the default: I turn it on with two settings (`CHAT_TICK_MODE=coalesce` and `CHAT_TICK_HZ=30`).

![Bar chart of processor use at 300, 1,000, 3,000 and 10,000 simulated players. Bundling messages cuts it from 102% to 49% of a core at 3,000, but only to 98% at 10,000.](img/server-load-before-and-after-bundling.png)

At 3,000 connections, processor use fell from 102% to 49% of a core. That was still plain `epoll`.

It has a cost. Messages now wait for the next bundle, so up to 3,000 connections the median delay went from under 0.1 ms to 17–23 ms. At 10,000 connections, all the bundles go out in one burst, and the median went from 18–23 ms to 34–47 ms.

*Measured 2026-09-03. Server and clients on one PC (i5-13600K, WSL2, loopback), so no real network. Single-threaded server, no game logic, rooms of 10, 30 messages per second per connection, two passes of about 20 seconds. The chart shows the second pass, because the test tool rejected three of the four "right away" runs in the first. [Full write-up](https://github.com/renaissancor/io-uring-net-engine/blob/main/result-notes/2026-09-03-the-tick-budget-stage-c.md)*

A repeat of the bundled version on 2026-10-17 gave 35–38% at 3,000 connections instead of 49%. The numbers move between days, so when I compare the `epoll` and `io_uring` servers, I'll run them in the same session.

## What failed

**My load tester lied to me.** With one client process taking in 3 million messages per second, the median delay came out at 0.136 ms. With the same load split across three processes, it was 18.5 ms. The single client couldn't read fast enough, and that kept the queue I was trying to measure from ever building up. Heavy loads are now split across processes, and the tool rejects a run when it can tell the client got in the way. [Full write-up](https://github.com/renaissancor/io-uring-net-engine/blob/main/result-notes/2026-08-17-three-instrument-defects.md)

**Automated tests missed what typing found.** All of them passed. Then someone typed Korean into the chat client by hand, and it crashed on the third line, because half a character had been sent through on its own. [Full write-up](https://github.com/renaissancor/io-uring-net-engine/blob/main/result-notes/2026-08-17-interactive-client-defects.md)

## What is open

- The `io_uring` server can't accept a connection, receive or send. That comes next.
- There is no comparison yet. My [plan](https://github.com/renaissancor/io-uring-net-engine/blob/main/design-notes/2026-09-03-stage-b-the-io-uring-data-path.md) predicts little difference at 300 connections per thread and a clear one in the thousands. It's only a prediction.
- Nothing has been tested over a real network, with real players, or with a game running on top.

[Back to the short version](index.md) · [GitHub](https://github.com/renaissancor/io-uring-net-engine)
