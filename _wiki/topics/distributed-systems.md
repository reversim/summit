# Distributed Systems

Concurrency, networking, consensus protocols, and resilient multi-node architectures.

69 talks, 2013–2026.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community explored the fundamental complexities, operational costs, and architectural paradigms of distributed systems. Main lessons emphasized that while abstraction layers, message queues, and microservices provide organizational scaling and developer velocity, they introduce severe challenges such as network partitions, data skew, out-of-order events, and hidden cloud expenses. Engineers stressed the importance of respecting distributed systems physics, implementing proper backpressure, and handling timeouts, retries, and queues deliberately to prevent cascading failures.

## Start here

- [Scaling-out datastores and the CAP theorem](/wiki/talks/2014/10-78PApLdvOQo.md) — Yoav Abrahami (2014)
- [Microservices: A retrospective](/wiki/talks/2019/19-cR0d0hIpkxI.md) — Tomer Gabel (2019)
- [Timeouts, Retries and the Devil](/wiki/talks/2025/44-wGf2Y6wkESw.md) — Alon Nativ (2025)

## How it changed over the years

Discussions on distributed systems evolved from early 2013 introductions to single-threaded node architectures and basic stream processing frameworks like Storm toward complex, large-scale multi-service ecosystems. By 2014-2016, talks focused on breaking down monoliths using Apache Kafka, Clojure, and actor models. In 2017-2020, themes expanded into cross-region data replication, the CAP theorem, distributed tracing, and the hidden costs of microservices. By 2024-2025, talks shifted toward real-world performance engineering, rigorous disaster recovery planning, consensus protocols, and advanced queue and timeout management.

## Themes

### Microservices and Event-Driven Architecture

Transitioning from monolithic applications to decoupled services communicating via messaging queues and event logs.

- [Scaling Extending and Expanding your application through messaging](/wiki/talks/2014/12-VPaKFBQxIBI.md) — Avi Tzurel (2014)
- [Microservices and Event-Driven-Architecture with Clojure and Kafka](/wiki/talks/2015/16-fLLxGJNb8bY.md) — Nir Rubinstein (2015)
- [Panel: Successfully Working with Microservices Architectures](/wiki/talks/2020/04-3DzAqfUcp-4.md) (2020)
- [Lessons learned from working with 2000 event-driven microservices](/wiki/talks/2022/21-MqRL2vwRlJg.md) — Natan Silnitsky (2022)

### Concurrency, Streaming, and High-Performance Processing

Utilizing non-blocking I/O, actor models, and streaming algorithms to handle massive concurrency and real-time data.

- [Introduction to node.js](/wiki/talks/2013/19-hVyHwU1gfjg.md) — Ran Mizrahi (2013)
- [Introduction to Storm](/wiki/talks/2013/25-vutizEzkGFY.md) — Shay Elkin (2013)
- [Scale up your thinking- Reactive programming with Scala and Akka](/wiki/talks/2014/13-hi1pz0IPkr0.md) — Yardena Meiman and Lior Shapsa (2014)
- [Handling millions of connections in Cowboy using Elixir](/wiki/talks/2016/18-Tck4DQkL-Us.md) — Joey Feldberg (2016)
- [Strike gold (and avoid drowning) with streaming algorithms](/wiki/talks/2019/03-0HNr_cB8GEs.md) — Guy Smoilovsky (2019)

### Resilience, Chaos Engineering, and Disaster Recovery

Designing systems to withstand outages, handle failure injection, and validate recovery objectives across regions.

- [Chaos Drills FTW - Introducing GomJabbar](/wiki/talks/2017/28-Jecwwd_xoiI.md) — Eran Harel (2017)
- [Baptism By Fire - why production issues make you a better developer](/wiki/talks/2017/46-kELjS_che_M.md) — Adi Belan (2017)
- [Antifragile Teams - how to build teams that gain from disorder and randomness](/wiki/talks/2022/41-CKQ5hIUVano.md) — Guy Grinapell (2022)
- [Building Resilience: A Journey of Crafting and Validating Our DR Plan](/wiki/talks/2024/54-wY3GHppd4l0.md) — Yedidya Schwartz (2024)

### Consensus, Replication, and Data Stores

Managing data consistency, high availability, cross-region replication, and distributed consensus algorithms.

- [Scaling-out datastores and the CAP theorem](/wiki/talks/2014/10-78PApLdvOQo.md) — Yoav Abrahami (2014)
- [Cross Region Data Replication - Design Considerations](/wiki/talks/2017/12-6q2nZq8mEfE.md) — Itai Friendinger (2017)
- [Orchestrator: MySQL high availability and management](/wiki/talks/2017/25-dd4p8V8C1Ak.md) — Shlomi Noach (2017)
- [A scalable, available, searchable and near realtime system. but at what cost?](/wiki/talks/2019/53-_KQCLIwa5qM.md) — Tamar Rucham (2019)
- [Consensus: Quorum, Minority Quorum, Administered Quorum, and Beyond](/wiki/talks/2025/02-DWC1tqvPNJQ.md) — Shlomi Noach (2025)

### Queues, Timeouts, and Real-World Performance

Analyzing how system limits, exponential backoffs, and queuing behavior dictate real-world latency and throughput.

- [Googlies! Grubbers! Lollies! How cricket helped us improve our throughput by 200%](/wiki/talks/2019/04-aejjRzjGYOE.md) — Ethan Pransky (2019)
- [Beyond Big O: real world performance explained](/wiki/talks/2024/36-MVkIplMDDSk.md) — Avishai Ish Shalom (2024)
- [Timeouts, Retries and the Devil](/wiki/talks/2025/44-wGf2Y6wkESw.md) — Alon Nativ (2025)
- [Micro Service - Mega Cost: Architectural Styles and Their Hidden Price Tags](/wiki/talks/2025/54-n53OrKRjHUI.md) — Devora Roth Goldshmidt (2025)

## Different views

- Some talks argue that adopting Kubernetes provides essential industry standards and minimizes long-term risks during multi-cloud migrations, while others caution that the complexity of running Istio and multi-cluster communication can lead teams to abandon Kubernetes entirely for simpler setups. [2021: How to REVERSE a Giant Arch Decision](/wiki/talks/2021/35-0q74ehl0AXI.md)

## Related topics

[Architecture](/wiki/topics/architecture.md), [Microservices](/wiki/topics/microservices.md), [Scalability](/wiki/topics/scalability.md), [Infrastructure](/wiki/topics/infrastructure.md)

## All talks

### 2026

- [Paranoia Driven Development: Learning from Production Incidents](/wiki/talks/2026/03-ahYEwdChTIw.md) — Karina Nosenko

### 2025

- [Consensus: Quorum, Minority Quorum, Administered Quorum, and Beyond](/wiki/talks/2025/02-DWC1tqvPNJQ.md) — Shlomi Noach
- [Timeouts, Retries and the Devil](/wiki/talks/2025/44-wGf2Y6wkESw.md) — Alon Nativ
- [Micro Service - Mega Cost: Architectural Styles and Their Hidden Price Tags](/wiki/talks/2025/54-n53OrKRjHUI.md) — Devora Roth Goldshmidt

### 2024

- [Beyond Big O: real world performance explained](/wiki/talks/2024/36-MVkIplMDDSk.md) — Avishai Ish Shalom
- [Building Resilience: A Journey of Crafting and Validating Our DR Plan](/wiki/talks/2024/54-wY3GHppd4l0.md) — Yedidya Schwartz

### 2022

- [What’s Next, or, how we messed up the WWW, and how to fix it!](/wiki/talks/2022/02-pCY09FDvC5I.md) — Joel Spolsky
- [The cache that broke the camel's back](/wiki/talks/2022/12-MKnc31NWIOs.md) — Rami Stern
- [A Brief History of Observability](/wiki/talks/2022/15-uzy3exRq-v4.md) — Assaf Dayan
- [Lessons learned from working with 2000 event-driven microservices](/wiki/talks/2022/21-MqRL2vwRlJg.md) — Natan Silnitsky
- [Jam session: Jamming the world for fun and profit (or just for fun)](/wiki/talks/2022/32-OHtIJ8rliZs.md) — Ran Bar-Zik
- [Getting to Love Incidents](/wiki/talks/2022/40-pb-8jChZAsE.md) — Oleg Chernoguz
- [Antifragile Teams - how to build teams that gain from disorder and randomness](/wiki/talks/2022/41-CKQ5hIUVano.md) — Guy Grinapell

### 2021

- [The Reboot, Reloaded](/wiki/talks/2021/02-dEjeS2avtis.md) — Avishai Ish Shalom
- [WebRTC for Live Video Streaming](/wiki/talks/2021/03-ym_U2Nm6qXM.md) — Evyatar Rosner
- [Open Sourcing a Successful Internal Project](/wiki/talks/2021/11-VLojgjqSNnE.md) — Natan Silnitsky
- [Let's Build a Load Balancer](/wiki/talks/2021/12-Fi-jIiI6IM0.md) — Amir Hadadi
- [Architecting for a Reasonable Future](/wiki/talks/2021/22-1_MDwZVh99o.md) — Tomer Gabel
- [Goodbye Logs, Hello Distributed Tracing!](/wiki/talks/2021/25-tLc0OGrNRbI.md) — Ilai Fallach
- [How to REVERSE a Giant Arch Decision](/wiki/talks/2021/35-0q74ehl0AXI.md) — Pavel Brodsky

### 2020

- [Panel: Successfully Working with Microservices Architectures](/wiki/talks/2020/04-3DzAqfUcp-4.md)
- [QnA: Successfully Working with Microservices Architectures](/wiki/talks/2020/16-xcI06LHG1k4.md)
- [QnA: Keep your Logic Close and Your Data Closer - How to Share data Between Services](/wiki/talks/2020/17-NmvK4pHUuaw.md)

### 2019

- [Strike gold (and avoid drowning) with streaming algorithms](/wiki/talks/2019/03-0HNr_cB8GEs.md) — Guy Smoilovsky
- [Googlies! Grubbers! Lollies! How cricket helped us improve our throughput by 200%](/wiki/talks/2019/04-aejjRzjGYOE.md) — Ethan Pransky
- [How to Reach the Moon](/wiki/talks/2019/07-mNz0IL2g7eo.md) — Yoav Landsman
- [Microservices: A retrospective](/wiki/talks/2019/19-cR0d0hIpkxI.md) — Tomer Gabel
- [“Show Me the Garbage!”, Understanding Garbage Collection](/wiki/talks/2019/52--nGvI8NFrS8.md) — Haim Yadid
- [A scalable, available, searchable and near realtime system. but at what cost?](/wiki/talks/2019/53-_KQCLIwa5qM.md) — Tamar Rucham
- [Scaling Production data across Microservices @ Fiverr](/wiki/talks/2019/69-cZnlssdwG4Y.md) — Erik Ashepa

### 2018

- [The magic of distributed systems: when it all breaks and why](/wiki/talks/2018/03-iLZo2G_3C_Q.md) — Holden Karau
- [How shit works: Time](/wiki/talks/2018/19-1rD--ADwX3I.md) — Tomer Gabel
- [How I built the fastest graph database on earth](/wiki/talks/2018/21-cAiK8GZdz3s.md) — Roi Lipman
- [Event Sourcing Scaling - Pay Less, Do More](/wiki/talks/2018/31-p0oe2BPl6zw.md) — Michael Feinstein
- [How I Built Klarna's Experimentation System, and a LISP](/wiki/talks/2018/35-DtsaKDSbVoc.md) — Dotan Nahum
- [Storing your data in the cloud: doing it right](/wiki/talks/2018/39-Lf4WULRsUQI.md) — Orit Wasserman

### 2017

- [Reversim Summit 2017 Clip](/wiki/talks/2017/01-ltY6Ut9bGOw.md)
- [Build a High-Performance Microservices Architecture with NATS.io & Golang](/wiki/talks/2017/04-kvc6fE9yPr8.md) — Uri Shamay
- [Cross Region Data Replication - Design Considerations](/wiki/talks/2017/12-6q2nZq8mEfE.md) — Itai Friendinger
- [Orchestrator: MySQL high availability and management](/wiki/talks/2017/25-dd4p8V8C1Ak.md) — Shlomi Noach
- [Chaos Drills FTW - Introducing GomJabbar](/wiki/talks/2017/28-Jecwwd_xoiI.md) — Eran Harel
- [A little trust goes a long way...](/wiki/talks/2017/32-a_bpEelXfG0.md) — Shay Palachy
- [Saving up for technical debt - how to prepare so you don't go bankrupt](/wiki/talks/2017/41-oYZu2u76otk.md) — Elad Amit
- [Baptism By Fire - why production issues make you a better developer](/wiki/talks/2017/46-kELjS_che_M.md) — Adi Belan
- [איך באג בשער של החניון של הקלפי כמעט עלה לאבי גבאי בפריימריז](/wiki/talks/2017/56-md8uf3Yo5h8.md) — Itai Friendinger

### 2016

- [Handling millions of connections in Cowboy using Elixir](/wiki/talks/2016/18-Tck4DQkL-Us.md) — Joey Feldberg
- [Cloud Patterns](/wiki/talks/2016/29-fQjshljdEdA.md) — Tamir Dresher
- [Functional Programming Paradigms in Software Architecture](/wiki/talks/2016/37-mBTv4g7xdgU.md) — Nir Rubinstein
- [Hardware Transactional Memory - Why You Should Care](/wiki/talks/2016/44-gRUXJRTvjqM.md) — Uri Shamay

### 2015

- [Storm in under a second](/wiki/talks/2015/06-zcqcZ_0d5Lk.md) — Reem Bensimhon
- [The Hall of Shame](/wiki/talks/2015/07-Cu6YrySKX9U.md) — Multiple speakers
- [open source, gobench :: ApacheBench (ab) on steroids](/wiki/talks/2015/15-QJ7NBPU-RuA.md) — Uri Shamay
- [Microservices and Event-Driven-Architecture with Clojure and Kafka](/wiki/talks/2015/16-fLLxGJNb8bY.md) — Nir Rubinstein
- [Power Trip with a Power Drill - Monitoring distributed systems with Riemann](/wiki/talks/2015/17-3yVEeIyTHHE.md) — Itai Frenkel
- [Reactive by Example](/wiki/talks/2015/20-IPPoyxSwgC4.md) — Eran Harel
- [Ignites, Loop into the Javascript Event Loop](/wiki/talks/2015/40-uWg8Vuz_k94.md) — Yonatan Mevorach
- [Consul - much more than a Service Discovery Tool](/wiki/talks/2015/45-S6QomjOdAC0.md) — Alon Becker

### 2014

- [The unbearable lightness of Meteor web apps development](/wiki/talks/2014/06-7bi7Khov8Zs.md) — Udi Bauman
- [Taboola's experience with Apache Spark](/wiki/talks/2014/08-vtNecC94nb8.md) — Tal Sliwowicz
- [Software Architecture](/wiki/talks/2014/09-HoiLV_6b_qg.md) — Yoav Abrahami
- [Scaling-out datastores and the CAP theorem](/wiki/talks/2014/10-78PApLdvOQo.md) — Yoav Abrahami
- [Scaling Extending and Expanding your application through messaging](/wiki/talks/2014/12-VPaKFBQxIBI.md) — Avi Tzurel
- [Scale up your thinking- Reactive programming with Scala and Akka](/wiki/talks/2014/13-hi1pz0IPkr0.md) — Yardena Meiman and Lior Shapsa
- [Open Source in Israel - Sneakers](/wiki/talks/2014/20-9JNPixvF_T8.md) — Dotan Nahum
- [Concurrency and Multi-Threading Demystified](/wiki/talks/2014/46-haJp9GxLzOE.md) — Haim Yadid
- [10 Reasons to be excited about Go](/wiki/talks/2014/50-qvbBSpjbf7o.md) — Dvir Volk

### 2013

- [Introduction to node.js](/wiki/talks/2013/19-hVyHwU1gfjg.md) — Ran Mizrahi
- [Introduction to Storm](/wiki/talks/2013/25-vutizEzkGFY.md) — Shay Elkin
- [Streaming BI](/wiki/talks/2013/29-Yo5EKwpGLto.md) — Haggai Sachar
