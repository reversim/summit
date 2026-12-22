# Technical Debt

Refactoring, legacy code migration, system modernization, and code quality maintenance.

44 talks, 2013–2026.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community approaches technical debt as a constant companion to software development, driven by factors ranging from psychological fear and time pressure to rapid product scaling and changing business requirements. Across multiple talks, engineers emphasize that accumulating technical debt is often tied to defensive programming anti-patterns, over-engineered abstractions, and mechanical testing practices. The main lessons highlight the importance of continuous refactoring, systematic code reviews, empathetic legacy code management, and the courage to remove dead code, deprecate unneeded features, or execute incremental rewrites rather than falling into the trap of full system overhauls.

## Start here

- [Defensive Programming](/wiki/talks/2013/08-NcXEBc3dX5A.md) — Lior Sion (2013)
- [Going Full Rewrite - The Incremental Way](/wiki/talks/2018/36-TK_u496ZE4Q.md) — Alex Badyan (2018)
- [This Place is a Mess, Rewrite Everything!](/wiki/talks/2022/38-X3dGfpK8Ey4.md) — Josef Goldstein (2022)

## How it changed over the years

Over the years, the discussions on technical debt shifted from tactical, low-level refactoring and testing techniques to broader architectural and cultural considerations. Early talks in 2013 and 2014 focused heavily on defensive programming, unit testing, and integrating code reviews. By 2016 through 2018, the conversation expanded into architectural debt, dealing with legacy monoliths, migrating to microservices, and rewriting systems incrementally. In later years, particularly by 2026, the focus evolved to address modern engineering challenges such as AI-generated code, comprehension debt, and evaluating whether long-standing engineering best practices and maxims still apply.

## Themes

### Legacy Code & System Rewrites

Strategies for approaching messy legacy codebases, avoiding the knee-jerk reaction of total rewrites, and executing safe incremental migrations.

- [Defensive Programming](/wiki/talks/2013/08-NcXEBc3dX5A.md) — Lior Sion (2013)
- [Refactoring of Legacy Code](/wiki/talks/2015/48-pN40_0waGVw.md) — Avi Etzioni (2015)
- [Slaying the dragon - How to re-write a monolith into micro services and stay alive](/wiki/talks/2017/10-k16gXpiQNjc.md) — Dalia Simons (2017)
- [Going Full Rewrite - The Incremental Way](/wiki/talks/2018/36-TK_u496ZE4Q.md) — Alex Badyan (2018)
- [This Place is a Mess, Rewrite Everything!](/wiki/talks/2022/38-X3dGfpK8Ey4.md) — Josef Goldstein (2022)

### Code Quality & Refactoring Practices

Techniques for maintaining clean code, eliminating bloat, managing abstractions, and avoiding over-engineering or clever code.

- [Software Punk: examining controversial ideas in Software Development](/wiki/talks/2016/12-D9vFLE3lR-0.md) — Lior Bar-On (2016)
- [Less is more: how we cut off 30% of our code that did nothing without trying to](/wiki/talks/2018/59-Tolv2Za-MyY.md) — Gilad Ben Yossef (2018)
- [From Clever code to Better code](/wiki/talks/2019/22-IHmgcO4Gaw0.md) — Dror Helper (2019)
- [יוני ויפתח - ככה לא כותבים קוד](/wiki/talks/2022/46-OjA5sxDzz0Y.md) (2022)
- [Taste: The Engineering Skill Nobody Taught Us](/wiki/talks/2026/08-hx2pk8Ge1hA.md) — Alon Wolenitz (2026)

### Testing & Code Review Safeguards

Using code reviews, unit testing, and static analysis as automated and human feedback loops to prevent technical debt accumulation.

- [Code Review - Just Do It!](/wiki/talks/2014/47-z8dYrdD2uB0.md) — Avi Etzioni (2014)
- [Proper Unit Tests](/wiki/talks/2014/54-kl0BOJ8xu3U.md) — Omer Lachish-Rauchwerger (2014)
- [From 400 bugs to 0 in 2 weeks - What we found below the "Static Analysis hood" ...](/wiki/talks/2016/55-lsM346P9-K8.md) — Yonatan Maman (2016)
- [The Code Review of Many Faces\ Arya Stark Method for Reviewing a Code](/wiki/talks/2021/18-jS6FxOteQdI.md) — Danielle Shaul (2021)
- [Model-Based Testing Considered Useful](/wiki/talks/2024/42-WWbdSvEr-Tg.md) — Michael Bar Sinai (2024)

### Product Complexity & Feature Deprecation

Managing debt not just in code, but through removing unneeded features, reducing product complexity, and aligning with business goals.

- [Feature, we need to talk](/wiki/talks/2018/53-BYLI4nYvWWY.md) — Gil Vind (2018)
- [Scale Up the Architecture - Divergence vs. Convergence](/wiki/talks/2021/16-OdcOH78KLaM.md) — Roni Cohen (2021)
- [Losing your Components' Head](/wiki/talks/2024/19-V2W_D2s_0bw.md) — Gil Fink (2024)
- [It’s time to pay off your management debt](/wiki/talks/2024/22-f2amtjZYDaQ.md) — Daniel Korn (2024)

## Different views

- While some talks advocate for breaking down systems into microservices or separate stacks to manage scaling and technical debt, others warn that microservices are often an organizational solution and suggest that starting with a monolith or converging stacks is frequently a better approach. [2016: MicroApps Architecture -- The way to do microservices for web apps](/wiki/talks/2016/30-XtHCs2odiec.md) [2017: Slaying the dragon - How to re-write a monolith into micro services and stay alive](/wiki/talks/2017/10-k16gXpiQNjc.md) [2021: Scale Up the Architecture - Divergence vs. Convergence](/wiki/talks/2021/16-OdcOH78KLaM.md) [2026: Expired Truths: Engineering Advice That Stopped Being True](/wiki/talks/2026/34-vVeNL73ecCY.md)

## Related topics

[Architecture](/wiki/topics/architecture.md), [Microservices](/wiki/topics/microservices.md), [Software Engineering](/wiki/topics/software-engineering.md), [Agile](/wiki/topics/agile.md), [Testing](/wiki/topics/testing.md)

## All talks

### 2026

- [Taste: The Engineering Skill Nobody Taught Us](/wiki/talks/2026/08-hx2pk8Ge1hA.md) — Alon Wolenitz
- [A Yak Walks into a Standup](/wiki/talks/2026/21-Ax3NycVVAQQ.md) — Amit Zur
- [Expired Truths: Engineering Advice That Stopped Being True](/wiki/talks/2026/34-vVeNL73ecCY.md) — Nadav Beker

### 2024

- [Losing your Components' Head](/wiki/talks/2024/19-V2W_D2s_0bw.md) — Gil Fink
- [Three Flavors of Pokémon - Framework Agnostic UI Testing](/wiki/talks/2024/20-ZPDgqJKocvs.md) — Shelly Goldblit
- [It’s time to pay off your management debt](/wiki/talks/2024/22-f2amtjZYDaQ.md) — Daniel Korn
- [Model-Based Testing Considered Useful](/wiki/talks/2024/42-WWbdSvEr-Tg.md) — Michael Bar Sinai
- [Can Silicon Valley Learn from Wall St? The Economic Side of Tech Leadership](/wiki/talks/2024/53-vkH3Z9GgEsI.md) — Yonatan Maman

### 2022

- [You (probably) Don't Need Global State Management](/wiki/talks/2022/07-48nIJc1ek8o.md) — Shai Yalin
- [This Place is a Mess, Rewrite Everything!](/wiki/talks/2022/38-X3dGfpK8Ey4.md) — Josef Goldstein
- [יוני ויפתח - ככה לא כותבים קוד](/wiki/talks/2022/46-OjA5sxDzz0Y.md)

### 2021

- [Scale Up the Architecture - Divergence vs. Convergence](/wiki/talks/2021/16-OdcOH78KLaM.md) — Roni Cohen
- [The Code Review of Many Faces\ Arya Stark Method for Reviewing a Code](/wiki/talks/2021/18-jS6FxOteQdI.md) — Danielle Shaul
- [Cracking Into Black Boxes - Unattainable Integrations](/wiki/talks/2021/55-p9QDGERkyyo.md) — Lilach Ritter

### 2019

- [Computerstones - lessons from 40 years of programming](/wiki/talks/2019/16-ZkapfiszoVE.md) — Atzmon Ghilai
- [Better Software Design With Mind Maps](/wiki/talks/2019/18-0Lfm4xBjEjw.md) — Rina Artstain
- [From Clever code to Better code](/wiki/talks/2019/22-IHmgcO4Gaw0.md) — Dror Helper
- [The battle of the techies - developers vs product managers](/wiki/talks/2019/28-hYDCgDJEX8o.md) — Dalia Simons
- [Refactoring React code with Glean](/wiki/talks/2019/31-4hhRDiWVOg0.md) — Boris Litvinsky
- [Rethinking JS form validations. Say hi to Passable](/wiki/talks/2019/32-_R5WfSXBruk.md) — Evyatar Alush

### 2018

- [When S.O.L.I.D met front-end components](/wiki/talks/2018/11-OlYURxvOReI.md) — Shiri Haim
- [Master the Art of the AST (and Take Control of Your JS!)](/wiki/talks/2018/18-4TeRRxxAhUI.md) — Yonatan Mevorach
- [Open-source: A Love/Hate Relationship](/wiki/talks/2018/20-ZvP0uLjy8dQ.md) — Uri Shamay
- [Going Full Rewrite - The Incremental Way](/wiki/talks/2018/36-TK_u496ZE4Q.md) — Alex Badyan
- [A ballad to a programmer (בלדה למתכנת)](/wiki/talks/2018/44-1NUZGrzYBM8.md) — Yoni Tsafir & Iftach Bar
- [Feature, we need to talk](/wiki/talks/2018/53-BYLI4nYvWWY.md) — Gil Vind
- [Less is more: how we cut off 30% of our code that did nothing without trying to](/wiki/talks/2018/59-Tolv2Za-MyY.md) — Gilad Ben Yossef

### 2017

- [Slaying the dragon - How to re-write a monolith into micro services and stay alive](/wiki/talks/2017/10-k16gXpiQNjc.md) — Dalia Simons
- [Programming IS(!) Philosophy](/wiki/talks/2017/43-13ykkP8b4LE.md) — Nir Rubinstein
- [Effective Software Design (ESD)](/wiki/talks/2017/45-7s_zfHHUnqI.md) — Lior Bar On

### 2016

- [Digital Information Preservation](/wiki/talks/2016/07-YEPz_VmVcx0.md) — Ran Levi
- [Software Punk: examining controversial ideas in Software Development](/wiki/talks/2016/12-D9vFLE3lR-0.md) — Lior Bar-On
- [Journey to the Realtime Analytics in Extreme Growth](/wiki/talks/2016/26-kuJ--_yWKYM.md) — Yulia Trakhtenberg
- [MicroApps Architecture -- The way to do microservices for web apps](/wiki/talks/2016/30-XtHCs2odiec.md) — Yonatan Maman
- [Coderetreat - What, Why and How](/wiki/talks/2016/51-4GIkPRsSzhQ.md) — Erez Lotan
- [From 400 bugs to 0 in 2 weeks - What we found below the "Static Analysis hood" ...](/wiki/talks/2016/55-lsM346P9-K8.md) — Yonatan Maman
- [The Hall of Shame](/wiki/talks/2016/56-eDP-twWcCUA.md)

### 2015

- [Putting the 'D' in TDD](/wiki/talks/2015/19-kN7PglOtSC0.md) — Shai Yalin
- [Should you move from Objective-C to Swift](/wiki/talks/2015/24-GZzmFGFGVoo.md) — Yoni Tsafir
- [Refactoring of Legacy Code](/wiki/talks/2015/48-pN40_0waGVw.md) — Avi Etzioni

### 2014

- [Code Review - Just Do It!](/wiki/talks/2014/47-z8dYrdD2uB0.md) — Avi Etzioni
- [Proper Unit Tests](/wiki/talks/2014/54-kl0BOJ8xu3U.md) — Omer Lachish-Rauchwerger

### 2013

- [Defensive Programming](/wiki/talks/2013/08-NcXEBc3dX5A.md) — Lior Sion
- [Panel Final Class, moderated](/wiki/talks/2013/21-ObVGae8w3Xc.md) — Gili Nachum
