# Microservices

Distributed systems, service mesh, API design, and decoupled system architectures.

49 talks, 2013–2025.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community approaches microservices and distributed systems as powerful tools for organizational scaling, developer autonomy, and continuous deployment, but warns that they are not a silver bullet. While breaking down bloated monolithic applications into independent services improves deployment velocity and minimizes inter-team synchronization costs, distributed systems introduce severe complexities such as network latency, data consistency challenges, and unexpected infrastructure costs. Success with microservices relies heavily on strong domain boundaries, robust automated testing, asynchronous event-driven communication, and a culture of trust and developer ownership.

## Start here

- [Scaling Extending and Expanding your application through messaging](/wiki/talks/2014/12-VPaKFBQxIBI.md) — Avi Tzurel (2014)
- [Microservices: A retrospective](/wiki/talks/2019/19-cR0d0hIpkxI.md) — Tomer Gabel (2019)
- [Panel: Successfully Working with Microservices Architectures](/wiki/talks/2020/04-3DzAqfUcp-4.md) (2020)

## How it changed over the years

Talks on microservices evolved from early 2014 and 2015 discussions on breaking down monoliths using messaging queues and adopting cloud-native databases and Kafka, to 2016-2019 reflections on service boundaries, frontend micro-apps, and distributed systems physics. By 2020-2025, the community expanded its focus toward advanced patterns like distributed tracing and event sourcing, while increasingly critiquing the hidden infrastructure and financial costs associated with extreme service distribution.

## Themes

### Breaking Down Monoliths

Strategies and architectural patterns for migrating legacy monolithic applications into decoupled microservices or modular architectures without disrupting business operations.

- [Scaling Extending and Expanding your application through messaging](/wiki/talks/2014/12-VPaKFBQxIBI.md) — Avi Tzurel (2014)
- [Scaling with microservices architecture and multi-cloud platforms](/wiki/talks/2015/23-AKuCYI7pKt0.md) — Aviran Mordo (2015)
- [Slaying the dragon - How to re-write a monolith into micro services and stay alive](/wiki/talks/2017/10-k16gXpiQNjc.md) — Dalia Simons (2017)
- [Going Full Rewrite - The Incremental Way](/wiki/talks/2018/36-TK_u496ZE4Q.md) — Alex Badyan (2018)

### Event-Driven Architecture and Messaging

Using asynchronous communication, message queues, and streaming platforms like Kafka to decouple services and handle high-scale data flows.

- [Microservices and Event-Driven-Architecture with Clojure and Kafka](/wiki/talks/2015/16-fLLxGJNb8bY.md) — Nir Rubinstein (2015)
- [QnA: Successfully Working with Microservices Architectures](/wiki/talks/2020/16-xcI06LHG1k4.md) (2020)
- [Open Sourcing a Successful Internal Project](/wiki/talks/2021/11-VLojgjqSNnE.md) — Natan Silnitsky (2021)
- [Lessons learned from working with 2000 event-driven microservices](/wiki/talks/2022/21-MqRL2vwRlJg.md) — Natan Silnitsky (2022)

### API Design and Integration

Designing robust, developer-friendly APIs and integration layers while managing cross-cutting concerns, versioning, and alternative protocols.

- [Developing a public API](/wiki/talks/2015/42-LBL1Zlnovk8.md) — Yonatan Maman (2015)
- [REST in peace? - cause APIs are much more than REST](/wiki/talks/2018/17-4a8CM1vzjIs.md) — Yonatan Maman (2018)
- [Conjure: simple, polyglot RPC](/wiki/talks/2019/23-vnwovI3C3V8.md) — Robert Fink (2019)
- [Cracking Into Black Boxes - Unattainable Integrations](/wiki/talks/2021/55-p9QDGERkyyo.md) — Lilach Ritter (2021)

### Operational Complexities and Observability

Addressing the challenges of distributed systems, such as debugging, telemetry, testing environments, and hidden infrastructure costs.

- [A Brand new Immune System for a Brand New Google Product](/wiki/talks/2016/19-R9CfZlbkd2g.md) — Itay Maman (2016)
- [Deploy and Destroy: Testing Environments](/wiki/talks/2019/45-GXx2Fl2AtzA.md) — Michael Arenzon (2019)
- [Goodbye Logs, Hello Distributed Tracing!](/wiki/talks/2021/25-tLc0OGrNRbI.md) — Ilai Fallach (2021)
- [Micro Service - Mega Cost: Architectural Styles and Their Hidden Price Tags](/wiki/talks/2025/54-n53OrKRjHUI.md) — Devora Roth Goldshmidt (2025)

## Different views

- Some speakers emphasize building custom internal RPC frameworks and tooling for microservice communication, while others advocate for standardizing on event-driven streaming platforms or REST alternatives. [2015: Microservices and Event-Driven-Architecture with Clojure and Kafka](/wiki/talks/2015/16-fLLxGJNb8bY.md) [2019: Conjure: simple, polyglot RPC](/wiki/talks/2019/23-vnwovI3C3V8.md) [2022: Lessons learned from working with 2000 event-driven microservices](/wiki/talks/2022/21-MqRL2vwRlJg.md)

## Related topics

[Architecture](/wiki/topics/architecture.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Scalability](/wiki/topics/scalability.md), [DevOps](/wiki/topics/devops.md), [Infrastructure](/wiki/topics/infrastructure.md)

## All talks

### 2025

- [🔥 Generative UI: The Future of Frontend (And Why You Should Care)](/wiki/talks/2025/39-lfCWbBoN_W8.md) — Daniel Ostrovsky
- [From Spacecraft Docking to API Hacking: Integration Lessons Across 50 Years](/wiki/talks/2025/46-xLBB0utzYs0.md) — Robert Barron
- [Micro Service - Mega Cost: Architectural Styles and Their Hidden Price Tags](/wiki/talks/2025/54-n53OrKRjHUI.md) — Devora Roth Goldshmidt

### 2024

- [Real-time Market Event Notifications: Plus500's Scalable Fanout Architecture](/wiki/talks/2024/04-2SLUiD4Xc1E.md) — Gal Barak

### 2022

- [A Gentle Introduction To Developer Experience](/wiki/talks/2022/10-QTg8ZBXNri8.md) — Michael Arenzon
- [One Platform to Serve Them All - From Service Duplication to Platform Architecture](/wiki/talks/2022/11-3XK7JOLNomY.md) — Daphna Regev
- [Lessons learned from working with 2000 event-driven microservices](/wiki/talks/2022/21-MqRL2vwRlJg.md) — Natan Silnitsky
- [Architecture - I don’t think it means what you think it means](/wiki/talks/2022/49-7Yi9uBe-LMg.md) — Omri Fima & Yossi Shmueli

### 2021

- [Open Sourcing a Successful Internal Project](/wiki/talks/2021/11-VLojgjqSNnE.md) — Natan Silnitsky
- [Scale Up the Architecture - Divergence vs. Convergence](/wiki/talks/2021/16-OdcOH78KLaM.md) — Roni Cohen
- [Goodbye Logs, Hello Distributed Tracing!](/wiki/talks/2021/25-tLc0OGrNRbI.md) — Ilai Fallach
- [A Brief History of Data](/wiki/talks/2021/46-Tz9pbW8E4PE.md) — Josef Goldstein
- [Non-developers can Easily use your Public API - Ask me How](/wiki/talks/2021/53-NyKBy1suyWo.md) — Yonatan Maman
- [How I Used "Cyber" to Beat my Little Brother](/wiki/talks/2021/54-abyNOiFsKro.md) — Akiva Schiff Blass
- [Cracking Into Black Boxes - Unattainable Integrations](/wiki/talks/2021/55-p9QDGERkyyo.md) — Lilach Ritter

### 2020

- [Welcome Session - Day 1 and Introduction - Invincibility & Excellence Tracks](/wiki/talks/2020/01-1VbkG9CaoU8.md)
- [Panel: Successfully Working with Microservices Architectures](/wiki/talks/2020/04-3DzAqfUcp-4.md)
- [QnA: Successfully Working with Microservices Architectures](/wiki/talks/2020/16-xcI06LHG1k4.md)

### 2019

- [“Micro Frontends”- You Keep Using That Word...](/wiki/talks/2019/06-Q5p2L-gVR04.md) — Shem Magnezi
- [Microservices: A retrospective](/wiki/talks/2019/19-cR0d0hIpkxI.md) — Tomer Gabel
- [Conjure: simple, polyglot RPC](/wiki/talks/2019/23-vnwovI3C3V8.md) — Robert Fink
- [Deploy and Destroy: Testing Environments](/wiki/talks/2019/45-GXx2Fl2AtzA.md) — Michael Arenzon
- [You don’t have a production environment](/wiki/talks/2019/67-FEMf2prhZ-4.md) — Avishai Ish Shalom

### 2018

- [Gain velocity by switching to Safe Mode](/wiki/talks/2018/07-p8j0_BYB4Ng.md) — Vlad Ioffe
- [Micro Frontends Architecture & in practice](/wiki/talks/2018/13-wRiIXm-Z2ck.md) — Idan Levin
- [REST in peace? - cause APIs are much more than REST](/wiki/talks/2018/17-4a8CM1vzjIs.md) — Yonatan Maman
- [Going Full Rewrite - The Incremental Way](/wiki/talks/2018/36-TK_u496ZE4Q.md) — Alex Badyan

### 2017

- [10 Things I hate about you BE developers (with love, FE)](/wiki/talks/2017/07-AgExa5dpjLg.md) — Noam Antebi
- [Slaying the dragon - How to re-write a monolith into micro services and stay alive](/wiki/talks/2017/10-k16gXpiQNjc.md) — Dalia Simons
- [Open for Business: How Thinking "Productly Open" Will Save You Time](/wiki/talks/2017/33-AGevNM5dAeY.md) — Danny Albocher
- [Saving up for technical debt - how to prepare so you don't go bankrupt](/wiki/talks/2017/41-oYZu2u76otk.md) — Elad Amit
- [Baptism By Fire - why production issues make you a better developer](/wiki/talks/2017/46-kELjS_che_M.md) — Adi Belan
- [Do we need yet another web framework](/wiki/talks/2017/49-_Q3yUb3yADc.md) — Shimi Bar
- [An Abridged Guide to Event Sourcing](/wiki/talks/2017/57-AvRnY9pDmSw.md) — Tomer Gabel
- [One platform to rule them all](/wiki/talks/2017/61-hsNxTW8v_bc.md) — Moshe Eshel

### 2016

- [A Brand new Immune System for a Brand New Google Product](/wiki/talks/2016/19-R9CfZlbkd2g.md) — Itay Maman
- [Simple, Battle Proven, Microservices Strategy](/wiki/talks/2016/21-Rc1K1CXjb7s.md) — Erez Lotan
- [MicroApps Architecture -- The way to do microservices for web apps](/wiki/talks/2016/30-XtHCs2odiec.md) — Yonatan Maman
- [Functional Programming Paradigms in Software Architecture](/wiki/talks/2016/37-mBTv4g7xdgU.md) — Nir Rubinstein
- [How to make kids excited about programming](/wiki/talks/2016/40-8uAnfE3LfTY.md) — Iftach Bar

### 2015

- [Microservices and Event-Driven-Architecture with Clojure and Kafka](/wiki/talks/2015/16-fLLxGJNb8bY.md) — Nir Rubinstein
- [Programming with Millions of Examples](/wiki/talks/2015/18-hujAPFtrZ2o.md) — Eran Yahav
- [Scaling up your R&D group](/wiki/talks/2015/22-sHOPesMeAiU.md) — Avi Wortzel
- [Scaling with microservices architecture and multi-cloud platforms](/wiki/talks/2015/23-AKuCYI7pKt0.md) — Aviran Mordo
- [Developing a public API](/wiki/talks/2015/42-LBL1Zlnovk8.md) — Yonatan Maman
- [Consul - much more than a Service Discovery Tool](/wiki/talks/2015/45-S6QomjOdAC0.md) — Alon Becker

### 2014

- [Scaling Extending and Expanding your application through messaging](/wiki/talks/2014/12-VPaKFBQxIBI.md) — Avi Tzurel
- [10 Reasons to be excited about Go](/wiki/talks/2014/50-qvbBSpjbf7o.md) — Dvir Volk

### 2013

- [Continuous Deployment at scale](/wiki/talks/2013/15-phFcnLfB2fY.md) — Itai Hochman
