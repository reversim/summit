# DevOps

CI/CD, infrastructure automation, containerization, deployment, and cloud operations.

115 talks, 2013–2026.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community has explored DevOps and operational infrastructure as core pillars of modern engineering, shifting away from manual tasks and traditional IT silos toward automated, developer-centric models. Over the years, discussions have emphasized that deployment, configuration, and monitoring must be treated with the same rigorous software engineering principles as application code. Key lessons highlight the importance of short release cycles, immutable infrastructure, and robust feedback loops, while warning against the dangers of over-engineering, alert fatigue, and premature optimization. Furthermore, recent conversations underscore how internal developer platforms and autonomous AI agents are transforming operational workflows by reducing cognitive load and scaling reliability.

## Start here

- [Continuous Deployment at scale](/wiki/talks/2013/15-phFcnLfB2fY.md) — Itai Hochman (2013)
- [The way to unified CI/CD using Ansible](/wiki/talks/2016/20-AT1M_MDDJKo.md) — Hadar Davidovich (2016)
- [How Internal Platforms Drive Business Outcomes in the AI Era](/wiki/talks/2025/23-bnlavNPLz5A.md) — Yifat Yaacov Matatof (2025)

## How it changed over the years

DevOps discussions have evolved significantly between 2013 and 2026. Early talks in 2013 and 2014 focused on foundational configuration management, branching models like git-flow, basic continuous deployment, and early containerization tools like Docker. By 2015 and 2016, the focus expanded toward microservices orchestration, container scheduling with Mesos and Marathon, automated testing pipelines, and service discovery tools like Consul. Between 2017 and 2021, talks centered on advanced operational practices, including chaos engineering, infrastructure-as-code, secrets management, serverless architectures, and supply chain security. From 2022 to 2026, the discourse shifted heavily toward internal developer platforms, multi-architecture container builds, declarative database schema deployments, and the integration of large language models and autonomous AI agents into CI/CD and on-call operations.

## Themes

### CI/CD and Deployment Pipelines

Strategies and tooling for achieving continuous integration, fast deployments, and reliable release pipelines without breaking production.

- [A Successful Git branching model with git-flow](/wiki/talks/2013/11-qKLz4CNRBb0.md) — Igal Tabachnik (2013)
- [Continuous Deployment at scale](/wiki/talks/2013/15-phFcnLfB2fY.md) — Itai Hochman (2013)
- [Open Source in Israel - Codein](/wiki/talks/2014/21-4I4O4n0jOg8.md) — Ohad Shai (2014)
- [A real life continuous integration war story](/wiki/talks/2014/49-ABxbam-C99c.md) — Gil Hoffer (2014)
- [The way to unified CI/CD using Ansible](/wiki/talks/2016/20-AT1M_MDDJKo.md) — Hadar Davidovich (2016)
- [10 Real problems and solutions for your Build & Deploy process](/wiki/talks/2016/24-H5Yo5a8SG6g.md) — Ariel Moskovich (2016)
- [Automate Your Review Process](/wiki/talks/2017/51-Nh8BOemNs8s.md) — Eliran Bivas (2017)
- [CI גברת עם](/wiki/talks/2019/62-H-WKM0Qtqf4.md) — Iftach Bar & Yoni Tsafir (2019)
- [Breaking Out of CI Environments](/wiki/talks/2021/27-Y-LCKNytF1k.md) — Rotem Bar & Omer Gil (2021)
- [DRYing up your CI/CD with Git Rebase](/wiki/talks/2024/51-tanetBVMefc.md) — Erik Zaadi (2024)

### Infrastructure Automation and Containerization

Building, provisioning, and scaling environments using containers, serverless platforms, and automated infrastructure tools.

- [Vagrant and Puppet, your ops sketching board](/wiki/talks/2013/32-R8CD97SE6Eg.md) — Ronen Narkis (2013)
- [Open Source in Israel - Celestial](/wiki/talks/2014/17-h02GppHlZQg.md) — Ronen Narkis (2014)
- [Ignites - Docker](/wiki/talks/2014/39-iLrw_c4tXx0.md) — Shlomi Fruchter (2014)
- [A Hypervisor, a container and a zeroVm were sitting in a restaurant](/wiki/talks/2014/51-DtspTq7yFPk.md) — Dor Laor (2014)
- [Continious Deployment with Docker](/wiki/talks/2015/02-9z8safOdyFE.md) — Ariel Moskovich (2015)
- [open source, CloudSlang – open source workflow engine to automate your docker process](/wiki/talks/2015/05-KT1blvwXzL8.md) — Meir Wahnon (2015)
- [How to Build a Micro-services Infrastructure In 7 Days](/wiki/talks/2016/49-RjNV6Iw6uME.md) — Gil Tayar (2016)
- [nuclio - a super-fast open-source serverless](/wiki/talks/2018/57-DpSUGhPPswA.md) — Yaron Haviv (2018)
- [The Architectural Transformations of Building Corvid](/wiki/talks/2020/03-n3z7u79VSkM.md) — Yoav Abrahami (2020)
- [Tips for Building Multi-Architecture Containers](/wiki/talks/2024/15-QjYo8eJj0tg.md) — Nati Cohen (2024)
- [Turbocharge your kubernetes cluster with Operators](/wiki/talks/2024/48-kwACp1K_yrQ.md) — Gil Bahat (2024)
- [Minicloud: a High-Fidelity Multi-Cloud Simulator](/wiki/talks/2026/30-uF4O5KnaLUQ.md) — Avi Kivity (2026)

### Monitoring, Reliability, and Incident Response

Approaches for gaining system observability, managing alerts, running chaos drills, and handling production outages effectively.

- [Power Trip with a Power Drill - Monitoring distributed systems with Riemann](/wiki/talks/2015/17-3yVEeIyTHHE.md) — Itai Frenkel (2015)
- [A Brand new Immune System for a Brand New Google Product](/wiki/talks/2016/19-R9CfZlbkd2g.md) — Itay Maman (2016)
- [The Performance Investigator's Field Guide](/wiki/talks/2017/20-NgSxx-JO5Xo.md) — Sasha Goldshtein (2017)
- [Chaos Drills FTW - Introducing GomJabbar](/wiki/talks/2017/28-Jecwwd_xoiI.md) — Eran Harel (2017)
- [To err is human: Introduction to modern safety thinking](/wiki/talks/2017/42-vhYiL9xxwuE.md) — Avishai Ish Shalom (2017)
- [Monitoria - A Monitoring Democracy](/wiki/talks/2018/32-R03hGovUvpw.md) — Yaron Idan (2018)
- [Nothing Good Ever Happens After 2am](/wiki/talks/2019/33-vueK_1Gm93c.md) — Daniel Korn (2019)
- [The Reboot, Reloaded](/wiki/talks/2021/02-dEjeS2avtis.md) — Avishai Ish Shalom (2021)
- [The (ir)rational Incident Response: How Psychological Biases Affects Incident...](/wiki/talks/2021/26-mrYfZVsjXFs.md) — Boris Cherkasky (2021)
- [When the Firefighters Come Knocking](/wiki/talks/2021/31-WIOZDQY71AY.md) — Barak Luzon & Ariel Pisetzky (2021)
- [Troubleshooting: from Art, to Science to Automation](/wiki/talks/2024/31-CJNATrVcuws.md) — Aviva Peisach (2024)
- [Building Resilience: A Journey of Crafting and Validating Our DR Plan](/wiki/talks/2024/54-wY3GHppd4l0.md) — Yedidya Schwartz (2024)
- [Sleep Tight, the Agent’s On-Call: Autonomous Ops in the Real World](/wiki/talks/2026/37-BXPnRPw_VGs.md) — Shira Navot (2026)

### Internal Developer Platforms

Creating centralized internal platforms and self-service tools that empower developers to manage infrastructure, environments, and workflows independently.

- [One platform to rule them all](/wiki/talks/2017/61-hsNxTW8v_bc.md) — Moshe Eshel (2017)
- [Deploy and Destroy: Testing Environments](/wiki/talks/2019/45-GXx2Fl2AtzA.md) — Michael Arenzon (2019)
- [How Internal Platforms Drive Business Outcomes in the AI Era](/wiki/talks/2025/23-bnlavNPLz5A.md) — Yifat Yaacov Matatof (2025)

### AI and Agentic Operations

Integrating artificial intelligence, LLMs, and autonomous agents into CI/CD pipelines, troubleshooting, and on-call management.

- [Agentic AI in DevOps](/wiki/talks/2025/40-tS7oXioM1CM.md) — Bella Markovich & Haggai Philip Zagury (2025)
- [The Dev Team Has New Teammates (and They’re Autonomous)](/wiki/talks/2025/53-l9Tez1wEkow.md) — Michael Arenzon (2025)
- [Stop Lying to Your Agent! Build a Service Graph It Can Trust](/wiki/talks/2026/05-Iil6igIJ6XE.md) — Alon Nativ (2026)
- [Rebuilding the Software Factory: The Blueprint for Agentic Builders](/wiki/talks/2026/14-FzvKzVNmFkY.md) — Tal Salmona (2026)
- [The Agent Acts, The Owner Sleeps: Trust and Control For an Always-On AI Agent](/wiki/talks/2026/52-a9pnOlI9wTI.md) — Jenia Barabanov (2026)

## Different views

- Some talks argue for removing application caching layers entirely to avoid architectural complexity and invalidation issues, while other discussions focus on optimizing caching modules and browser directives. [2013: I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) [2013: Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md)
- Some speakers advocate for centralized managed hosting and physical data centers for predictability and control, whereas others emphasize dynamic cloud-native scalability and serverless execution. [2013: Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) [2019: Orchestrating Data Workflows Using a Fully Serverless Architecture](/wiki/talks/2019/02-T7x4fC-9H9c.md)

## Related topics

[Architecture](/wiki/topics/architecture.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Cloud Computing](/wiki/topics/cloud.md), [Infrastructure](/wiki/topics/infrastructure.md)

## All talks

### 2026

- [Stop Lying to Your Agent! Build a Service Graph It Can Trust](/wiki/talks/2026/05-Iil6igIJ6XE.md) — Alon Nativ
- [LLMs Stole the Fun, Then Gave It Back With Better Data](/wiki/talks/2026/13-vMvUGXs-0u8.md) — Dean Langsam
- [Rebuilding the Software Factory: The Blueprint for Agentic Builders](/wiki/talks/2026/14-FzvKzVNmFkY.md) — Tal Salmona
- [From a Single Skill to a Sea of Skills: Architecting LLM Agents in Production](/wiki/talks/2026/27-Wudy2TOkzmA.md) — Ortal Ashkenazi
- [Minicloud: a High-Fidelity Multi-Cloud Simulator](/wiki/talks/2026/30-uF4O5KnaLUQ.md) — Avi Kivity
- [Sleep Tight, the Agent’s On-Call: Autonomous Ops in the Real World](/wiki/talks/2026/37-BXPnRPw_VGs.md) — Shira Navot
- [The Agent Acts, The Owner Sleeps: Trust and Control For an Always-On AI Agent](/wiki/talks/2026/52-a9pnOlI9wTI.md) — Jenia Barabanov
- [Six Months Living with a Personal Agent: What Works, What Broke, What I Learned](/wiki/talks/2026/54-295ekDqnbmY.md) — Dvir Arad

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
- [10 Real problems and solutions for your Build & Deploy process](/wiki/talks/2016/24-H5Yo5a8SG6g.md) — Ariel Moskovich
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
