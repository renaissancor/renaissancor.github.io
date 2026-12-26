---
title: "Ludus: Details"
---

# Ludus: Details

Ludus has two goals, and today they are separate prototypes. Nothing carries over from one to the other yet.

## Side one: which courses lead to which major?

You run a four-year high school with 200 students. Each program is a bundle of courses, like chemistry and biology. You decide what goes in it, who teaches it and who can join. You also write simple rules that point students at a major, such as "strong history scores go to humanities." You only see exam scores, not real ability.

At the end of the year, seniors get into universities or they don't. Each major asks for different things. Engineering wants calculus and physics. Medicine wants chemistry and usually biology. Law wants writing and argument.

![The campus from above. Most buildings are programs that lead to certain majors; two are for first-years and for general study. Universities are on the right, past the gate](img/high-school-courses-to-majors.png)

What you teach does carry through. In a test, 20 different starting schools each ran for six years with nobody stepping in. With the original courses, they got 42 medical school offers between them, though 8 of the 20 got none. With chemistry and biology taken out of the medical program, all 20 got none. That shows the rules work, not that they match real admissions.

The goal is to follow the US curriculum. It isn't there yet: of the 117 topics, about a quarter are matched to US AP outlines, a third to UK ones, and the rest have no source noted. The entry requirements are simplified from published ones, and some were never checked. So this is a game, not college advice.

What's missing: you plan programs, not one student's timetable. You make changes by typing commands, and the 3D campus only plays out the result.

## Side two: what is school like for the kids?

You're the homeroom teacher of one Korean middle school class.

It's easy to write "A helped B, so they like each other more." But the same help can land badly. In the game, a warm kid who shares homework thinks "I helped." A very honest kid feels uneasy. Someone else feels used. A kid watching may see a broken rule, or pretend not to see.

So the game keeps what happened apart from what each kid made of it. Feelings also go one way: you can like someone who is afraid of you.

![Two kids let a classmate copy their homework in the same lesson. One feels used, the other feels they helped. Each dotted arrow runs from the kid who copied to the kid who shared](img/homework-what-really-happened.png)

You can switch to what the teacher would see. In the same moment, it's two broken rules and no idea how anyone feels.

![The same moment in the teacher's view. Every face is blank, and both cases just say "copied homework (rule broken)"](img/homework-what-the-teacher-saw.png)

When you catch something bigger, the game stops and asks what you want to do. Here one kid was teasing another, and a third said "stop it."

![Three kids lit up on the seating chart, and four choices for the teacher. The lines show how two of them feel: green is close, orange is liking, purple is a little fear](img/choice-someone-stood-up-to-a-teaser.png)

## Exams, group projects, camp, sports day

Whether these can be fun to play is the question behind this side. Today they're split across versions.

| | High school | Newest classroom | Older classroom |
|---|---|---|---|
| Courses to majors | Yes, eight majors | No | No |
| Exams | Every term, as scores | Kids worry, compare scores and get report cards. Now and then you choose how to hand scores back | You decide how to share the results each time |
| Group projects | No | Kids are in groups and you can move them, but there's no project to run | You set the groups and the grading |
| School camp | No | Not in the playable weeks | You decide the rooms |
| Sports day | No | It happens, but you don't run it | You decide who plays |
| You can play | Year after year | 17 weeks | A 36-week school year |

![Sports day in the older classroom version. The teacher decides who runs the relay, plays soccer or dodgeball, or cheers. The numbers are how good each kid is at sports](img/classroom-sports-day-who-plays.png)

The older version has more events, but its relationships were too black and white. The newest one was rebuilt around how each kid takes things, and it hasn't caught up on events.

## I let an AI write a school year

I wasn't sure plain rules could say anything real about friendships. So I had a small language model write what happened in one class, week by week, for a year. I did that twice. One year the seats never changed. In the other, the teacher reseated kids every six weeks, based on what they had noticed.

Some of it was good. Two kids argued over a desk in week 2, and that one story kept going for 34 weeks. But the two years became different stories by week 2. With only one try per seating plan, I can't say whether the seats did that.

So rules run the game, and I use the AI to find out what could happen. Those two years gave me 25 kinds of scenes, like a kid left out when groups form.

## What didn't work

The first thing you could play after rebuilding the classroom was a list of text. It was no fun at all.

Putting the kids on a seating chart made it a little fun, but it was hectic and a week flew past at once. Now it moves one part of the day at a time and waits for a click.

## What was measured

The newest classroom can simulate a whole 36-week year, though only 17 weeks are playable. Over 20 simulated classes, with a teacher who never stepped in, the teacher saw 25% of all the small everyday events. In 28% of all of them, seen or not, at least two kids took the same event differently.

Those numbers describe my rules, not real classrooms.

## Still open

- **Is it fun?** That's the question behind the whole school-life side, and I don't have the answer yet.
- **Do the reactions feel true?** Which kid takes a thing which way is a set of guesses, not checked against real classrooms.
- **One class or a grade?** I want a whole grade, so kids can have friends in other classes. That isn't built.
- **Two sides, one game?** In the newest classroom, a stressed kid does worse on exams. But none of that reaches the high school, its courses or its majors.
- **Phones.** At phone size the names overlap and you can't read them.
