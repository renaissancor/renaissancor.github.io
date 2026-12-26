---
title: "winwsltop"
---

# winwsltop

![The top row is all of Linux, as Windows sees it. The purple rows are programs inside Linux, and the first is using nearly all of Linux's processor share. White rows are Windows programs](img/linux-chrome-inside-windows-list-live.png)

**My PC runs Windows and Linux at the same time. So I built it a Task Manager that shows both.**

winwsltop puts Windows programs and Linux programs in one list, so I can see what's keeping the PC busy. It only watches; it can't close anything.

Ready-made tools each show me half. Windows lumps all of Linux into one entry, `vmmemWSL`. btop, a popular system monitor, sees only Linux programs when run inside Linux.

I'd already made similar tools, and they made me want one at home. AI wrote much of the code. I think a monitoring tool for a single machine is easy to tailor now, and anyone who runs systems for a living should be able to do it. This one fits mine.

It can also estimate each system's share of the graphics card, but not which Linux program.

I've only tested it on my own PC. Everything on GitHub, the download and the code, is older and still shows two separate lists.

[In detail](details.md) · [GitHub](https://github.com/renaissancor/winwsltop)
