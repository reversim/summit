# Architecture

System design, software architecture patterns, and scalable infrastructure.

135 talks, 2013–2026.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community approaches architecture through a lens of pragmatic engineering, recognizing that software design is driven by real-world constraints, organizational structures, and business context rather than theoretical ideals. A central lesson across many talks is that no single technology, database, or architectural pattern is a silver bullet; systems must be designed to balance trade-offs such as latency, consistency, complexity, and cost. Whether transitioning from monoliths to microservices, scaling data pipelines, or designing resilient caching and queuing layers, engineers emphasize the importance of deep problem definition, simplicity, and respecting the physics of distributed systems.

## Start here

- [Software Architecture](/wiki/talks/2014/09-HoiLV_6b_qg.md) — Yoav Abrahami (2014)
- [Architecture - I don’t think it means what you think it means](/wiki/talks/2022/49-7Yi9uBe-LMg.md) — Omri Fima & Yossi Shmueli (2022)

## How it changed over the years

Over the years, architectural concerns at Reversim evolved from scaling early web monoliths and relational databases in the mid-2010s to adopting microservices, event-driven architectures, and distributed NoSQL databases around 2016-2021. In recent years (2024-2026), talks shifted toward building AI-first infrastructure, managing autonomous AI agents in production, and revisiting traditional architectural assumptions—such as questioning whether microservices or autoscaling are always necessary compared to server-side simplicity and static capacities.

## Themes

### Monoliths to Distributed Systems & Microservices

Exploring the journey of breaking down monolithic applications into modular microservices, handling service boundaries, messaging queues, and the organizational impact of Conway's Law.

- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami (2013)
- [Scaling Extending and Expanding your application through messaging](/wiki/talks/2014/12-VPaKFBQxIBI.md) — Avi Tzurel (2014)
- [Dealing with "Conway law"](/wiki/talks/2016/16-3tqCXNJg1Nk.md) — Guy Doulberg (2016)
- [Simple, Battle Proven, Microservices Strategy](/wiki/talks/2016/21-Rc1K1CXjb7s.md) — Erez Lotan (2016)
- [MicroApps Architecture -- The way to do microservices for web apps](/wiki/talks/2016/30-XtHCs2odiec.md) — Yonatan Maman (2016)
- [Moving Fast At Scale](/wiki/talks/2017/03-Qa25xSpYGb4.md) — Randy Shoup (2017)
- [Slaying the dragon - How to re-write a monolith into micro services and stay alive](/wiki/talks/2017/10-k16gXpiQNjc.md) — Dalia Simons (2017)
- [Going Full Rewrite - The Incremental Way](/wiki/talks/2018/36-TK_u496ZE4Q.md) — Alex Badyan (2018)
- [Microservices: A retrospective](/wiki/talks/2019/19-cR0d0hIpkxI.md) — Tomer Gabel (2019)
- [Scaling Production data across Microservices @ Fiverr](/wiki/talks/2019/69-cZnlssdwG4Y.md) — Erik Ashepa (2019)
- [Panel: Successfully Working with Microservices Architectures](/wiki/talks/2020/04-3DzAqfUcp-4.md) (2020)

### Data Architecture, Storage, and Caching

Designing high-performance data access layers, handling complex analytical queries, choosing between SQL and NoSQL, and implementing robust caching strategies to prevent system crashes.

- [Streaming BI](/wiki/talks/2013/29-Yo5EKwpGLto.md) — Haggai Sachar (2013)
- [PostgreSQL + JSON -- the best of both worlds](/wiki/talks/2014/14-WUhM13j2aCk.md) — Hadar Davidovich (2014)
- [Redis Modules and The Joy of specificity](/wiki/talks/2017/06-_EUMawqEfyc.md) — Adam Lev Libfeld (2017)
- [An Abridged Guide to Event Sourcing](/wiki/talks/2017/57-AvRnY9pDmSw.md) — Tomer Gabel (2017)
- [To DB or not to DB, or, Why Databases are like Religions](/wiki/talks/2018/37-iL8GUwvUqqw.md) — Amit Lichtenberg (2018)
- [Storing your data in the cloud: doing it right](/wiki/talks/2018/39-Lf4WULRsUQI.md) — Orit Wasserman (2018)
- [After analyzing 30,000 SQL queries, these are the top mistakes developers make](/wiki/talks/2018/46-65yjjYfUPVE.md) — Tomer Shay Shimshi (2018)
- [A scalable, available, searchable and near realtime system. but at what cost?](/wiki/talks/2019/53-_KQCLIwa5qM.md) — Tamar Rucham (2019)
- [Everything You Always Wanted to Know About Data Mesh* (*But Were Afraid to Ask)](/wiki/talks/2021/13-VIJmFlkUVMU.md) — Erez Lotan (2021)
- [The cache that broke the camel's back](/wiki/talks/2022/12-MKnc31NWIOs.md) — Rami Stern (2022)
- [It’s time for relational databases to focus on developers](/wiki/talks/2022/31-4alePSc9DVg.md) — Shlomi Noach (2022)

### Resilience, Performance, and Queues

Managing concurrency, real-time performance bottlenecks, queue dynamics, timeouts, retries, and disaster recovery plans to build robust production systems.

- [Concurrency and Multi-Threading Demystified](/wiki/talks/2014/46-haJp9GxLzOE.md) — Haim Yadid (2014)
- [Storm in under a second](/wiki/talks/2015/06-zcqcZ_0d5Lk.md) — Reem Bensimhon (2015)
- [Saving up for technical debt - how to prepare so you don't go bankrupt](/wiki/talks/2017/41-oYZu2u76otk.md) — Elad Amit (2017)
- [Cheat, Scale, Win](/wiki/talks/2017/59-NSNmwETCCh0.md) — Adam Lev Libfeld (2017)
- [Googlies! Grubbers! Lollies! How cricket helped us improve our throughput by 200%](/wiki/talks/2019/04-aejjRzjGYOE.md) — Ethan Pransky (2019)
- [Designing for production: Stability patterns and antipatterns](/wiki/talks/2022/23-zX8kXNW0Vn0.md) — Amir Belgi (2022)
- [Beyond Big O: real world performance explained](/wiki/talks/2024/36-MVkIplMDDSk.md) — Avishai Ish Shalom (2024)
- [Building Resilience: A Journey of Crafting and Validating Our DR Plan](/wiki/talks/2024/54-wY3GHppd4l0.md) — Yedidya Schwartz (2024)
- [Timeouts, Retries and the Devil](/wiki/talks/2025/44-wGf2Y6wkESw.md) — Alon Nativ (2025)

### AI Architecture & Agentic Infrastructure

Designing robust infrastructure, service graphs, validation layers, and safety guardrails to support generative AI and autonomous agents in production.

- [AI, SQL, and GraphQL Walk into a Fertility Clinic… LLM-based development](/wiki/talks/2024/12-LU4nMmgBoCc.md) — Shirli Di Castro Shashua (2024)
- [From Chat to Everything: Building Reusable AI Infrastructure Across All Platforms](/wiki/talks/2025/19-Lwu_KVuOktU.md) — Jenia Barabanov (2025)
- [Stop Lying to Your Agent! Build a Service Graph It Can Trust](/wiki/talks/2026/05-Iil6igIJ6XE.md) — Alon Nativ (2026)
- [From a Single Skill to a Sea of Skills: Architecting LLM Agents in Production](/wiki/talks/2026/27-Wudy2TOkzmA.md) — Ortal Ashkenazi (2026)
- [Ask the Genie for More Wishes: When AI Can’t Keep Up with Real-Time Cyber Security](/wiki/talks/2026/35-YH8R9cs1aI0.md) — Elai Eckhaus (2026)
- [The Agent Acts, The Owner Sleeps: Trust and Control For an Always-On AI Agent](/wiki/talks/2026/52-a9pnOlI9wTI.md) — Jenia Barabanov (2026)

## Different views

- While some speakers recommend adopting microservices and distributed databases to achieve organizational scale and high availability, others warn against the hidden networking, infrastructure, and operational costs, suggesting that a well-structured monolith or server-side architecture is often simpler and cheaper. [2013: Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) [2016: MicroApps Architecture -- The way to do microservices for web apps](/wiki/talks/2016/30-XtHCs2odiec.md) [2019: Microservices: A retrospective](/wiki/talks/2019/19-cR0d0hIpkxI.md) [2026: Server-Side Apps: The Real Alternative to React](/wiki/talks/2026/06-Nf4cE_Zns3o.md)
- Some talks advocate for aggressive application-level caching and distributed data stores to optimize read performance, while others caution that naive caching introduces complex invalidation bugs, thread starvation, and database bottlenecks. [2013: Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) [2017: It ain't necessarily so!](/wiki/talks/2017/44-TW3X7i4-QYM.md) [2022: The cache that broke the camel's back](/wiki/talks/2022/12-MKnc31NWIOs.md)

## Related topics

[Microservices](/wiki/topics/microservices.md), [Scalability](/wiki/topics/scalability.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Infrastructure](/wiki/topics/infrastructure.md)

## All talks

### 2026

- [Paranoia Driven Development: Learning from Production Incidents](/wiki/talks/2026/03-ahYEwdChTIw.md) — Karina Nosenko
- [Stop Lying to Your Agent! Build a Service Graph It Can Trust](/wiki/talks/2026/05-Iil6igIJ6XE.md) — Alon Nativ
- [Server-Side Apps: The Real Alternative to React](/wiki/talks/2026/06-Nf4cE_Zns3o.md) — Gil Tayar
- [Taste: The Engineering Skill Nobody Taught Us](/wiki/talks/2026/08-hx2pk8Ge1hA.md) — Alon Wolenitz
- [Rebuilding the Software Factory: The Blueprint for Agentic Builders](/wiki/talks/2026/14-FzvKzVNmFkY.md) — Tal Salmona
- [From a Single Skill to a Sea of Skills: Architecting LLM Agents in Production](/wiki/talks/2026/27-Wudy2TOkzmA.md) — Ortal Ashkenazi
- [Minicloud: a High-Fidelity Multi-Cloud Simulator](/wiki/talks/2026/30-uF4O5KnaLUQ.md) — Avi Kivity
- [Expired Truths: Engineering Advice That Stopped Being True](/wiki/talks/2026/34-vVeNL73ecCY.md) — Nadav Beker
- [Ask the Genie for More Wishes: When AI Can’t Keep Up with Real-Time Cyber Security](/wiki/talks/2026/35-YH8R9cs1aI0.md) — Elai Eckhaus
- [Autoscaling: Cost Optimization Turned Reliability Nightmare](/wiki/talks/2026/50-cFqSZ1vr5gM.md) — Avishai Ish-Shalom
- [The Agent Acts, The Owner Sleeps: Trust and Control For an Always-On AI Agent](/wiki/talks/2026/52-a9pnOlI9wTI.md) — Jenia Barabanov
- [4+3 Strategies to Boost Your Caches](/wiki/talks/2026/53-M_26pMqU7vY.md) — Yonatan Zusman
- [Six Months Living with a Personal Agent: What Works, What Broke, What I Learned](/wiki/talks/2026/54-295ekDqnbmY.md) — Dvir Arad
- [Your Agent Failed. You Blamed The Model. You Were Wrong.](/wiki/talks/2026/55-C5mHT025Qe0.md) — Daniel Ostrovsky
- [Scaling AI Image Generation: Patterns That Actually Hold Up](/wiki/talks/2026/57-760tS4kBUhU.md) — Dina Matveev

### 2025

- [Wildlife S.O.S.: Why Isn't There an App for that?](/wiki/talks/2025/10-1mFHqZDUlt4.md) — Daniella Karni-Harel
- [From Chat to Everything: Building Reusable AI Infrastructure Across All Platforms](/wiki/talks/2025/19-Lwu_KVuOktU.md) — Jenia Barabanov
- [Seven Process Optimization Techniques That Just Work](/wiki/talks/2025/22-_Qgn3qRX6Hw.md) — Uri Lifshitz
- [Timeouts, Retries and the Devil](/wiki/talks/2025/44-wGf2Y6wkESw.md) — Alon Nativ
- [From Spacecraft Docking to API Hacking: Integration Lessons Across 50 Years](/wiki/talks/2025/46-xLBB0utzYs0.md) — Robert Barron
- [Protecting your LLM Based Service from Fraud & Abuse - the Base44 Story](/wiki/talks/2025/47-vzzb1GpAWrI.md) — Oren Karmi
- [Curiosity Driven Development](/wiki/talks/2025/50-a2djnPt4gsY.md) — Gwen Shapira
- [Micro Service - Mega Cost: Architectural Styles and Their Hidden Price Tags](/wiki/talks/2025/54-n53OrKRjHUI.md) — Devora Roth Goldshmidt
- [Dali's DAL - Designing a Data Access Layer Like an Artist](/wiki/talks/2025/55-_yV5t-lLlmU.md) — Inbal Levi

### 2024

- [AI, SQL, and GraphQL Walk into a Fertility Clinic… LLM-based development](/wiki/talks/2024/12-LU4nMmgBoCc.md) — Shirli Di Castro Shashua
- [Unlocking the Staff Engineer Achievement: Leveling Up from IC](/wiki/talks/2024/16-RKbEZHAt33U.md) — Orit Wasserman
- [Winning the Performance Race](/wiki/talks/2024/17-SKyHuxl92ZQ.md) — Gil Eckstein
- [Losing your Components' Head](/wiki/talks/2024/19-V2W_D2s_0bw.md) — Gil Fink
- [Breaking the Limits of Content Scale](/wiki/talks/2024/26-wVe19dQGbms.md) — Shir Magen
- [Beyond Big O: real world performance explained](/wiki/talks/2024/36-MVkIplMDDSk.md) — Avishai Ish Shalom
- [The Second-Fastest Kind of Code](/wiki/talks/2024/39-PmyBgLckW8A.md) — Tal Tiano Einat
- [From a Backend Developer to DevOps - THE FORCE AWAKENS](/wiki/talks/2024/45-cAvBDGMDsoY.md) — Mey Beisaron
- [FormatAI: Structuring Unstructured Text using generative AI](/wiki/talks/2024/47-kpqYcjoVmoI.md) — Oren Matar
- [Decoding the DNA of Innovation: The Dynamic Landscape of C++ Standardization](/wiki/talks/2024/49-mydvwR4IRVE.md) — Inbal Levi
- [Building Resilience: A Journey of Crafting and Validating Our DR Plan](/wiki/talks/2024/54-wY3GHppd4l0.md) — Yedidya Schwartz

### 2022

- [What’s Next, or, how we messed up the WWW, and how to fix it!](/wiki/talks/2022/02-pCY09FDvC5I.md) — Joel Spolsky
- [One Platform to Serve Them All - From Service Duplication to Platform Architecture](/wiki/talks/2022/11-3XK7JOLNomY.md) — Daphna Regev
- [The cache that broke the camel's back](/wiki/talks/2022/12-MKnc31NWIOs.md) — Rami Stern
- [SigTERM - everything that has a beginning has an end](/wiki/talks/2022/19-F--DUGfIgYk.md) — Alon Nisser
- [5 Mistakes We Made in A/B Testing (We Made Them so You Don’t Have To!)](/wiki/talks/2022/22-Lh4c2Pp5wW8.md) — Nurit Moscovici
- [Designing for production: Stability patterns and antipatterns](/wiki/talks/2022/23-zX8kXNW0Vn0.md) — Amir Belgi
- [Hardware/software co-design - what does it mean from the software perspective?](/wiki/talks/2022/24-gPBwtckdHL4.md) — Anat Heilper
- [How I became the world's first Quantum DevOps engineer](/wiki/talks/2022/25-D15eKbqqmDc.md) — Shahak Lahav
- [The DX anthology: Volume 3, Chapter 8](/wiki/talks/2022/27-mlybXXeWZpw.md) — Itay Maman
- [It’s time for relational databases to focus on developers](/wiki/talks/2022/31-4alePSc9DVg.md) — Shlomi Noach
- [What the Premier League can teach us about Zero Trust Security](/wiki/talks/2022/33-YSC6mVUx25w.md) — Michal Davidson
- [How to keep solid engineering skills as an Engineering Manager?](/wiki/talks/2022/34-3Kz5YgXmRjQ.md) — Oren Ellenbogen
- [Building A Programmer's Second Brain](/wiki/talks/2022/35-bTMVk22FCkA.md) — Guy Wiener
- [Protect Your Code From Cognitive Load](/wiki/talks/2022/37-uNq2Inls1J4.md) — Guy Erez
- [Antifragile Teams - how to build teams that gain from disorder and randomness](/wiki/talks/2022/41-CKQ5hIUVano.md) — Guy Grinapell
- [יוני ויפתח - ככה לא כותבים קוד](/wiki/talks/2022/46-OjA5sxDzz0Y.md)
- [Architecture - I don’t think it means what you think it means](/wiki/talks/2022/49-7Yi9uBe-LMg.md) — Omri Fima & Yossi Shmueli

### 2021

- [The Reboot, Reloaded](/wiki/talks/2021/02-dEjeS2avtis.md) — Avishai Ish Shalom
- [Board Games Frontend Joyride](/wiki/talks/2021/05-QolZN1oxI3Q.md) — Shay Davidson
- [Maintaining an Open Source - The Good, Bad & Ugly](/wiki/talks/2021/10-q_tBjaKlDPI.md) — Ohad Shai
- [Everything You Always Wanted to Know About Data Mesh* (*But Were Afraid to Ask)](/wiki/talks/2021/13-VIJmFlkUVMU.md) — Erez Lotan
- [Scale Up the Architecture - Divergence vs. Convergence](/wiki/talks/2021/16-OdcOH78KLaM.md) — Roni Cohen
- [ESM in Node.js: a tangled tale of asynchronicity, compatibility, and people](/wiki/talks/2021/21-FyUrfol7EMw.md) — Gil Tayar
- [Architecting for a Reasonable Future](/wiki/talks/2021/22-1_MDwZVh99o.md) — Tomer Gabel
- [How to REVERSE a Giant Arch Decision](/wiki/talks/2021/35-0q74ehl0AXI.md) — Pavel Brodsky
- [A Brief History of Data](/wiki/talks/2021/46-Tz9pbW8E4PE.md) — Josef Goldstein
- [My Personal Technical co-founder Story - What's my Job Here?](/wiki/talks/2021/47-6QMzUnQ-3yw.md) — Amichai Schreiber
- [Non-developers can Easily use your Public API - Ask me How](/wiki/talks/2021/53-NyKBy1suyWo.md) — Yonatan Maman

### 2020

- [The Art of Performance - A Panel Discussion](/wiki/talks/2020/02-JWknJNtOnVU.md) — Tamar Rucham, Adam Lev Libfeld & Guy Kobrinsky
- [The Architectural Transformations of Building Corvid](/wiki/talks/2020/03-n3z7u79VSkM.md) — Yoav Abrahami
- [Panel: Successfully Working with Microservices Architectures](/wiki/talks/2020/04-3DzAqfUcp-4.md)
- [Keep your Logic Close and Your Data Closer - How to Share data Between Services](/wiki/talks/2020/05-GB1IXhqEn70.md) — Yonatan Maman
- [Bizzabo Transformation During COVID-19](/wiki/talks/2020/15-tT99auaS0jE.md) — Boaz Katz & Chen Salmon

### 2019

- [Googlies! Grubbers! Lollies! How cricket helped us improve our throughput by 200%](/wiki/talks/2019/04-aejjRzjGYOE.md) — Ethan Pransky
- [Computerstones - lessons from 40 years of programming](/wiki/talks/2019/16-ZkapfiszoVE.md) — Atzmon Ghilai
- [Better Software Design With Mind Maps](/wiki/talks/2019/18-0Lfm4xBjEjw.md) — Rina Artstain
- [Microservices: A retrospective](/wiki/talks/2019/19-cR0d0hIpkxI.md) — Tomer Gabel
- [Conjure: simple, polyglot RPC](/wiki/talks/2019/23-vnwovI3C3V8.md) — Robert Fink
- [Lessons from building deep learning recommendation systems](/wiki/talks/2019/26-VC0aBzpTsgo.md) — Inbar Naor
- [Data Driven - I don't think it means what you think it means](/wiki/talks/2019/37-lq6lvIkA5VM.md) — Erez Lotan
- [Metorikku: spark ETL made super simple](/wiki/talks/2019/46-GicM1h9KVl4.md) — Liran Yogev
- [Ensuring 100% uptime in the cloud of failing GPUs](/wiki/talks/2019/50-ap5QD9yeqss.md) — Jonatan Bien
- [A scalable, available, searchable and near realtime system. but at what cost?](/wiki/talks/2019/53-_KQCLIwa5qM.md) — Tamar Rucham
- [Abstractions All the Way Down](/wiki/talks/2019/66-AB6cMvCt_0Q.md) — Hila Noga
- [You don’t have a production environment](/wiki/talks/2019/67-FEMf2prhZ-4.md) — Avishai Ish Shalom
- [Scaling Production data across Microservices @ Fiverr](/wiki/talks/2019/69-cZnlssdwG4Y.md) — Erik Ashepa
- [React Native - Under The Bridge](/wiki/talks/2019/76-2eZ4G-loZkY.md) — Chen Feldman

### 2018

- [Same same, but different: Lessons learned from building the same feature twice a 1Y/ Shachar Brenner](/wiki/talks/2018/06-WgbX7vWCOPA.md)
- [Micro Frontends Architecture & in practice](/wiki/talks/2018/13-wRiIXm-Z2ck.md) — Idan Levin
- [REST in peace? - cause APIs are much more than REST](/wiki/talks/2018/17-4a8CM1vzjIs.md) — Yonatan Maman
- [How shit works: Time](/wiki/talks/2018/19-1rD--ADwX3I.md) — Tomer Gabel
- [How I Built Klarna's Experimentation System, and a LISP](/wiki/talks/2018/35-DtsaKDSbVoc.md) — Dotan Nahum
- [Going Full Rewrite - The Incremental Way](/wiki/talks/2018/36-TK_u496ZE4Q.md) — Alex Badyan
- [To DB or not to DB, or, Why Databases are like Religions](/wiki/talks/2018/37-iL8GUwvUqqw.md) — Amit Lichtenberg
- [Storing your data in the cloud: doing it right](/wiki/talks/2018/39-Lf4WULRsUQI.md) — Orit Wasserman
- [Software engineers - let's crash the Deep Learning party!](/wiki/talks/2018/45-958313v1CfY.md) — Jenny Abramov
- [After analyzing 30,000 SQL queries, these are the top mistakes developers make](/wiki/talks/2018/46-65yjjYfUPVE.md) — Tomer Shay Shimshi
- [Quotes and Adages every developer must know](/wiki/talks/2018/55-lsJUQuGngVw.md) — Erez Lotan

### 2017

- [Reversim Summit 2017 Clip](/wiki/talks/2017/01-ltY6Ut9bGOw.md)
- [Moving Fast At Scale](/wiki/talks/2017/03-Qa25xSpYGb4.md) — Randy Shoup
- [Build a High-Performance Microservices Architecture with NATS.io & Golang](/wiki/talks/2017/04-kvc6fE9yPr8.md) — Uri Shamay
- [Redis Modules and The Joy of specificity](/wiki/talks/2017/06-_EUMawqEfyc.md) — Adam Lev Libfeld
- [Future of Serverless](/wiki/talks/2017/09-GWQbnpFpSJc.md) — Yoav Abrahami
- [Slaying the dragon - How to re-write a monolith into micro services and stay alive](/wiki/talks/2017/10-k16gXpiQNjc.md) — Dalia Simons
- [Open for Business: How Thinking "Productly Open" Will Save You Time](/wiki/talks/2017/33-AGevNM5dAeY.md) — Danny Albocher
- [Graph computation framework for SPARK](/wiki/talks/2017/39-ariZeH1QUZA.md) — Elior Malul
- [Saving up for technical debt - how to prepare so you don't go bankrupt](/wiki/talks/2017/41-oYZu2u76otk.md) — Elad Amit
- [Programming IS(!) Philosophy](/wiki/talks/2017/43-13ykkP8b4LE.md) — Nir Rubinstein
- [It ain't necessarily so!](/wiki/talks/2017/44-TW3X7i4-QYM.md) — Victor Bronstein
- [Effective Software Design (ESD)](/wiki/talks/2017/45-7s_zfHHUnqI.md) — Lior Bar On
- [איך באג בשער של החניון של הקלפי כמעט עלה לאבי גבאי בפריימריז](/wiki/talks/2017/56-md8uf3Yo5h8.md) — Itai Friendinger
- [An Abridged Guide to Event Sourcing](/wiki/talks/2017/57-AvRnY9pDmSw.md) — Tomer Gabel
- [Cheat, Scale, Win](/wiki/talks/2017/59-NSNmwETCCh0.md) — Adam Lev Libfeld

### 2016

- [Performance Limitations of React Native and How to Overcome Them](/wiki/talks/2016/05-VOBHQCQ9Xs4.md) — Tal Kol
- [Subdivision - a tiny library for building highly decoupled and modular web apps](/wiki/talks/2016/11-fZy1tO3SGW4.md) — Boris Kozorovitzky
- [Software Punk: examining controversial ideas in Software Development](/wiki/talks/2016/12-D9vFLE3lR-0.md) — Lior Bar-On
- [Dealing with "Conway law"](/wiki/talks/2016/16-3tqCXNJg1Nk.md) — Guy Doulberg
- [Handling millions of connections in Cowboy using Elixir](/wiki/talks/2016/18-Tck4DQkL-Us.md) — Joey Feldberg
- [Simple, Battle Proven, Microservices Strategy](/wiki/talks/2016/21-Rc1K1CXjb7s.md) — Erez Lotan
- [DevOps paradigm in R&D day-to-day](/wiki/talks/2016/25-nEu8zAIqTRQ.md) — Adi Shacham-Shavit
- [Journey to the Realtime Analytics in Extreme Growth](/wiki/talks/2016/26-kuJ--_yWKYM.md) — Yulia Trakhtenberg
- [MicroApps Architecture -- The way to do microservices for web apps](/wiki/talks/2016/30-XtHCs2odiec.md) — Yonatan Maman
- [Functional Programming Paradigms in Software Architecture](/wiki/talks/2016/37-mBTv4g7xdgU.md) — Nir Rubinstein
- [How to Build a Micro-services Infrastructure In 7 Days](/wiki/talks/2016/49-RjNV6Iw6uME.md) — Gil Tayar

### 2015

- [Storm in under a second](/wiki/talks/2015/06-zcqcZ_0d5Lk.md) — Reem Bensimhon
- [open source, Accord: A sane validation library for Scala](/wiki/talks/2015/10-AyjrAfLQfBw.md) — Tomer Gabel
- [Scaling with microservices architecture and multi-cloud platforms](/wiki/talks/2015/23-AKuCYI7pKt0.md) — Aviran Mordo
- [Interactive Deep Analytics Dashboard](/wiki/talks/2015/26-klVngDBpceU.md) — Yaniv Shalev
- [Isomorphic Javascript - The Next Big Thing in Web Development](/wiki/talks/2015/27-XGo-GjbaL9U.md) — Elad Levy

### 2014

- [Software Architecture](/wiki/talks/2014/09-HoiLV_6b_qg.md) — Yoav Abrahami
- [Scaling Extending and Expanding your application through messaging](/wiki/talks/2014/12-VPaKFBQxIBI.md) — Avi Tzurel
- [PostgreSQL + JSON -- the best of both worlds](/wiki/talks/2014/14-WUhM13j2aCk.md) — Hadar Davidovich
- [Ignites - Top video lectures that every developer should see](/wiki/talks/2014/30-TNpQzMX30yQ.md) — Yoav Rubin
- [Ignites - Monads in 5 minutes!](/wiki/talks/2014/31--GJq0sAqOOY.md) — Shay Elkin
- [Concurrency and Multi-Threading Demystified](/wiki/talks/2014/46-haJp9GxLzOE.md) — Haim Yadid
- [Proper Unit Tests](/wiki/talks/2014/54-kl0BOJ8xu3U.md) — Omer Lachish-Rauchwerger
- [Automating Machine Learning from Lab to Production](/wiki/talks/2014/56-nySEJG0ojYE.md) — Ofer Ron

### 2013

- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami
- [Streaming BI](/wiki/talks/2013/29-Yo5EKwpGLto.md) — Haggai Sachar
- [To provide & serve...content](/wiki/talks/2013/31-wle8Qghlzu0.md) — Royi Benyossef
