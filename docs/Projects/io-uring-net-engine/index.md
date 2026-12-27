---
title: "io-uring-net-engine"
---

# io-uring-net-engine

**When thousands of players talk at once, how does the server keep up?**

![10,000 small dots in groups of ten. One group is enlarged: one player says hi and the other nine hear it.](img/ten-thousand-players-in-rooms-of-ten.png)

In an online game, whatever you say or do goes to a server, a program that passes it on to the players around you right away. I'm building one for thousands of players at once.

Windows has IOCP, a feature for handling many connections. Linux has a newer one, `io_uring`, and I thought it could do the job too. I want to know when it's worth using over `epoll`, the older Linux way.

My `epoll` chat server works today. In a test on one PC, it kept up with 10,000 simulated players, each sending 30 messages a second, but that took a whole processor core.

The `io_uring` server isn't there yet. The hardest part, getting its pieces to start in the right order, works now, but players can't connect. So I don't know if it's faster.

[In detail](details.md) · [GitHub](https://github.com/renaissancor/io-uring-net-engine)
