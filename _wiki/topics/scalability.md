# Scalability

High availability, performance optimization, caching, and handling massive traffic growth.

66 talks, 2013–2025.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

Scalability at the Reversim Summit is approached not merely as a matter of adding hardware or following rigid theoretical rules like Big O notation, but as a holistic discipline encompassing architecture, caching, queuing theory, and operational resilience. The Reversim community consistently emphasizes that scaling requires careful management of trade-offs—such as consistency versus availability in distributed systems, or data freshness versus read speed in caching layers. Speakers repeatedly warn that quick fixes, over-engineered layers, and naive caching often mask underlying architectural flaws rather than solving them.

## Start here

- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami (2013)
- [Scaling-out datastores and the CAP theorem](/wiki/talks/2014/10-78PApLdvOQo.md) — Yoav Abrahami (2014)
- [Beyond Big O: real world performance explained](/wiki/talks/2024/36-MVkIplMDDSk.md) — Avishai Ish Shalom (2024)

## How it changed over the years

Discussions on scalability evolved significantly from 2013, when early web infrastructure talks focused on basic monolith scaling, database indexing, and avoiding premature caching (2013/02-b-Lt5SI72cM, 2013/18-C5XRptocF90). By 2014 and 2015, the focus shifted heavily toward microservices, reactive programming, container orchestration with Docker, and distributed consensus (2014/10-78PApLdvOQo, 2014/12-VPaKFBQxIBI, 2015/02-9z8safOdyFE). In the late 2010s and early 2020s, talks matured into advanced operational practices, including chaos engineering, multi-tenant architectures, service mesh communication, and load-shedding mechanisms (2017/28-Jecwwd_xoiI, 2019/67-FEMf2prhZ-4, 2021/12-Fi-jIiI6IM0). By 2024 and 2025, engineering concerns had advanced to complex queuing dynamics, statistical percentile monitoring, fine-grained timeout and retry budgeting, and the application of foundational queuing theory over simple algorithmic complexity (2024/36-MVkIplMDDSk, 2025/15-PpF3gOQoRiQ, 2025/44-wGf2Y6wkESw).

## Themes

### Caching and Data Optimization

Explores strategies for effective caching, immutable assets, and managing storage bottlenecks across web applications and databases.

- [I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) — Dimitri Krassovski & Eugene Olshenbaum (2013)
- [Searching Billions of Documents with Redis](/wiki/talks/2017/29-tgDpQUiykjg.md) — Dvir Volk (2017)
- [The cache that broke the camel's back](/wiki/talks/2022/12-MKnc31NWIOs.md) — Rami Stern (2022)

### Distributed Systems and Architecture

Focuses on breaking down monolithic applications into microservices, managing distributed datastores, and navigating the CAP theorem.

- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami (2013)
- [Scaling-out datastores and the CAP theorem](/wiki/talks/2014/10-78PApLdvOQo.md) — Yoav Abrahami (2014)
- [Scaling Extending and Expanding your application through messaging](/wiki/talks/2014/12-VPaKFBQxIBI.md) — Avi Tzurel (2014)
- [Scaling with microservices architecture and multi-cloud platforms](/wiki/talks/2015/23-AKuCYI7pKt0.md) — Aviran Mordo (2015)

### Resilience, Throttling, and Recovery

Examines techniques for handling extreme traffic spikes, implementing automated throttling, managing timeouts, and recovering from failures.

- [Chaos Drills FTW - Introducing GomJabbar](/wiki/talks/2017/28-Jecwwd_xoiI.md) — Eran Harel (2017)
- [Throttling your service: the good, the bad and the ugly](/wiki/talks/2024/24-teloyUxPAyc.md) — Yonatan Zusman (2024)
- [Timeouts, Retries and the Devil](/wiki/talks/2025/44-wGf2Y6wkESw.md) — Alon Nativ (2025)

### Queuing Theory and Real-World Performance

Analyzes how real-world performance deviates from theoretical Big O bounds by applying queuing theory, statistical percentiles, and Little's law.

- [Googlies! Grubbers! Lollies! How cricket helped us improve our throughput by 200%](/wiki/talks/2019/04-aejjRzjGYOE.md) — Ethan Pransky (2019)
- [Beyond Big O: real world performance explained](/wiki/talks/2024/36-MVkIplMDDSk.md) — Avishai Ish Shalom (2024)
- [Not Broken Yet: Observability Beyond the Obvious](/wiki/talks/2025/15-PpF3gOQoRiQ.md) — Oren Efraim (2025)

## Different views

- While some early scaling strategies advocate for removing application-level caches entirely to avoid complex invalidation and direct traffic straight to the database, other talks emphasize implementing sophisticated multi-tier caching and in-memory structures to reduce latency. [2013: I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) [2013: Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) [2022: The cache that broke the camel's back](/wiki/talks/2022/12-MKnc31NWIOs.md)

## Related topics

[Architecture](/wiki/topics/architecture.md), [Microservices](/wiki/topics/microservices.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Performance](/wiki/topics/performance.md)

## All talks

### 2025

- [Consensus: Quorum, Minority Quorum, Administered Quorum, and Beyond](/wiki/talks/2025/02-DWC1tqvPNJQ.md) — Shlomi Noach
- [The Fourth Revolution: How AI is Redefining Our Era](/wiki/talks/2025/12-WfWBwWPY4c0.md) — Hila Chefer
- [Not Broken Yet: Observability Beyond the Obvious](/wiki/talks/2025/15-PpF3gOQoRiQ.md) — Oren Efraim
- [Timeouts, Retries and the Devil](/wiki/talks/2025/44-wGf2Y6wkESw.md) — Alon Nativ

### 2024

- [Real-time Market Event Notifications: Plus500's Scalable Fanout Architecture](/wiki/talks/2024/04-2SLUiD4Xc1E.md) — Gal Barak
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
- [10 Real problems and solutions for your Build & Deploy process](/wiki/talks/2016/24-H5Yo5a8SG6g.md) — Ariel M. Moskovich
- [Cloud Patterns](/wiki/talks/2016/29-fQjshljdEdA.md) — Tamir Dresher
- [Hardware Transactional Memory - Why You Should Care](/wiki/talks/2016/44-gRUXJRTvjqM.md) — URI SHAMAY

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
