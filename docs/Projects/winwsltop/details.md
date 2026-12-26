---
title: "winwsltop: Details"
---

# winwsltop: Details

![The process screen, live, showing only programs with "chrome" in the name](img/process-panel-live-chrome-only.png)

*The real screen, filtered to programs named "chrome". Purple rows run in Linux, white rows in Windows. I kept one Linux Chrome busy on purpose for the picture: it's using 4.10 of the 4.40 processor cores Windows counts for all of WSL. The two counts come from different sides, so they never add up exactly.*

## Why not just use btop?

btop is a system monitor a lot of people use, and the big graphs here are modelled on it. But it's made for any computer, and mine is two systems in one. When I run btop inside my Linux, it lists the Linux programs and no Windows ones.

I'd made similar tools before. Looking at those, I figured I needed one at home too.

That's what I'd like this project to show. With AI writing much of the code, a monitoring tool for a single machine is easy to tailor to your own situation now. My personal view is that anyone who runs systems for a living should be able to do that, instead of settling for the general one. The first version was public the day after my first commit. It had three screens, with Windows and Linux programs in two separate lists. The single list came a few days later and isn't on GitHub yet.

## The hard part: neither side can see the other

WSL runs Linux in a virtual machine, a computer simulated inside your computer. Windows sees that machine only from outside, as one or two entries in its list. Linux sees only its own inside.

So winwsltop is two programs. A Windows `.exe` reads Windows' own counters. It also starts a small Python script inside Linux, which reads `/proc` and sends back one line a second. Nothing gets installed in Linux, and the script ends when the monitor does. The monitor only watches: it never stops or changes your programs. One side effect: if WSL is asleep, starting the monitor wakes it up.

## The graphics card didn't show up where I expected

The obvious guess was that Linux's graphics work would be listed under `vmmemWSL`. In the test it stayed at zero there. The work showed up under a different Windows process, `vmwp.exe`.

With that, the two sides can be told apart. I ran a Linux load and a Windows load at the same time, once:

| Share of the card | Running alone | Both at once |
|---|---:|---:|
| Linux | 91–105% | 49–54% |
| Windows | 71–97% | 34–35% |

*RTX 4070, 2026-10-31, one run per case. [Full record](https://github.com/renaissancor/winwsltop/blob/main/docs/measurable.md#experiment-01-result-2026-10-31)*

The ranges are the ups and downs within one run. The shares don't add up to 100%, so the screen says "not exact shares". And Windows sees all of Linux as one user of the card. I can list which Linux programs have it open, but not how much each one uses, so those rows say "no usage measured".

## Linux doesn't notice when Windows takes its processor time

I made both sides fight for the processor. Linux thought it was working flat out, 99.997% busy. It was really getting less than a third of its usual work done (71% less than when it ran alone). The Linux counter meant to show this, `steal`, stayed at 0.

![When both sides want the processor: Linux thinks it has 20 of 20, and the yellow line estimates how much it lost](img/lost-cpu-sample.png)

*Sample data, not a live run, so the numbers differ a little from the test below. The purple 19.72 is what the Linux program believes it used. The 5.76 above it is what Windows really gave to all of Linux.*

Comparing what Linux thinks it used with what Windows gave it does reveal the loss. In that test the estimate was 14.2 cores, and the work really lost came to 14.3. But that was one run, on one PC, with processor load only. So the figure is labelled "inferred", and it shows "n/a" unless both sides are nearly full, because I haven't tested it anywhere else. [Full record](https://github.com/renaissancor/winwsltop/blob/main/docs/measurable.md#cpu-contention-checked)

## What didn't work

- **Two separate lists.** The first versions kept Windows and Linux side by side. I didn't like it, so now there is one list.
- **Adding up the Linux programs.** The plan was a total for Linux from its own process list. In the test, the script could see only 16–21% of the processes in the virtual machine, so the total was dropped.
- **Processor temperature.** Every source I tried without administrator rights was missing, blocked or stuck on one value. It isn't shown.

## What's still open

- **Everything on GitHub is behind.** The download, v0.1.0, has three screens. The code there is a little newer and adds a memory screen. Both still show Windows and Linux programs in two separate lists. The single list, and the screens for disk, network, programs and the total cost of WSL, are built but not on GitHub yet.
- **One machine.** Windows 11, an NVIDIA RTX 4070, one Linux install. AMD and Intel graphics haven't been tried.
- **Linux network traffic** isn't collected yet, and neither is the Linux side of the disk graphs.
- **No verdict.** It shows both sides being busy. It doesn't yet say "these two are slowing each other down".

[Back to the short version](index.md) · [GitHub](https://github.com/renaissancor/winwsltop)
