# Microservices

Distributed systems, service mesh, API design, and decoupled system architectures.

50 talks, 2013–2026.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community explored the promises and pitfalls of microservices, distributed systems, and decoupled architectures across multiple years. While microservices and event-driven patterns help scale organizations by reducing scope, isolating domain boundaries, and minimizing inter-team dependencies, they are not a silver bullet. Speakers frequently emphasized that distributed systems introduce hidden operational, infrastructure, and financial costs—such as cross-AZ network traffic, distributed tracing complexity, message ordering issues, and eventual consistency challenges. Successfully building and maintaining these architectures relies on strong automation, test pyramids, clear business motivations rather than mere hype, and treating internal infrastructure as a product with a focus on developer experience.

## Start here

- [Scaling Extending and Expanding your application through messaging](/wiki/talks/2014/12-VPaKFBQxIBI.md) — Avi Tzurel (2014)
- [Simple, Battle Proven, Microservices Strategy](/wiki/talks/2016/21-Rc1K1CXjb7s.md) — Erez Lotan (2016)
- [Panel: Successfully Working with Microservices Architectures](/wiki/talks/2020/04-3DzAqfUcp-4.md) (2020)

## How it changed over the years

Talks on microservices and distributed systems evolved from early 2013-2015 discussions on breaking down monoliths using basic messaging queues, custom RPCs, and event-driven backbones (like Kafka and Clojure) toward mature organizational patterns by 2018-2022, which addressed multi-tenant testing environments, distributed tracing, event-driven scaling across thousands of services, and platform engineering. By 2024-2025, the conversation expanded into cost-aware architecture, evaluating hidden cloud infrastructure expenses, and leveraging generative UI and AI agents to orchestrate micro-frontend widgets.

## Themes

### Decomposing Monoliths and Microservices Architecture

Strategies and case studies on breaking down bloated legacy monoliths into manageable microservices or event-driven components.

- [Scaling Extending and Expanding your application through messaging](/wiki/talks/2014/12-VPaKFBQxIBI.md) — Avi Tzurel (2014)
- [Microservices and Event-Driven-Architecture with Clojure and Kafka](/wiki/talks/2015/16-fLLxGJNb8bY.md) — Nir Rubinstein (2015)
- [Scaling with microservices architecture and multi-cloud platforms](/wiki/talks/2015/23-AKuCYI7pKt0.md) — Aviran Mordo (2015)
- [Simple, Battle Proven, Microservices Strategy](/wiki/talks/2016/21-Rc1K1CXjb7s.md) — Erez Lotan (2016)
- [Slaying the dragon - How to re-write a monolith into micro services and stay alive](/wiki/talks/2017/10-k16gXpiQNjc.md) — Dalia Simons (2017)
- [Going Full Rewrite - The Incremental Way](/wiki/talks/2018/36-TK_u496ZE4Q.md) — Alex Badyan (2018)
- [Panel: Successfully Working with Microservices Architectures](/wiki/talks/2020/04-3DzAqfUcp-4.md) (2020)
- [Micro Service - Mega Cost: Architectural Styles and Their Hidden Price Tags](/wiki/talks/2025/54-n53OrKRjHUI.md) — Devora Roth Goldshmidt (2025)

### Event-Driven Systems and Data Consistency

Utilizing event streaming platforms, event sourcing, and CQRS patterns to manage data flow and consistency across distributed boundaries.

- [Microservices and Event-Driven-Architecture with Clojure and Kafka](/wiki/talks/2015/16-fLLxGJNb8bY.md) — Nir Rubinstein (2015)
- [An Abridged Guide to Event Sourcing](/wiki/talks/2017/57-AvRnY9pDmSw.md) — Tomer Gabel (2017)
- [QnA: Successfully Working with Microservices Architectures](/wiki/talks/2020/16-xcI06LHG1k4.md) (2020)
- [Lessons learned from working with 2000 event-driven microservices](/wiki/talks/2022/21-MqRL2vwRlJg.md) — Natan Silnitsky (2022)
- [Real-time Market Event Notifications: Plus500's Scalable Fanout Architecture](/wiki/talks/2024/04-2SLUiD4Xc1E.md) — Gal Bar (2024)

### API Design and Developer Experience

Designing robust, versioned, and developer-friendly public or internal APIs, RPC frameworks, and platforms that minimize friction.

- [Developing a public API](/wiki/talks/2015/42-LBL1Zlnovk8.md) — Yonatan Maman (2015)
- [10 Things I hate about you BE developers (with love, FE)](/wiki/talks/2017/07-AgExa5dpjLg.md) — Noam Antebi (2017)
- [REST in peace? - cause APIs are much more than REST](/wiki/talks/2018/17-4a8CM1vzjIs.md) — Yonatan Maman (2018)
- [Conjure: simple, polyglot RPC](/wiki/talks/2019/23-vnwovI3C3V8.md) — Robert Fink (2019)
- [Non-developers can Easily use your Public API - Ask me How](/wiki/talks/2021/53-NyKBy1suyWo.md) — Yonatan Maman (2021)
- [A Gentle Introduction To Developer Experience](/wiki/talks/2022/10-QTg8ZBXNri8.md) — Michael Arenzon (2022)

### Frontend Decoupling and Micro Frontends

Applying microservices principles to client-side architectures, managing shared states, and separating frontend concerns.

- [MicroApps Architecture -- The way to do microservices for web apps](/wiki/talks/2016/30-XtHCs2odiec.md) — Yonatan Maman (2016)
- [Micro Frontends Architecture & in practice](/wiki/talks/2018/13-wRiIXm-Z2ck.md) — Idan Levin (2018)
- [“Micro Frontends”- You Keep Using That Word...](/wiki/talks/2019/06-Q5p2L-gVR04.md) — Shem Magnezi (2019)
- [🔥 Generative UI: The Future of Frontend (And Why You Should Care)](/wiki/talks/2025/39-lfCWbBoN_W8.md) — Daniel Ostrovsky (2025)

### Operational Scaling, Testing, and Tracing

Addressing the operational realities of distributed systems through automated testing, dynamic environments, and distributed tracing.

- [Consul - much more than a Service Discovery Tool](/wiki/talks/2015/45-S6QomjOdAC0.md) — Alon Becker (2015)
- [A Brand new Immune System for a Brand New Google Product](/wiki/talks/2016/19-R9CfZlbkd2g.md) — Itay Maman (2016)
- [Baptism By Fire - why production issues make you a better developer](/wiki/talks/2017/46-kELjS_che_M.md) — Adi Belan (2017)
- [Deploy and Destroy: Testing Environments](/wiki/talks/2019/45-GXx2Fl2AtzA.md) — Michael Arenzon (2019)
- [You don’t have a production environment](/wiki/talks/2019/67-FEMf2prhZ-4.md) — Avishai Ish Shalom (2019)
- [Goodbye Logs, Hello Distributed Tracing!](/wiki/talks/2021/25-tLc0OGrNRbI.md) — Ilai Fallach (2021)

## Related topics

[Architecture](/wiki/topics/architecture.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Scalability](/wiki/topics/scalability.md), [Cloud Computing](/wiki/topics/cloud.md), [DevOps](/wiki/topics/devops.md)

## All talks

### 2026

- [Think Like a Hacker: Field Notes from Inside a Mobile App](/wiki/talks/2026/25-tp2M-npNmhM.md) — Yonatan Bergman

### 2025

- [🔥 Generative UI: The Future of Frontend (And Why You Should Care)](/wiki/talks/2025/39-lfCWbBoN_W8.md) — Daniel Ostrovsky
- [From Spacecraft Docking to API Hacking: Integration Lessons Across 50 Years](/wiki/talks/2025/46-xLBB0utzYs0.md) — Robert Barron
- [Micro Service - Mega Cost: Architectural Styles and Their Hidden Price Tags](/wiki/talks/2025/54-n53OrKRjHUI.md) — Devora Roth Goldshmidt

### 2024

- [Real-time Market Event Notifications: Plus500's Scalable Fanout Architecture](/wiki/talks/2024/04-2SLUiD4Xc1E.md) — Gal Bar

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
