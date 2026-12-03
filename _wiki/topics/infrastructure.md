# Infrastructure

Kubernetes, containers, hardware management, and bare-metal servers.

53 talks, 2013–2025.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community's discussions on infrastructure span everything from bare-metal servers, custom hardware tinkering, and operating system design to cloud architecture, containerization, and orchestration. A recurring theme across these talks is the vital importance of treating infrastructure and operations work with the same rigorous engineering, automation, and testing standards applied to application development. Speakers emphasize that robust automation, declarative workflows, and infrastructure portability prevent vendor lock-in and operational chaos.

## Start here

- [Ignites - Docker](/wiki/talks/2014/39-iLrw_c4tXx0.md) — Shlomi Fruchter (2014)
- [How to Build a Micro-services Infrastructure In 7 Days](/wiki/talks/2016/49-RjNV6Iw6uME.md) — Gil Tayar (2016)
- [Orchestrating Data Workflows Using a Fully Serverless Architecture](/wiki/talks/2019/02-T7x4fC-9H9c.md) — Tomer Levi (2019)

## How it changed over the years

In the early years (2013-2015), talks focused heavily on foundational cloud migration, configuration management tools like Puppet and Ansible, early container adoption with Docker, and custom workflow engines. By 2016-2019, the discourse matured toward microservices infrastructure, serverless architectures, Kubernetes orchestration, and applying DevOps principles to specialized domains like data science and machine learning. In the 2020-2025 period, talks increasingly tackled advanced resilience patterns, multi-architecture container builds for ARM and x86, performance optimization via eBPF and hardware analysis, and specialized infrastructure for AI workloads.

## Themes

### Cloud, Containers, and Orchestration

Explores the transition to cloud environments, containerization platforms, and orchestration tools like Docker, Kubernetes, and Mesos Marathon.

- [Big data in the cloud](/wiki/talks/2013/10-JyyBuDN6Qn0.md) — Nati Shalom (2013)
- [Ignites - Docker](/wiki/talks/2014/39-iLrw_c4tXx0.md) — Shlomi Fruchter (2014)
- [A Hypervisor, a container and a zeroVm were sitting in a restaurant](/wiki/talks/2014/51-DtspTq7yFPk.md) — Dor Laor (2014)
- [Continious Deployment with Docker](/wiki/talks/2015/02-9z8safOdyFE.md) — Ariel Moskovich (2015)
- [How to Build a Micro-services Infrastructure In 7 Days](/wiki/talks/2016/49-RjNV6Iw6uME.md) — Gil Tayar (2016)
- [Orchestrating Data Workflows Using a Fully Serverless Architecture](/wiki/talks/2019/02-T7x4fC-9H9c.md) — Tomer Levi (2019)
- [The Architectural Transformations of Building Corvid](/wiki/talks/2020/03-n3z7u79VSkM.md) — Yoav Abrahami (2020)
- [Let's Build a Load Balancer](/wiki/talks/2021/12-Fi-jIiI6IM0.md) — Amir Hadadi (2021)
- [Tips for Building Multi-Architecture Containers](/wiki/talks/2024/15-QjYo8eJj0tg.md) — Nati Cohen (2024)
- [Turbocharge your kubernetes cluster with Operators](/wiki/talks/2024/48-kwACp1K_yrQ.md) — Gil Bahat (2024)

### Hardware, IoT, and Physical Computing

Examines hobbyist and engineering projects bridging physical devices, microcontrollers, custom hardware, and IoT protocols.

- [Ignites - Making Drones Dance](/wiki/talks/2014/03-dzN88byWM-0.md) — Aviv Cnaan (2014)
- [Reverse Engineering the "Human API" for Automation and Profit](/wiki/talks/2016/47-gzLFDc65VEY.md) — Nati Cohen (2016)
- [Reactive Brain Waves](/wiki/talks/2017/52-rjvmdwOogqY.md) — Uri Shaked (2017)
- [Daddy, where is my Arduino?](/wiki/talks/2018/16-X8AgwnoYWmw.md) — Uri Nativ & Roni Nativ (2018)
- [The Golem Turns On His Creator - How I took home automation too far](/wiki/talks/2022/29-LhenT8G5hVc.md) — Gilad Shoham (2022)
- [Deprecating The Greatest Legacy System In The Industry, or: your keyboard sucks](/wiki/talks/2022/53-x8Fd5qpIogM.md) — Lior Haim (2022)
- [Mmm... smells like Chips!](/wiki/talks/2022/54-ib6Tz7JbRDs.md) — Diana Gastrin (2022)
- [Glueing bits by hand: Building an Apple 2 clone on FPGA from scratch](/wiki/talks/2022/55-_ajfVpwXdTA.md) — Shachar Shemesh (2022)
- [The Queen's Gambit](/wiki/talks/2024/29-5o7UNB4eptk.md) — Uri Nativ (2024)
- [Hacking the quarantine with a Raspberry Pi & Electronics](/wiki/talks/2025/07-6olanhgSjAk.md) — Yonatan Mevorach (2025)

### Configuration, Deployment, and Internal Platforms

Discusses unified CI/CD pipelines, configuration management, secrets management, and building self-service internal developer platforms.

- [Vagrant and Puppet, your ops sketching board](/wiki/talks/2013/32-R8CD97SE6Eg.md) — Ronen Narkis (2013)
- [Open Source in Israel - Celestial](/wiki/talks/2014/17-h02GppHlZQg.md) — Ronen Narkis (2014)
- [open source, CloudSlang – open source workflow engine to automate your docker process](/wiki/talks/2015/05-KT1blvwXzL8.md) — Meir Wahnon (2015)
- [Consul - much more than a Service Discovery Tool](/wiki/talks/2015/45-S6QomjOdAC0.md) — Alon Becker (2015)
- [The way to unified CI/CD using Ansible](/wiki/talks/2016/20-AT1M_MDDJKo.md) — Hadar Davidovich (2016)
- [10 Real problems and solutions for your Build & Deploy process](/wiki/talks/2016/24-H5Yo5a8SG6g.md) — Ariel M. Moskovich (2016)
- [One platform to rule them all](/wiki/talks/2017/61-hsNxTW8v_bc.md) — Moshe Eshel (2017)
- [Shifting Sec to the Left with Conjur Open Source](/wiki/talks/2018/26-AUqQdzWc2Yc.md) — Inbal Zilberman Kubovsky (2018)
- [Deploy and Destroy: Testing Environments](/wiki/talks/2019/45-GXx2Fl2AtzA.md) — Michael Arenzon (2019)

### System Performance, Memory, and Low-Level Architecture

Investigates operating system internals, processor analysis, memory management, key-value stores, and GPU acceleration.

- [Open Source in Israel - The making of a new open OS](/wiki/talks/2014/23-oOQ0XQZK0WY.md) — Dor Laor (2014)
- [The Next Linux Superpower: eBPF Primer](/wiki/talks/2016/06-2_ueSCacllY.md) — Sasha Goldshtein (2016)
- [Less is more: how we cut off 30% of our code that did nothing without trying to](/wiki/talks/2018/59-Tolv2Za-MyY.md) — Gilad Ben Yossef (2018)
- [How TMA* Addresses Performance Analysis Challenges through the IceLake Processor](/wiki/talks/2019/51-NabAgEgopLs.md) — Ahmad Yasin (2019)
- [What If I Told You, You're Only Using Half of Your Chip](/wiki/talks/2021/07-EX-cYcThGK4.md) — Barak Yoresh (2021)
- [Don’t Forget about Memory Management](/wiki/talks/2021/23-HQiCPwfBWwQ.md) — Shachar Langbeheim (2021)
- [Behind the doors of key-value stores](/wiki/talks/2022/13-PuyuDvWhH4E.md) — Eran Gilad (2022)
- [The Size of a Pixel /Akiva Schiff-Blass](/wiki/talks/2022/36-9og0WmsEXW8.md) (2022)
- [The Secret Masters of Time: Who Really Controls Your datetime.now()?](/wiki/talks/2025/33-nlrJoHdsrtM.md) — Alon Wolenitz (2025)

## Different views

- Some speakers argue for the economic necessity and portability of public cloud infrastructures, while others evaluate private data center deployments against cloud assumptions around costs and scalability. [2013: Big data in the cloud](/wiki/talks/2013/10-JyyBuDN6Qn0.md) [2019: Public Cloud vs Private Data Center deployments](/wiki/talks/2019/25-2LcRJd3Mq5E.md)

## Related topics

[DevOps](/wiki/topics/devops.md), [Cloud Computing](/wiki/topics/cloud.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Scalability](/wiki/topics/scalability.md), [Microservices](/wiki/topics/microservices.md)

## All talks

### 2025

- [Hacking the quarantine with a Raspberry Pi & Electronics](/wiki/talks/2025/07-6olanhgSjAk.md) — Yonatan Mevorach
- [From Chat to Everything: Building Reusable AI Infrastructure Across All Platforms](/wiki/talks/2025/19-Lwu_KVuOktU.md) — Jenia Barabanov
- [The Secret Masters of Time: Who Really Controls Your datetime.now()?](/wiki/talks/2025/33-nlrJoHdsrtM.md) — Alon Wolenitz

### 2024

- [Stop using your ORM to manage your database schema](/wiki/talks/2024/13-PezOrCKBYEM.md) — Rotem Tamir
- [Tips for Building Multi-Architecture Containers](/wiki/talks/2024/15-QjYo8eJj0tg.md) — Nati Cohen
- [The Queen's Gambit](/wiki/talks/2024/29-5o7UNB4eptk.md) — Uri Nativ
- [Turbocharge your kubernetes cluster with Operators](/wiki/talks/2024/48-kwACp1K_yrQ.md) — Gil Bahat

### 2022

- [Behind the doors of key-value stores](/wiki/talks/2022/13-PuyuDvWhH4E.md) — Eran Gilad
- [Designing for production: Stability patterns and antipatterns](/wiki/talks/2022/23-zX8kXNW0Vn0.md) — Amir Belgi
- [The Golem Turns On His Creator - How I took home automation too far](/wiki/talks/2022/29-LhenT8G5hVc.md) — Gilad Shoham
- [The Size of a Pixel /Akiva Schiff-Blass](/wiki/talks/2022/36-9og0WmsEXW8.md)
- [Deprecating The Greatest Legacy System In The Industry, or: your keyboard sucks](/wiki/talks/2022/53-x8Fd5qpIogM.md) — Lior Haim
- [Mmm... smells like Chips!](/wiki/talks/2022/54-ib6Tz7JbRDs.md) — Diana Gastrin
- [Glueing bits by hand: Building an Apple 2 clone on FPGA from scratch](/wiki/talks/2022/55-_ajfVpwXdTA.md) — Shachar Shemesh

### 2021

- [What If I Told You, You're Only Using Half of Your Chip](/wiki/talks/2021/07-EX-cYcThGK4.md) — Barak Yoresh
- [Let's Build a Load Balancer](/wiki/talks/2021/12-Fi-jIiI6IM0.md) — Amir Hadadi
- [Don’t Forget about Memory Management](/wiki/talks/2021/23-HQiCPwfBWwQ.md) — Shachar Langbeheim
- [Stranger Danger: Your Node.js Attack Surface Just Got Bigger](/wiki/talks/2021/30-Qa-UfhkflIM.md) — Liran Tal

### 2020

- [The Architectural Transformations of Building Corvid](/wiki/talks/2020/03-n3z7u79VSkM.md) — Yoav Abrahami

### 2019

- [Orchestrating Data Workflows Using a Fully Serverless Architecture](/wiki/talks/2019/02-T7x4fC-9H9c.md) — Tomer Levi
- [How we built a scalable end-to-end architecture for real-life machine learning](/wiki/talks/2019/24-hR8zRnIocwY.md) — Eilon Reshef
- [Public Cloud vs Private Data Center deployments](/wiki/talks/2019/25-2LcRJd3Mq5E.md) — Benny Schnaider
- [Agile Data Science](/wiki/talks/2019/27-YXGHuWhXrUE.md) — Noa Agiv
- [Deploy and Destroy: Testing Environments](/wiki/talks/2019/45-GXx2Fl2AtzA.md) — Michael Arenzon
- [Tweek - Feature manager for the people](/wiki/talks/2019/48-JNwYyjMtwtk.md) — Yshay Yaacobi
- [Ensuring 100% uptime in the cloud of failing GPUs](/wiki/talks/2019/50-ap5QD9yeqss.md) — Jonatan Bien
- [How TMA* Addresses Performance Analysis Challenges through the IceLake Processor](/wiki/talks/2019/51-NabAgEgopLs.md) — Ahmad Yasin
- [Bringing Decades of DevOps Experience To Deep Learning](/wiki/talks/2019/71-JNpbRhaZ3ms.md) — Jesse Freeman

### 2018

- [Daddy, where is my Arduino?](/wiki/talks/2018/16-X8AgwnoYWmw.md) — Uri Nativ & Roni Nativ
- [Shifting Sec to the Left with Conjur Open Source](/wiki/talks/2018/26-AUqQdzWc2Yc.md) — Inbal Zilberman Kubovsky
- [nuclio - a super-fast open-source serverless](/wiki/talks/2018/57-DpSUGhPPswA.md) — Yaron Haviv
- [Less is more: how we cut off 30% of our code that did nothing without trying to](/wiki/talks/2018/59-Tolv2Za-MyY.md) — Gilad Ben Yossef

### 2017

- [Reactive Brain Waves](/wiki/talks/2017/52-rjvmdwOogqY.md) — Uri Shaked
- [Midburn: How we created an open source community](/wiki/talks/2017/58-e6U51IGWTM8.md) — Lior Kaplan
- [One platform to rule them all](/wiki/talks/2017/61-hsNxTW8v_bc.md) — Moshe Eshel

### 2016

- [The Next Linux Superpower: eBPF Primer](/wiki/talks/2016/06-2_ueSCacllY.md) — Sasha Goldshtein
- [The way to unified CI/CD using Ansible](/wiki/talks/2016/20-AT1M_MDDJKo.md) — Hadar Davidovich
- [10 Real problems and solutions for your Build & Deploy process](/wiki/talks/2016/24-H5Yo5a8SG6g.md) — Ariel M. Moskovich
- [Reverse Engineering the "Human API" for Automation and Profit](/wiki/talks/2016/47-gzLFDc65VEY.md) — Nati Cohen
- [How to Build a Micro-services Infrastructure In 7 Days](/wiki/talks/2016/49-RjNV6Iw6uME.md) — Gil Tayar

### 2015

- [Continious Deployment with Docker](/wiki/talks/2015/02-9z8safOdyFE.md) — Ariel Moskovich
- [open source, CloudSlang – open source workflow engine to automate your docker process](/wiki/talks/2015/05-KT1blvwXzL8.md) — Meir Wahnon
- [Consul - much more than a Service Discovery Tool](/wiki/talks/2015/45-S6QomjOdAC0.md) — Alon Becker

### 2014

- [Ignites - Making Drones Dance](/wiki/talks/2014/03-dzN88byWM-0.md) — Aviv Cnaan
- [Open Source in Israel - Celestial](/wiki/talks/2014/17-h02GppHlZQg.md) — Ronen Narkis
- [Open Source in Israel - The making of a new open OS](/wiki/talks/2014/23-oOQ0XQZK0WY.md) — Dor Laor
- [Ignites - Tools and Tricks for building a remote friendly team](/wiki/talks/2014/37-thdowZQuwV8.md) — Joey Simhon
- [Ignites - Docker](/wiki/talks/2014/39-iLrw_c4tXx0.md) — Shlomi Fruchter
- [A real life continuous integration war story](/wiki/talks/2014/49-ABxbam-C99c.md) — Gil Hoffer
- [A Hypervisor, a container and a zeroVm were sitting in a restaurant](/wiki/talks/2014/51-DtspTq7yFPk.md) — Dor Laor

### 2013

- [Big data in the cloud](/wiki/talks/2013/10-JyyBuDN6Qn0.md) — Nati Shalom
- [River - A data flow management infrastructure](/wiki/talks/2013/28-EzsckTggDiM.md) — Harel Ben Attia
- [Vagrant and Puppet, your ops sketching board](/wiki/talks/2013/32-R8CD97SE6Eg.md) — Ronen Narkis
