# Digital School Register

Modernizing Italy's education infrastructure while achieving 95% adoption among 3,000+ teachers.
- My Role: UX/UI Designer, co-leading with a senior designer
- Duration: Apr - Jul 2021
- Platform: iOS, Android, Web
- Collaborators: Senior Designer, Ministry Reps, 20 School Directors, 3,000+ Teachers

## Overview

The Digital School Register transforms a legacy government system into a modern, accessible platform serving 3,000+ teachers across 50 schools. Together with a senior designer, I balanced strict regulatory requirements with intuitive user experience to achieve unprecedented adoption rates.

## Problem Statement

Teachers aged 35-65 struggle with the mandatory digital grade reporting system. The existing platform generates 200+ daily support tickets with 40% error rates in data entry, causing compliance issues and teacher frustration.

## Discovery Phase

To understand the intersection of regulatory requirements and user needs, I conducted 30 shadowing sessions during grade entry, analyzed 6 months of support tickets, and facilitated 5 co-design workshops.
**Compliance anxiety:** Fear of regulatory violations paralyzes decision-making
**Time pressure:** Grade entry happens in 5-minute breaks between classes
**Device fragmentation:** Personal phones to decade-old school computers
**Support burden:** Younger teachers become unofficial IT support
[](images/register/flow-overview-full.jpg)
The full flow map of the teacher app: agenda, signing a lesson, class register, student profile, circulars, parent meetings, teacher register and proposed grades. Click to open it at full size.

### Reading the map

Every screen sits next to the decision that leads to it, with notes in orange for behavior and blue for navigation, so every screen can be read in context.
[](images/register/flow-home.jpg)
The home screen changes with the school's timetable (morning and afternoon, or one only) and with whether the teacher's timetable is already loaded.
[](images/register/flow-grades.jpg)
Proposed grades are the most branched flow: the forms change with the type of grade, the school level, and whether a grade, a judgment or a learning-gap note already exists.
How might we ensure 100% compliance while reducing cognitive load?

## Iteration 1

### Working with Ministry & Stakeholders

Weekly validation sessions with legal teams ensured every interaction pattern met regulatory standards. I mapped competing priorities between ministry (compliance), teachers (simplicity), and directors (efficiency), using collaborative workshops to find common ground.

### Design Decisions

Guided compliance workflows
Step-by-step processes with built-in compliance checks, making regulatory violations technically impossible.
Smart error prevention
Contextual validation explaining why inputs are invalid, teaching compliance through usage, not documentation.
Did it work?
Partially. Achieved 100% compliance but only 60% task completion rate. Teachers reported the system felt "like filling tax forms": technically correct but emotionally exhausting.
How might we make compliance feel effortless rather than enforced?

## Iteration 2

### Co-design workshops

I facilitated 6 sessions mixing teachers, directors, and ministry reps, using card sorting and journey mapping to redesign information architecture collaboratively.

### Design Decisions

Smart defaults system
Analyzed usage patterns to pre-populate fields, reducing a 12-step process to 4 essential decisions.
Batch operations
Grade multiple students simultaneously for common scenarios, balancing efficiency with audit trail requirements.
Offline-first architecture
Offline mode with automatic sync, addressing unreliable school internet. Trust built through visible sync status.

## Final screens

The teacher app on phone, in the school's own language. Every screen is built around what a teacher does between two lessons: sign in, see the day, take attendance, enter grades.
1. Sign-in with saved school accounts, or SPID
2. Home: the day's lessons and unread circulars
3. Class register: attendance, canteen and remote learning in one list
4. Teacher register: the full grid with filters
5. Proposed grades, color-coded at a glance
6. Circulars with read and reply status

### Forms as overlays

Longer tasks open as overlays so teachers never lose their place in the register.
Signing a lesson in one form
Writing a judgment from ready-made phrases

## Outcomes

95%
adoption rate, 1st semester
60%
reduction in support tickets
4.2/5
user satisfaction score

## Final Takeaways

Compliance through design, not documentation
Instead of teaching rules, we made wrong actions impossible. Compliance shifted from a burden to an invisible safety net.
Co-design with opposing stakeholders works
The workshops revealed that ministry and teachers shared more goals than expected. Finding common ground early prevented months of revisions.
Government projects teach patience and persistence
Working within institutional constraints pushed me to find creative solutions within rigid boundaries.

Page: https://www.ugopossenti.com/#/register
Index: [the whole site](/agent.md)

