---
title: "Anagnosis: How I decide"
---

# How I decide which state came after which

[Back to the short version](index.md)

## The hard part

Everyone has a test for who inherited Rome, and the test changes with the answer they want. If holding the capital counts, the Ottomans qualify. If religion counts, Russia looks better. If the title counts, the Holy Roman Empire is in too.

A game can't work like that. Whatever I decide for Rome has to give the same answer for every case built the same way. I'd like it to end up as a short list of yes-or-no questions.

## What I ask

For each pair of states, in this order:

1. **Did the new state get the old one's government, land or ruler, straight from it?** If not, the new one only *declared* itself the heir. Otto I was crowned emperor in 962, but no Roman government gave him anything.
2. **Did the new state take it from the old one by armed force?** Then it was *taken by force*, like Constantinople in 1453.
3. **Otherwise** it was *handed over*, like British India to India and Pakistan in 1947.

Some cases need fine print:

- **1204:** crusaders took Constantinople, but part of the Byzantine government carried on from another city, Nicaea. I count that later empire as handed over.
- **1922:** the sultanate ended by a vote, but Ankara's army had already beaten the sultan's. I count Turkey as taken by force.

So far that makes 6 handed over, 5 taken by force and 3 only declared. Each arrow names a source; for now those are all Wikipedia articles.

One state can have two parents. The Ottomans conquered the Byzantines in 1453 and claimed their Roman title. In 1517 they conquered Egypt's Mamluks, where I trace their claim to lead the Muslim world as caliphs. Both arrows are orange because they record the conquests. Sources disagree on when the claim to be caliphs really began.

![The Ottoman Empire on the chart, with one arrow in from the Byzantines, one in from the Mamluks, and one out to Turkey](img/ottoman-two-parents.png)

## When a case breaks the rule

Then I change the rule, and that can reach back to arrows I had already approved. On 12 December I had the three Ottoman ones (1453, 1517 and 1922) checked again under the newer rules. All three arrows stood. But one detail under 1453 was wrong and had to be corrected, and one under 1517 was deleted because nothing was found to back it up.

I haven't done that for every arrow yet.

## Who does the work

Mostly AI agents, each with a written job description. They remember nothing between runs, so whatever they need to know has to be in the repository.

- **Librarians** each know one source, such as Wikipedia or Wikidata. They answer questions and aren't allowed to edit the data.
- **A drafter** takes one case at a time and lays out the evidence.
- **I** decide. No new arrow goes in until I approve it, and I have approved all 14.
- **An auditor** checks the work, and it's never the agent that wrote it. Its instructions begin: "You did not write this work; prove it wrong."

## What didn't work: a score

Before this, a program compared states and gave each pair it found a score: points for the same land, people, language or religion, and for a short gap in time.

It was good at easy cases and bad at the interesting ones. The conquest of 1453 came only 9th, tied with three others, among the 26 links it found leading to the Ottomans. The Holy Roman Empire and Russia, which both claimed Rome's inheritance, weren't linked to the Byzantine Empire at all. The score mostly measured how alike two states were.

The program still suggests about 3,800 pairs, but only as guesses. Follow its guesses and you can get from Tang China to the Ottoman Empire in four steps, for example by way of the Mongols. Each step shares some land; nobody would call the Ottomans heirs of the Tang.

![The 14 decided arrows in colour, over a grey mesh of about 3,800 guesses by a program](img/script-guesses-behind-decided.png)

*Colour: my 14 arrows. Grey: the program's guesses, which the chart calls "computed candidates".*

## Do others get the same answer?

I had the rules and a sheet of facts given to three AI models, to see whether they would agree.

- **A long version with 21 narrow questions failed.** On seven usable cases, the three never all reached the same definite answer.
- **A shorter version, the three questions above with more fine print, looked better.** On a different set, all three agreed on 5 of 8 cases. Two of those five were cases I had already decided. I've changed the rules a few times since then, and haven't tested the version I use now.

Eight cases is a small test, and the models can agree and still be wrong.

## What the arrows sit on

Underneath the arrows is a much wider layer: **history tables for 72 regions**, on every inhabited continent. Each one goes era by era and shows who held, or lived in, each part of the region. Europe has the most, 24 of the 72. They still need work: the dates in some boxes don't line up yet with the state they link to.

There is also a map of 56 territories, linked where the same state held both at some point, and family trees for religions, languages and peoples.

![A world map with territories as glowing dots, joined by lines where the same state held both at some point](img/territory-map.png)

None of this decides who came after whom. The program builds its guesses from the territories, religions, languages, peoples and dates, not from the tables, and a guess is only evidence.

## What's open

- **Russia.** Moscow, the Tsardom and the Russian Empire are three separate dots. I've decided they are one state under bigger and bigger names, but I haven't merged them yet. The governments between 1917 and 1922 are missing too, so no arrow leads into the Soviet Union.
- **When a claim ends.** Moscow was called the "Third Rome", after Rome and Constantinople. Peter the Great set the idea aside, but I found no act that formally dropped it. I decided to let the claim run to 1917, marked as disputed, but I haven't changed the data yet. It still says 1721.
- **Most of the arrows.** The tables reach every inhabited continent, but only 18 of the 496 states have an arrow so far. None is in the Americas or in Africa south of the Sahara. I'm not done.
- **The game.** Nothing uses this yet, and there is no public site. The code and data are on GitHub, and you can run it yourself if you know how.

The data, the rules and the notes behind the decisions are on [GitHub](https://github.com/renaissancor/anagnosis).
