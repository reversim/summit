# Scalability

High availability, performance optimization, caching, and handling massive traffic growth.

71 talks, 2013–2026.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community approaches scalability through a lens of first principles, mechanical sympathy, and the reality of distributed systems. Rather than relying on silver bullets like quick-fix caching layers, automated scaling, or brute-force cloud elasticity, engineers emphasize deep architectural alignment with business constraints and data flow. Across various domains—from high-throughput financial platforms and event-driven backends to web applications and AI workloads—speakers consistently warn that naive performance optimizations often mask architectural flaws. True scalability requires careful queue management, thoughtful handling of timeouts and retries, and designing for graceful degradation when systems approach capacity.

## Start here

- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami (2013)
- [Googlies! Grubbers! Lollies! How cricket helped us improve our throughput by 200%](/wiki/talks/2019/04-aejjRzjGYOE.md) — Ethan Pransky (2019)
- [Throttling your service: the good, the bad and the ugly](/wiki/talks/2024/24-teloyUxPAyc.md) — Yonatan Zusman (2024)

## How it changed over the years

Over the years, the conversation on scalability has expanded from traditional web infrastructure and relational database scaling to encompass modern cloud-native architectures, distributed message queues, and heavy AI workloads. In the early years (2013-2016), talks focused heavily on breaking down monolithic architectures into microservices, database partitioning, and optimizing browser versus server caching. By the late 2010s and early 2020s, the focus shifted toward advanced resilience patterns, event sourcing, chaos engineering, and overcoming cloud-native pitfalls like autoscaling feedback loops. In the most recent period leading up to 2026, the community has grappled with the massive computational demands and cost explosions of generative AI and video generation models, returning to fundamentals like hardware acceleration, prompt optimization, caching, and cost-aware system design.

## Themes

### Caching and Early Computation

Strategies for reducing latency and database load through browser caching, immutable assets, background updates, and pre-computed results.

- [I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) — Dimitri Krassovski & Eugene Olshenbaum (2013)
- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami (2013)
- [Searching Billions of Documents with Redis](/wiki/talks/2017/29-tgDpQUiykjg.md) — Dvir Volk (2017)
- [Cheat, Scale, Win](/wiki/talks/2017/59-NSNmwETCCh0.md) — Adam Lev Libfeld (2017)
- [The cache that broke the camel's back](/wiki/talks/2022/12-MKnc31NWIOs.md) — Rami Stern (2022)
- [The Second-Fastest Kind of Code](/wiki/talks/2024/39-PmyBgLckW8A.md) — Tal Tiano Einat (2024)
- [4+3 Strategies to Boost Your Caches](/wiki/talks/2026/53-M_26pMqU7vY.md) — Yonatan Zusman (2026)

### Distributed Systems, Consensus, and CAP Theorem

Navigating trade-offs between consistency and availability, managing replication topologies, and designing fault-tolerant consensus systems.

- [Scaling-out datastores and the CAP theorem](/wiki/talks/2014/10-78PApLdvOQo.md) — Yoav Abrahami (2014)
- [Orchestrator: MySQL high availability and management](/wiki/talks/2017/25-dd4p8V8C1Ak.md) — Shlomi Noach (2017)
- [Consensus: Quorum, Minority Quorum, Administered Quorum, and Beyond](/wiki/talks/2025/02-DWC1tqvPNJQ.md) — Shlomi Noach (2025)

### Queues, Throttling, and Resilience

Managing asynchronous operations, preventing cascading failures with proper timeouts, retry budgets, and automated load shedding.

- [Reactive by Example](/wiki/talks/2015/20-IPPoyxSwgC4.md) — Eran Harel (2015)
- [Event Sourcing Scaling - Pay Less, Do More](/wiki/talks/2018/31-p0oe2BPl6zw.md) — Michael Feinstein (2018)
- [Googlies! Grubbers! Lollies! How cricket helped us improve our throughput by 200%](/wiki/talks/2019/04-aejjRzjGYOE.md) — Ethan Pransky (2019)
- [Throttling your service: the good, the bad and the ugly](/wiki/talks/2024/24-teloyUxPAyc.md) — Yonatan Zusman (2024)
- [Beyond Big O: real world performance explained](/wiki/talks/2024/36-MVkIplMDDSk.md) — Avishai Ish Shalom (2024)
- [Real-time Market Event Notifications: Plus500's Scalable Fanout Architecture](/wiki/talks/2024/04-2SLUiD4Xc1E.md) — Gal Bar (2024)
- [Timeouts, Retries and the Devil](/wiki/talks/2025/44-wGf2Y6wkESw.md) — Alon Nativ (2025)

### Monolith Decomposition and Microservices

Transitioning from monolithic applications to modular service-oriented architectures, event-driven messaging, and multi-cloud platforms.

- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami (2013)
- [Scaling Extending and Expanding your application through messaging](/wiki/talks/2014/12-VPaKFBQxIBI.md) — Avi Tzurel (2014)
- [Scaling with microservices architecture and multi-cloud platforms](/wiki/talks/2015/23-AKuCYI7pKt0.md) — Aviran Mordo (2015)
- [Build a High-Performance Microservices Architecture with NATS.io & Golang](/wiki/talks/2017/04-kvc6fE9yPr8.md) — Uri Shamay (2017)
- [Keep your Logic Close and Your Data Closer - How to Share data Between Services](/wiki/talks/2020/05-GB1IXhqEn70.md) — Yonatan Maman (2020)

### Scaling AI and Heavy Compute Workloads

Overcoming computational bottlenecks in video generation, large language models, and machine learning pipelines through hardware optimization and cost awareness.

- [Automating Machine Learning from Lab to Production](/wiki/talks/2014/56-nySEJG0ojYE.md) — Ofer Ron (2014)
- [From a Minute to a Second: Hardcore Engineering Behind Making Video Generation Fast](/wiki/talks/2026/07-ClYXL_LYAGg.md) — Barak Yoresh (2026)
- [Scaling AI Image Generation: Patterns That Actually Hold Up](/wiki/talks/2026/57-760tS4kBUhU.md) — Dina Matveev (2026)

## Different views

- Speakers present contrasting views on the efficacy and risks of autoscaling, where some view it as a necessary cloud elasticity mechanism while others argue it acts as a cost optimization trap that introduces harmful feedback loops during outages. [2018: Event Sourcing Scaling - Pay Less, Do More](/wiki/talks/2018/31-p0oe2BPl6zw.md) [2026: Autoscaling: Cost Optimization Turned Reliability Nightmare](/wiki/talks/2026/50-cFqSZ1vr5gM.md)
- Some talks emphasize removing server-side caches entirely to avoid invalidation complexity and direct database bottlenecks, while others advocate for advanced multi-layered caching, eager loading, and in-memory stores to handle extreme traffic. [2013: I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) [2013: Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) [2022: The cache that broke the camel's back](/wiki/talks/2022/12-MKnc31NWIOs.md) [2026: 4+3 Strategies to Boost Your Caches](/wiki/talks/2026/53-M_26pMqU7vY.md)

## Related topics

[Architecture](/wiki/topics/architecture.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Performance](/wiki/topics/performance.md), [Databases](/wiki/topics/databases.md), [Infrastructure](/wiki/topics/infrastructure.md)

## All talks

### 2026

- [From a Minute to a Second: Hardcore Engineering Behind Making Video Generation Fast](/wiki/talks/2026/07-ClYXL_LYAGg.md) — Barak Yoresh
- [Optimization in 3D: Cost Aware AI Development](/wiki/talks/2026/22-18FLBtbd-Ww.md) — Mica Rubinson
- [Autoscaling: Cost Optimization Turned Reliability Nightmare](/wiki/talks/2026/50-cFqSZ1vr5gM.md) — Avishai Ish-Shalom
- [4+3 Strategies to Boost Your Caches](/wiki/talks/2026/53-M_26pMqU7vY.md) — Yonatan Zusman
- [Scaling AI Image Generation: Patterns That Actually Hold Up](/wiki/talks/2026/57-760tS4kBUhU.md) — Dina Matveev

### 2025

- [Consensus: Quorum, Minority Quorum, Administered Quorum, and Beyond](/wiki/talks/2025/02-DWC1tqvPNJQ.md) — Shlomi Noach
- [The Fourth Revolution: How AI is Redefining Our Era](/wiki/talks/2025/12-WfWBwWPY4c0.md) — Hila Chefer
- [Not Broken Yet: Observability Beyond the Obvious](/wiki/talks/2025/15-PpF3gOQoRiQ.md) — Oren Efraim
- [Timeouts, Retries and the Devil](/wiki/talks/2025/44-wGf2Y6wkESw.md) — Alon Nativ

### 2024

- [Real-time Market Event Notifications: Plus500's Scalable Fanout Architecture](/wiki/talks/2024/04-2SLUiD4Xc1E.md) — Gal Bar
- [Throttling your service: the good, the bad and the ugly](/wiki/talks/2024/24-teloyUxPAyc.md) — Yonatan Zusman
- [Breaking the Limits of Content Scale](/wiki/talks/2024/26-wVe19dQGbms.md) — Shir Magen
- [Beyond Big O: real world performance explained](/wiki/talks/2024/36-MVkIplMDDSk.md) — Avishai Ish Shalom
- [The Second-Fastest Kind of Code](/wiki/talks/2024/39-PmyBgLckW8A.md) — Tal Tiano Einat

### 2022

- [The Unique Challenges of Data-rich UI Applications](/wiki/talks/2022/06-r2Sdvo4E3Do.md) — Hava Babay-Adi
- [The cache that broke the camel's back](/wiki/talks/2022/12-MKnc31NWIOs.md) — Rami Stern
- [Getting to Love Incidents](/wiki/talks/2022/40-pb-8jChZAsE.md) — Oleg Chernoguz
- [Architecture - I don’t think it means what you think it means](/wiki/talks/2022/49-7Yi9uBe-LMg.md) — Omri Fima & Yossi Shmueli

### 2021

- [The Reboot, Reloaded](/wiki/talks/2021/02-dEjeS2avtis.md) — Avishai Ish Shalom
- [WebRTC for Live Video Streaming](/wiki/talks/2021/03-ym_U2Nm6qXM.md) — Evyatar Rosner
- [Let's Build a Load Balancer](/wiki/talks/2021/12-Fi-jIiI6IM0.md) — Amir Hadadi
- [Individual Contributor Roles Are Actually All About Teamwork](/wiki/talks/2021/38-4cCluLk4Ni4.md) — Tomer Brosh

### 2020

- [Welcome Session - Day 1 and Introduction - Invincibility & Excellence Tracks](/wiki/talks/2020/01-1VbkG9CaoU8.md)
- [The Architectural Transformations of Building Corvid](/wiki/talks/2020/03-n3z7u79VSkM.md) — Yoav Abrahami
- [Keep your Logic Close and Your Data Closer - How to Share data Between Services](/wiki/talks/2020/05-GB1IXhqEn70.md) — Yonatan Maman

### 2019

- [Googlies! Grubbers! Lollies! How cricket helped us improve our throughput by 200%](/wiki/talks/2019/04-aejjRzjGYOE.md) — Ethan Pransky
- [“Micro Frontends”- You Keep Using That Word...](/wiki/talks/2019/06-Q5p2L-gVR04.md) — Shem Magnezi
- [How to grow and stay small?](/wiki/talks/2019/15-PjIQzcx8kRc.md) — Gal Bar
- [From Clever code to Better code](/wiki/talks/2019/22-IHmgcO4Gaw0.md) — Dror Helper
- [Public Cloud vs Private Data Center deployments](/wiki/talks/2019/25-2LcRJd3Mq5E.md) — Benny Schnaider
- [Bundling at scale: How Javascript bundling works at Facebook](/wiki/talks/2019/44-OvHsP5bUmMY.md) — Noam Elboim
- [“Show Me the Garbage!”, Understanding Garbage Collection](/wiki/talks/2019/52--nGvI8NFrS8.md) — Haim Yadid
- [You don’t have a production environment](/wiki/talks/2019/67-FEMf2prhZ-4.md) — Avishai Ish Shalom

### 2018

- [Progressive Web Applications and an Offline First Mentality](/wiki/talks/2018/12-6JEjnxlwNuM.md) — Omer Goldberg
- [Event Sourcing Scaling - Pay Less, Do More](/wiki/talks/2018/31-p0oe2BPl6zw.md) — Michael Feinstein

### 2017

- [Build a High-Performance Microservices Architecture with NATS.io & Golang](/wiki/talks/2017/04-kvc6fE9yPr8.md) — Uri Shamay
- [What do we care about?](/wiki/talks/2017/21-u_eX8vW5mM4.md) — Nir Kriss
- [Orchestrator: MySQL high availability and management](/wiki/talks/2017/25-dd4p8V8C1Ak.md) — Shlomi Noach
- [Chaos Drills FTW - Introducing GomJabbar](/wiki/talks/2017/28-Jecwwd_xoiI.md) — Eran Harel
- [Searching Billions of Documents with Redis](/wiki/talks/2017/29-tgDpQUiykjg.md) — Dvir Volk
- [Being a remote site doesn’t have to suck / Hagai Levin & Noy Gabay](/wiki/talks/2017/35-tTmvz_EusjY.md) — חגי לוין ונוי גבאי
- [Saving up for technical debt - how to prepare so you don't go bankrupt](/wiki/talks/2017/41-oYZu2u76otk.md) — Elad Amit
- [To err is human: Introduction to modern safety thinking](/wiki/talks/2017/42-vhYiL9xxwuE.md) — Avishai Ish Shalom
- [It ain't necessarily so!](/wiki/talks/2017/44-TW3X7i4-QYM.md) — Victor Bronstein
- [Baptism By Fire - why production issues make you a better developer](/wiki/talks/2017/46-kELjS_che_M.md) — Adi Belan
- [Do we need yet another web framework](/wiki/talks/2017/49-_Q3yUb3yADc.md) — Shimi Bar
- [Cheat, Scale, Win](/wiki/talks/2017/59-NSNmwETCCh0.md) — Adam Lev Libfeld
- [The Hall of Shame](/wiki/talks/2017/60-wC_GIP_C4fc.md)

### 2016

- [A call out to engineers to become product managers](/wiki/talks/2016/04-Kh5WMFue5do.md) — Yuval Samet
- [Handling millions of connections in Cowboy using Elixir](/wiki/talks/2016/18-Tck4DQkL-Us.md) — Joey Feldberg
- ["Operations" - you keep using that word, but I don’t think it means ...](/wiki/talks/2016/23-PfCeK6bxmoA.md) — Avishai Ish-Shalom
- [10 Real problems and solutions for your Build & Deploy process](/wiki/talks/2016/24-H5Yo5a8SG6g.md) — Ariel Moskovich
- [Cloud Patterns](/wiki/talks/2016/29-fQjshljdEdA.md) — Tamir Dresher
- [Hardware Transactional Memory - Why You Should Care](/wiki/talks/2016/44-gRUXJRTvjqM.md) — Uri Shamay

### 2015

- [Continious Deployment with Docker](/wiki/talks/2015/02-9z8safOdyFE.md) — Ariel Moskovich
- [Reactive by Example](/wiki/talks/2015/20-IPPoyxSwgC4.md) — Eran Harel
- [Scaling up your R&D group](/wiki/talks/2015/22-sHOPesMeAiU.md) — Avi Wortzel
- [Scaling with microservices architecture and multi-cloud platforms](/wiki/talks/2015/23-AKuCYI7pKt0.md) — Aviran Mordo
- [Interactive Deep Analytics Dashboard](/wiki/talks/2015/26-klVngDBpceU.md) — Yaniv Shalev
- [How to Create a Native-Like experience in the Mobile Web](/wiki/talks/2015/33-aFL33q2U7eM.md) — Amit Zur

### 2014

- [The unbearable lightness of Meteor web apps development](/wiki/talks/2014/06-7bi7Khov8Zs.md) — Udi Bauman
- [Software Architecture](/wiki/talks/2014/09-HoiLV_6b_qg.md) — Yoav Abrahami
- [Scaling-out datastores and the CAP theorem](/wiki/talks/2014/10-78PApLdvOQo.md) — Yoav Abrahami
- [Scaling Extending and Expanding your application through messaging](/wiki/talks/2014/12-VPaKFBQxIBI.md) — Avi Tzurel
- [Scale up your thinking- Reactive programming with Scala and Akka](/wiki/talks/2014/13-hi1pz0IPkr0.md) — Yardena Meiman and Lior Shapsa
- [The Hall of Shame](/wiki/talks/2014/52-JgEXPmkL5pg.md)
- [Automating Machine Learning from Lab to Production](/wiki/talks/2014/56-nySEJG0ojYE.md) — Ofer Ron

### 2013

- [I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) — Dimitri Krassovski & Eugene Olshenbaum
- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami
- [Panel Startups, moderated](/wiki/talks/2013/20-8go-a2KpOvE.md) — Danny Cohen
- [Kenshoo and the GreenPlum](/wiki/talks/2013/24-hGF-Y1uFZyE.md) — Lior Harel
