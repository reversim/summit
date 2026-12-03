# DevOps

CI/CD, infrastructure automation, containerization, deployment, and cloud operations.

107 talks, 2013–2025.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community views DevOps not as a standalone job title or a separate operational silo, but as an organizational perspective and engineering culture deeply intertwined with software development. Over the years, discussions have emphasized developer-centric operations, shared responsibility, and the elimination of manual roadblocks to achieve rapid release velocity without sacrificing stability. Key lessons highlight that successful deployment pipelines require robust automation, rigorous testing, and treating internal infrastructure and platforms as products built for developer experience.

## Start here

- [The way to unified CI/CD using Ansible](/wiki/talks/2016/20-AT1M_MDDJKo.md) — Hadar Davidovich (2016)
- [How Internal Platforms Drive Business Outcomes in the AI Era](/wiki/talks/2025/23-bnlavNPLz5A.md) — Yifat Yaacov Matatof (2025)

## How it changed over the years

DevOps talks at Reversim have evolved significantly from early concerns about basic configuration management, custom scripts, and manual server provisioning to modern containerization, Kubernetes, infrastructure-as-code, and serverless architectures. In the 2013-2014 period, speakers tackled the basics of source control, continuous deployment at scale, and early container tools like Docker and Vagrant. By 2015-2019, focus shifted toward microservices orchestration, advanced monitoring, and dynamic testing environments. In the 2020-2025 era, talks increasingly concentrated on platform engineering, supply chain security, and integrating generative AI and autonomous agents directly into CI/CD pipelines.

## Themes

### CI/CD and Deployment Pipelines

Automating the path from code commit to production through continuous integration, deployment pipelines, and efficient release strategies.

- [Continuous Deployment at scale](/wiki/talks/2013/15-phFcnLfB2fY.md) — Itai Hochman (2013)
- [A real life continuous integration war story](/wiki/talks/2014/49-ABxbam-C99c.md) — Gil Hoffer (2014)
- [The way to unified CI/CD using Ansible](/wiki/talks/2016/20-AT1M_MDDJKo.md) — Hadar Davidovich (2016)
- [10 Real problems and solutions for your Build & Deploy process](/wiki/talks/2016/24-H5Yo5a8SG6g.md) — Ariel M. Moskovich (2016)
- [DRYing up your CI/CD with Git Rebase](/wiki/talks/2024/51-tanetBVMefc.md) — Erik Zaadi (2024)

### Containerization and Infrastructure Automation

Leveraging containers, multi-architecture builds, serverless platforms, and configuration tools to manage infrastructure reliably.

- [Vagrant and Puppet, your ops sketching board](/wiki/talks/2013/32-R8CD97SE6Eg.md) — Ronen Narkis (2013)
- [Ignites - Docker](/wiki/talks/2014/39-iLrw_c4tXx0.md) — Shlomi Fruchter (2014)
- [Continious Deployment with Docker](/wiki/talks/2015/02-9z8safOdyFE.md) — Ariel Moskovich (2015)
- [Tips for Building Multi-Architecture Containers](/wiki/talks/2024/15-QjYo8eJj0tg.md) — Nati Cohen (2024)
- [Turbocharge your kubernetes cluster with Operators](/wiki/talks/2024/48-kwACp1K_yrQ.md) — Gil Bahat (2024)

### Internal Developer Platforms and Developer Experience

Building centralized internal tools, self-service provisioning systems, and platforms to reduce cognitive load and scale engineering velocity.

- [One platform to rule them all](/wiki/talks/2017/61-hsNxTW8v_bc.md) — Moshe Eshel (2017)
- [Deploy and Destroy: Testing Environments](/wiki/talks/2019/45-GXx2Fl2AtzA.md) — Michael Arenzon (2019)
- [From a Backend Developer to DevOps - THE FORCE AWAKENS](/wiki/talks/2024/45-cAvBDGMDsoY.md) — Mey Beisaron (2024)
- [How Internal Platforms Drive Business Outcomes in the AI Era](/wiki/talks/2025/23-bnlavNPLz5A.md) — Yifat Yaacov Matatof (2025)
- [How We Handed the Keys to Marketing - Building a Self-Serve Marketing Stack](/wiki/talks/2025/42-ud4TBzbMY6c.md) — Yonatan Bergman (2025)

### Security and Supply Chain Protection

Shifting security to the left, managing secrets securely, hardening CI/CD pipelines against attacks, and securing dependencies.

- [Shifting Sec to the Left with Conjur Open Source](/wiki/talks/2018/26-AUqQdzWc2Yc.md) — Inbal Zilberman Kubovsky (2018)
- [Breaking Out of CI Environments](/wiki/talks/2021/27-Y-LCKNytF1k.md) — Rotem Bar & Omer Gil (2021)
- [Stranger Danger: Your Node.js Attack Surface Just Got Bigger](/wiki/talks/2021/30-Qa-UfhkflIM.md) — Liran Tal (2021)
- [Don't get hacked!](/wiki/talks/2024/03-6hdvLeHzL88.md) — Ran Bar Zik (2024)
- [LLMs Suck at Cyber Intel—Unless You Hack Them Right](/wiki/talks/2025/51-Bk4Z_bthGV0.md) — Inga Cherny (2025)

### Incident Response and System Resilience

Developing robust disaster recovery plans, embracing blameless incident cultures, injecting chaos drills, and managing operational stress.

- [Chaos Drills FTW - Introducing GomJabbar](/wiki/talks/2017/28-Jecwwd_xoiI.md) — Eran Harel (2017)
- [Nothing Good Ever Happens After 2am](/wiki/talks/2019/33-vueK_1Gm93c.md) — Daniel Korn (2019)
- [When the Firefighters Come Knocking](/wiki/talks/2021/31-WIOZDQY71AY.md) — Barak Luzon & Ariel Pisetzky (2021)
- [Troubleshooting: from Art, to Science to Automation](/wiki/talks/2024/31-CJNATrVcuws.md) — Aviva Peisach (2024)
- [Building Resilience: A Journey of Crafting and Validating Our DR Plan](/wiki/talks/2024/54-wY3GHppd4l0.md) — Yedidya Schwartz (2024)

## Different views

- Some speakers argue for self-hosted physical hosting or managed servers to maintain absolute predictability and control, while others advocate for fully serverless and cloud-native managed architectures to avoid infrastructure management overhead. [2013: Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) [2019: Orchestrating Data Workflows Using a Fully Serverless Architecture](/wiki/talks/2019/02-T7x4fC-9H9c.md)
- Regarding database schema management, some perspectives treat schema changes as localized ORM or application code tasks, whereas others strongly recommend adopting a declarative infrastructure approach separate from application code. [2022: It’s time for relational databases to focus on developers](/wiki/talks/2022/31-4alePSc9DVg.md) [2024: Stop using your ORM to manage your database schema](/wiki/talks/2024/13-PezOrCKBYEM.md)

## Related topics

[Architecture](/wiki/topics/architecture.md), [Cloud Computing](/wiki/topics/cloud.md), [Infrastructure](/wiki/topics/infrastructure.md), [Security](/wiki/topics/security.md), [Developer Experience](/wiki/topics/developer-experience.md)

## All talks

### 2025

- [How Internal Platforms Drive Business Outcomes in the AI Era](/wiki/talks/2025/23-bnlavNPLz5A.md) — Yifat Yaacov Matatof
- [When Labels Are Missing: Building ML Pipelines Without Annotated Data](/wiki/talks/2025/25-eQRWhX4ou2U.md) — Amit Avni Yaccobi
- [Evaluating Your AI Agent: How Do You Properly Measure Performance?](/wiki/talks/2025/27-YIHAw85KVTA.md) — Linoy Cohen
- [Agentic AI in DevOps](/wiki/talks/2025/40-tS7oXioM1CM.md) — Bella Markovich & Haggai Philip Zagury
- [How We Handed the Keys to Marketing - Building a Self-Serve Marketing Stack](/wiki/talks/2025/42-ud4TBzbMY6c.md) — Yonatan Bergman
- [LLMs Suck at Cyber Intel—Unless You Hack Them Right](/wiki/talks/2025/51-Bk4Z_bthGV0.md) — Inga Cherny
- [The Dev Team Has New Teammates (and They’re Autonomous)](/wiki/talks/2025/53-l9Tez1wEkow.md) — Michael Arenzon

### 2024

- [Don't get hacked!](/wiki/talks/2024/03-6hdvLeHzL88.md) — Ran Bar Zik
- [Stop using your ORM to manage your database schema](/wiki/talks/2024/13-PezOrCKBYEM.md) — Rotem Tamir
- [Tips for Building Multi-Architecture Containers](/wiki/talks/2024/15-QjYo8eJj0tg.md) — Nati Cohen
- [Troubleshooting: from Art, to Science to Automation](/wiki/talks/2024/31-CJNATrVcuws.md) — Aviva Peisach
- [Lies, Damned Lies, Metrics and KPIs](/wiki/talks/2024/37-O4GuA7KQhKM.md) — Roy Osherove
- [Playful Programming: Trolling Friends with Hilarious Code](/wiki/talks/2024/40-Rsbqb_zvZw8.md) — Eyal Trabelsi
- [From a Backend Developer to DevOps - THE FORCE AWAKENS](/wiki/talks/2024/45-cAvBDGMDsoY.md) — Mey Beisaron
- [Turbocharge your kubernetes cluster with Operators](/wiki/talks/2024/48-kwACp1K_yrQ.md) — Gil Bahat
- [Embrace the power of a Sourcerer: Writing plugins and extensions for your favorite tools/ Liri Sokol](/wiki/talks/2024/50-ruAbh31MePo.md)
- [DRYing up your CI/CD with Git Rebase](/wiki/talks/2024/51-tanetBVMefc.md) — Erik Zaadi
- [Building Resilience: A Journey of Crafting and Validating Our DR Plan](/wiki/talks/2024/54-wY3GHppd4l0.md) — Yedidya Schwartz
- [Testing for Data Science: boosting ML reliability with Great Expectations](/wiki/talks/2024/55-wlP-e-GMCCw.md) — Rachel Abo

### 2022

- [Behind the scenes of the most famous bot in Israel](/wiki/talks/2022/14-0wNS3Ux3kX8.md) — Shilo Magen
- [How I became the world's first Quantum DevOps engineer](/wiki/talks/2022/25-D15eKbqqmDc.md) — Shahak Lahav
- [Node Save The Trees](/wiki/talks/2022/28-7L_xe5Ze5EI.md) — Galia Ruppin
- [The Golem Turns On His Creator - How I took home automation too far](/wiki/talks/2022/29-LhenT8G5hVc.md) — Gilad Shoham
- [It’s time for relational databases to focus on developers](/wiki/talks/2022/31-4alePSc9DVg.md) — Shlomi Noach

### 2021

- [The Reboot, Reloaded](/wiki/talks/2021/02-dEjeS2avtis.md) — Avishai Ish Shalom
- [Maintaining an Open Source - The Good, Bad & Ugly](/wiki/talks/2021/10-q_tBjaKlDPI.md) — Ohad Shai
- [Open Sourcing a Successful Internal Project](/wiki/talks/2021/11-VLojgjqSNnE.md) — Natan Silnitsky
- [The (ir)rational Incident Response: How Psychological Biases Affects Incident...](/wiki/talks/2021/26-mrYfZVsjXFs.md) — Boris Cherkasky
- [Breaking Out of CI Environments](/wiki/talks/2021/27-Y-LCKNytF1k.md) — Rotem Bar & Omer Gil
- [Stranger Danger: Your Node.js Attack Surface Just Got Bigger](/wiki/talks/2021/30-Qa-UfhkflIM.md) — Liran Tal
- [When the Firefighters Come Knocking](/wiki/talks/2021/31-WIOZDQY71AY.md) — Barak Luzon & Ariel Pisetzky
- [Reverse Engineering: an Insider Story](/wiki/talks/2021/41-nf63PkCeUjA.md) — Dotan Nahum
- [Write Thousands of Tests and Catch Bugs Earlier with Property-Based Testing](/wiki/talks/2021/52-ahGLUdW3cqk.md) — Shai Geva

### 2020

- [The Architectural Transformations of Building Corvid](/wiki/talks/2020/03-n3z7u79VSkM.md) — Yoav Abrahami

### 2019

- [Orchestrating Data Workflows Using a Fully Serverless Architecture](/wiki/talks/2019/02-T7x4fC-9H9c.md) — Tomer Levi
- [How to Reach the Moon](/wiki/talks/2019/07-mNz0IL2g7eo.md) — Yoav Landsman
- [How to grow and stay small?](/wiki/talks/2019/15-PjIQzcx8kRc.md) — Gal Bar
- [Microservices: A retrospective](/wiki/talks/2019/19-cR0d0hIpkxI.md) — Tomer Gabel
- [How we built a scalable end-to-end architecture for real-life machine learning](/wiki/talks/2019/24-hR8zRnIocwY.md) — Eilon Reshef
- [Agile Data Science](/wiki/talks/2019/27-YXGHuWhXrUE.md) — Noa Agiv
- [Nothing Good Ever Happens After 2am](/wiki/talks/2019/33-vueK_1Gm93c.md) — Daniel Korn
- [The wild side of visual tests](/wiki/talks/2019/36-zjmo3u7-Gig.md) — Eran Shapira
- [Deploy and Destroy: Testing Environments](/wiki/talks/2019/45-GXx2Fl2AtzA.md) — Michael Arenzon
- [Tweek - Feature manager for the people](/wiki/talks/2019/48-JNwYyjMtwtk.md) — Yshay Yaacobi
- [CI גברת עם](/wiki/talks/2019/62-H-WKM0Qtqf4.md) — Iftach Bar & Yoni Tsafir
- [Bringing Decades of DevOps Experience To Deep Learning](/wiki/talks/2019/71-JNpbRhaZ3ms.md) — Jesse Freeman

### 2018

- [Gain velocity by switching to Safe Mode](/wiki/talks/2018/07-p8j0_BYB4Ng.md) — Vlad Ioffe
- [Micro Frontends Architecture & in practice](/wiki/talks/2018/13-wRiIXm-Z2ck.md) — Idan Levin
- [Shifting Sec to the Left with Conjur Open Source](/wiki/talks/2018/26-AUqQdzWc2Yc.md) — Inbal Zilberman Kubovsky
- [Monitoria - A Monitoring Democracy](/wiki/talks/2018/32-R03hGovUvpw.md) — Yaron Idan
- [The Hall of shame](/wiki/talks/2018/40-UfvrBBLLmUQ.md) — Sohar Sacks & Ido Viron
- [nuclio - a super-fast open-source serverless](/wiki/talks/2018/57-DpSUGhPPswA.md) — Yaron Haviv

### 2017

- [Moving Fast At Scale](/wiki/talks/2017/03-Qa25xSpYGb4.md) — Randy Shoup
- [The Performance Investigator's Field Guide](/wiki/talks/2017/20-NgSxx-JO5Xo.md) — Sasha Goldshtein
- [Chaos Drills FTW - Introducing GomJabbar](/wiki/talks/2017/28-Jecwwd_xoiI.md) — Eran Harel
- [Open for Business: How Thinking "Productly Open" Will Save You Time](/wiki/talks/2017/33-AGevNM5dAeY.md) — Danny Albocher
- [A David vs. Goliath Tale of Triumph](/wiki/talks/2017/38-6v_SA81jB-Q.md) — Nati Shalom
- [To err is human: Introduction to modern safety thinking](/wiki/talks/2017/42-vhYiL9xxwuE.md) — Avishai Ish Shalom
- [From zero to hero in 30 minutes: Serverless GraphQL/React...](/wiki/talks/2017/50-aBnIeAk5Ua8.md) — Dafna Rosenblum
- [Automate Your Review Process](/wiki/talks/2017/51-Nh8BOemNs8s.md) — Eliran Bivas
- [Building a Product That Both Your Grandma and Chuck Norris Can Use](/wiki/talks/2017/55-H_AnSGHh8YI.md) — Eynav Dagan
- [The Hall of Shame](/wiki/talks/2017/60-wC_GIP_C4fc.md)
- [One platform to rule them all](/wiki/talks/2017/61-hsNxTW8v_bc.md) — Moshe Eshel

### 2016

- [Front End Test Automation: past, present and future](/wiki/talks/2016/08-JZ_KMkHOR7M.md) — Oren Rubin
- [Social Soccer Betting Application](/wiki/talks/2016/10-JxdYo_X-H_A.md) — Roi Ezra
- [Is it good enough? or - what is MVP?](/wiki/talks/2016/14-qq_vQgweVRU.md) — Moran Shimron
- [A Brand new Immune System for a Brand New Google Product](/wiki/talks/2016/19-R9CfZlbkd2g.md) — Itay Maman
- [The way to unified CI/CD using Ansible](/wiki/talks/2016/20-AT1M_MDDJKo.md) — Hadar Davidovich
- [Simple, Battle Proven, Microservices Strategy](/wiki/talks/2016/21-Rc1K1CXjb7s.md) — Erez Lotan
- ["Operations" - you keep using that word, but I don’t think it means ...](/wiki/talks/2016/23-PfCeK6bxmoA.md) — Avishai Ish-Shalom
- [10 Real problems and solutions for your Build & Deploy process](/wiki/talks/2016/24-H5Yo5a8SG6g.md) — Ariel M. Moskovich
- [DevOps paradigm in R&D day-to-day](/wiki/talks/2016/25-nEu8zAIqTRQ.md) — Adi Shacham-Shavit
- [Measuring and monitoring client side performance](/wiki/talks/2016/38-EA-Cd0ZHt6M.md) — Nir Nahum
- [From Quality Assurance to Quality Enablement](/wiki/talks/2016/43-pRBrQW_Slo8.md) — Amit Roseberger
- [Reverse Engineering the "Human API" for Automation and Profit](/wiki/talks/2016/47-gzLFDc65VEY.md) — Nati Cohen
- [How to Build a Micro-services Infrastructure In 7 Days](/wiki/talks/2016/49-RjNV6Iw6uME.md) — Gil Tayar
- [From 400 bugs to 0 in 2 weeks - What we found below the "Static Analysis hood" ...](/wiki/talks/2016/55-lsM346P9-K8.md) — Yonatan Maman
- [The Hall of Shame](/wiki/talks/2016/56-eDP-twWcCUA.md)

### 2015

- [Continious Deployment with Docker](/wiki/talks/2015/02-9z8safOdyFE.md) — Ariel Moskovich
- [Eating the cake while leaving it whole (keeping your core business closed source)](/wiki/talks/2015/04-aWnmB3QrYtw.md) — Ori Hoch
- [open source, CloudSlang – open source workflow engine to automate your docker process](/wiki/talks/2015/05-KT1blvwXzL8.md) — Meir Wahnon
- [Power Trip with a Power Drill - Monitoring distributed systems with Riemann](/wiki/talks/2015/17-3yVEeIyTHHE.md) — Itai Frenkel
- [Magneto - taking our Automated Testing to the next level](/wiki/talks/2015/28-Sww6TSYRcgo.md) — Ran Ben Aharon
- [Experimenting on Humans - Advanced A-B Testing](/wiki/talks/2015/32-fe8rN_er3kU.md) — Talya Gendler
- [Confessions of a Java developer that fell in love with the Groovy language](/wiki/talks/2015/44-3pdFdbvaUyg.md) — Victor Trakhtenberg
- [Consul - much more than a Service Discovery Tool](/wiki/talks/2015/45-S6QomjOdAC0.md) — Alon Becker

### 2014

- [Scaling the R&D While Maintaining Quality](/wiki/talks/2014/11-XCI_-PRJIM4.md) — Aviran Mordo
- [Open Source in Israel - Celestial](/wiki/talks/2014/17-h02GppHlZQg.md) — Ronen Narkis
- [Open Source in Israel - Codein](/wiki/talks/2014/21-4I4O4n0jOg8.md) — Ohad Shai
- [Ignites - The E2E SE Engineer](/wiki/talks/2014/29-C8iS7X1rilk.md) — Lior Cohen
- [Ignites - Tools and Tricks for building a remote friendly team](/wiki/talks/2014/37-thdowZQuwV8.md) — Joey Simhon
- [Ignites - Docker](/wiki/talks/2014/39-iLrw_c4tXx0.md) — Shlomi Fruchter
- [Engineering your culture- how to keep your engineers happy](/wiki/talks/2014/43-pfru6Oflx5I.md) — Oren Ellenbogen
- [DevOps Redux](/wiki/talks/2014/44-35Cz-dTcgTY.md) — Tomer Gabel
- [Code Review - Just Do It!](/wiki/talks/2014/47-z8dYrdD2uB0.md) — Avi Etzioni
- [Building Company Culture for Scale](/wiki/talks/2014/48-K-Qku6J49ok.md) — Ori Lahav
- [A real life continuous integration war story](/wiki/talks/2014/49-ABxbam-C99c.md) — Gil Hoffer
- [A Hypervisor, a container and a zeroVm were sitting in a restaurant](/wiki/talks/2014/51-DtspTq7yFPk.md) — Dor Laor
- [The Hall of Shame](/wiki/talks/2014/52-JgEXPmkL5pg.md)
- [Alive and kicking - evolving QA to meet future challenges](/wiki/talks/2014/53-lcyCX2Hzdnk.md) — Omri Lapidot

### 2013

- [I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) — Dimitri Krassovski & Eugene Olshenbaum
- [A Successful Git branching model with git-flow](/wiki/talks/2013/11-qKLz4CNRBb0.md) — Igal Tabachnik
- [Continuous Deployment at scale](/wiki/talks/2013/15-phFcnLfB2fY.md) — Itai Hochman
- [Building Lightweight Products](/wiki/talks/2013/17-5XfjKHrPxkE.md) — Uri Lavi
- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami
- [River - A data flow management infrastructure](/wiki/talks/2013/28-EzsckTggDiM.md) — Harel Ben Attia
- [Vagrant and Puppet, your ops sketching board](/wiki/talks/2013/32-R8CD97SE6Eg.md) — Ronen Narkis
