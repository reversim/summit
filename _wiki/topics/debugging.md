# Debugging

Troubleshooting, monitoring, observability, logging, and production incident response.

69 talks, 2014–2025.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community views debugging, monitoring, and incident response not merely as technical chores, but as vital pillars of resilient software engineering and developer culture. Across numerous talks, engineers share hard-earned lessons about the limits of traditional debugging tools and the dangers of relying on superficial green dashboards or raw averages that mask underlying system degradation. The overarching theme is that complex distributed systems and human factors are deeply intertwined; true observability requires tracking behavioral signals, statistical percentiles, and request trajectories rather than just isolated technical logs.

## Start here

- [The Performance Investigator's Field Guide](/wiki/talks/2017/20-NgSxx-JO5Xo.md) — Sasha Goldshtein (2017)
- [Goodbye Logs, Hello Distributed Tracing!](/wiki/talks/2021/25-tLc0OGrNRbI.md) — Ilai Fallach (2021)
- [A Brief History of Observability](/wiki/talks/2022/15-uzy3exRq-v4.md) — Assaf Dayan (2022)

## How it changed over the years

Discussions on debugging and monitoring have evolved significantly from early operational challenges to modern observability and resilience engineering. In 2014 and 2015, talks focused on early open-source monitoring daemons, basic JVM garbage collection logs, and humorous retellings of production disasters. By 2016 and 2017, the scope expanded to advanced Linux kernel tracing with eBPF, client-side performance monitoring, and the shift toward proactive anomaly detection. Into the 2020s, talks heavily emphasized standardized distributed tracing via Open Telemetry, the psychological biases of incident response, chaos engineering, and addressing the limitations of traditional frontend monitoring in favor of user-centric business metrics.

## Themes

### Production Failures and Post-Mortems

Engineers share humbling stories of catastrophic production bugs, accidental database deletions, and system outages, extracting valuable lessons on human error, safety practices, and resilience.

- [The Hall of Shame](/wiki/talks/2014/52-JgEXPmkL5pg.md) (2014)
- [The Hall of Shame](/wiki/talks/2015/07-Cu6YrySKX9U.md) — Multiple speakers (2015)
- [The Hall of Shame](/wiki/talks/2017/60-wC_GIP_C4fc.md) (2017)
- [The Hall of shame](/wiki/talks/2018/40-UfvrBBLLmUQ.md) — Sohar Sacks & Ido Viron (2018)
- [Nothing Good Ever Happens After 2am](/wiki/talks/2019/33-vueK_1Gm93c.md) — Daniel Korn (2019)
- [Getting to Love Incidents](/wiki/talks/2022/40-pb-8jChZAsE.md) — Oleg Chernoguz (2022)

### Observability, Metrics, and Tracing

Explorations of how to gain deep visibility into complex systems by moving beyond basic logs and green dashboards to adopt distributed tracing, telemetry standards, and performance profiling.

- [Ignites, JVM Garbage Collection logs, you do not want to ignore them](/wiki/talks/2015/39-ATj3lCpjrU8.md) — Haim Yadid (2015)
- [Monitoria - A Monitoring Democracy](/wiki/talks/2018/32-R03hGovUvpw.md) — Yaron Idan (2018)
- [Clarizen adventures with the wild GC in the holiday season](/wiki/talks/2019/34-bOs9jr2dlrY.md) — Tamir Dresher (2019)
- [Goodbye Logs, Hello Distributed Tracing!](/wiki/talks/2021/25-tLc0OGrNRbI.md) — Ilai Fallach (2021)
- [A Brief History of Observability](/wiki/talks/2022/15-uzy3exRq-v4.md) — Assaf Dayan (2022)
- [Not Broken Yet: Observability Beyond the Obvious](/wiki/talks/2025/15-PpF3gOQoRiQ.md) — Oren Efraim (2025)
- [The Illusion of Success: Rethinking Frontend Monitoring](/wiki/talks/2025/24-bKfjnMmcQzU.md) — Boris Litvinsky (2025)

### Kernel Tracing and Low-Level Debugging

Advanced techniques for investigating software performance, system internals, and network behavior using kernel technologies like eBPF and low-level instrumentation.

- [The Next Linux Superpower: eBPF Primer](/wiki/talks/2016/06-2_ueSCacllY.md) — Sasha Goldshtein (2016)
- [Understanding Java’s Debugging Internals](/wiki/talks/2021/14-0EgZrL7hxSM.md) — Liran Haimovitch (2021)
- [How Kernel Programming Escaped the Kernel](/wiki/talks/2025/06-3szsVuuMrFw.md) — Ori Shussman (2025)

### Incident Response and Human Factors

Examining how psychological biases, cognitive traps, and team culture influence high-pressure troubleshooting and outage management.

- [To err is human: Introduction to modern safety thinking](/wiki/talks/2017/42-vhYiL9xxwuE.md) — Avishai Ish Shalom (2017)
- [Debugging (with) your mind](/wiki/talks/2019/75-JG37q97YDWM.md) — Gilad Ben Yossef (2019)
- [The (ir)rational Incident Response: How Psychological Biases Affects Incident...](/wiki/talks/2021/26-mrYfZVsjXFs.md) — Boris Cherkasky (2021)
- [When the Firefighters Come Knocking](/wiki/talks/2021/31-WIOZDQY71AY.md) — Barak Luzon & Ariel Pisetzky (2021)
- [Antifragile Teams - how to build teams that gain from disorder and randomness](/wiki/talks/2022/41-CKQ5hIUVano.md) — Guy Grinapell (2022)

### Anomaly Detection and Stream Processing

Applying statistical models, machine learning, and stream processing frameworks to detect unexpected anomalies and performance deviations in large datasets.

- [Anomaly detection in big data sets](/wiki/talks/2016/57-dedGFA5WGNE.md) — David Gruzman (2016)
- [Massive Scale Anomaly Detection Framework](/wiki/talks/2019/43-YxRNT_8yeFc.md) — Uri Silberstein & Guy Gerson (2019)
- [Anomaly Detection: The Bad Boy of Data Science](/wiki/talks/2019/73-FOoLZwN-wMQ.md) — Bar Vinograd (2019)
- [Standard Score for Trend Analysis](/wiki/talks/2025/37-rOiINwgpdYs.md) — Guy Louzon (2025)

### Chaos Engineering and Resilience

Proactively testing system reliability by intentionally injecting failures, managing traffic queues, and implementing automated throttling to prevent catastrophic crashes.

- [Chaos Drills FTW - Introducing GomJabbar](/wiki/talks/2017/28-Jecwwd_xoiI.md) — Eran Harel (2017)
- [Chaos Engineering and How to Manage Data Stages in Large-Scale Complex Data Flow](/wiki/talks/2024/18-TMoIEX_0DiI.md) — Einat Orr (2024)
- [Throttling your service: the good, the bad and the ugly](/wiki/talks/2024/24-teloyUxPAyc.md) — Yonatan Zusman (2024)
- [Timeouts, Retries and the Devil](/wiki/talks/2025/44-wGf2Y6wkESw.md) — Alon Nativ (2025)

## Related topics

[DevOps](/wiki/topics/devops.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Scalability](/wiki/topics/scalability.md), [Infrastructure](/wiki/topics/infrastructure.md), [Performance](/wiki/topics/performance.md)

## All talks

### 2025

- [How Kernel Programming Escaped the Kernel](/wiki/talks/2025/06-3szsVuuMrFw.md) — Ori Shussman
- [Hacking the quarantine with a Raspberry Pi & Electronics](/wiki/talks/2025/07-6olanhgSjAk.md) — Yonatan Mevorach
- [Wildlife S.O.S.: Why Isn't There an App for that?](/wiki/talks/2025/10-1mFHqZDUlt4.md) — Daniella Karni-Harel
- [Not Broken Yet: Observability Beyond the Obvious](/wiki/talks/2025/15-PpF3gOQoRiQ.md) — Oren Efraim
- [The Illusion of Success: Rethinking Frontend Monitoring](/wiki/talks/2025/24-bKfjnMmcQzU.md) — Boris Litvinsky
- [Evaluating Your AI Agent: How Do You Properly Measure Performance?](/wiki/talks/2025/27-YIHAw85KVTA.md) — Linoy Cohen
- [The Secret Masters of Time: Who Really Controls Your datetime.now()?](/wiki/talks/2025/33-nlrJoHdsrtM.md) — Alon Wolenitz
- [Standard Score for Trend Analysis](/wiki/talks/2025/37-rOiINwgpdYs.md) — Guy Louzon
- [Timeouts, Retries and the Devil](/wiki/talks/2025/44-wGf2Y6wkESw.md) — Alon Nativ
- [Curiosity Driven Development](/wiki/talks/2025/50-a2djnPt4gsY.md) — Gwen Shapira

### 2024

- [Harmony Unleashed: Combining Git Trees and Syntax Trees for Fun and Profit](/wiki/talks/2024/07-Aq0GgPUUH90.md) — May Walter
- [Chaos Engineering and How to Manage Data Stages in Large-Scale Complex Data Flow](/wiki/talks/2024/18-TMoIEX_0DiI.md) — Einat Orr
- [Throttling your service: the good, the bad and the ugly](/wiki/talks/2024/24-teloyUxPAyc.md) — Yonatan Zusman
- [Troubleshooting: from Art, to Science to Automation](/wiki/talks/2024/31-CJNATrVcuws.md) — Aviva Peisach
- [The conspiracy of Quantum Computing](/wiki/talks/2024/35-KDs9ykZ2IMs.md) — Yotam Vaknin
- [Everybody Hates Chris? A Day in a Verification Engineer’s Life](/wiki/talks/2024/41-Vwu3Nu2SdFA.md) — Sharon Rones-Makmal

### 2022

- [Behind the scenes of the most famous bot in Israel](/wiki/talks/2022/14-0wNS3Ux3kX8.md) — Shilo Magen
- [A Brief History of Observability](/wiki/talks/2022/15-uzy3exRq-v4.md) — Assaf Dayan
- [לקוד יש בעיה](/wiki/talks/2022/20-WzB_yJRDQmA.md) — Dan Leshem & Jonathan Harel
- [PySnooper: Never use print for debugging again](/wiki/talks/2022/26-oqAEPbi_bCc.md) — Ram Rachum
- [The DX anthology: Volume 3, Chapter 8](/wiki/talks/2022/27-mlybXXeWZpw.md) — Itay Maman
- [Getting to Love Incidents](/wiki/talks/2022/40-pb-8jChZAsE.md) — Oleg Chernoguz
- [Antifragile Teams - how to build teams that gain from disorder and randomness](/wiki/talks/2022/41-CKQ5hIUVano.md) — Guy Grinapell

### 2021

- [Understanding Java’s Debugging Internals](/wiki/talks/2021/14-0EgZrL7hxSM.md) — Liran Haimovitch
- [Goodbye Logs, Hello Distributed Tracing!](/wiki/talks/2021/25-tLc0OGrNRbI.md) — Ilai Fallach
- [The (ir)rational Incident Response: How Psychological Biases Affects Incident...](/wiki/talks/2021/26-mrYfZVsjXFs.md) — Boris Cherkasky
- [When the Firefighters Come Knocking](/wiki/talks/2021/31-WIOZDQY71AY.md) — Barak Luzon & Ariel Pisetzky
- [How to REVERSE a Giant Arch Decision](/wiki/talks/2021/35-0q74ehl0AXI.md) — Pavel Brodsky
- [Finding that Needle in the Haystack - Git Bisect/ Leah Vogel](/wiki/talks/2021/44--vvkDmEc2wY.md)
- [Write Thousands of Tests and Catch Bugs Earlier with Property-Based Testing](/wiki/talks/2021/52-ahGLUdW3cqk.md) — Shai Geva
- [How I Used "Cyber" to Beat my Little Brother](/wiki/talks/2021/54-abyNOiFsKro.md) — Akiva Schiff Blass
- [Cracking Into Black Boxes - Unattainable Integrations](/wiki/talks/2021/55-p9QDGERkyyo.md) — Lilach Ritter

### 2020

- [The Art of Performance - A Panel Discussion](/wiki/talks/2020/02-JWknJNtOnVU.md) — Tamar Rucham, Adam Lev Libfeld & Guy Kobrinsky

### 2019

- [Nothing Good Ever Happens After 2am](/wiki/talks/2019/33-vueK_1Gm93c.md) — Daniel Korn
- [Clarizen adventures with the wild GC in the holiday season](/wiki/talks/2019/34-bOs9jr2dlrY.md) — Tamir Dresher
- [Massive Scale Anomaly Detection Framework](/wiki/talks/2019/43-YxRNT_8yeFc.md) — Uri Silberstein & Guy Gerson
- [Sboblegate - how the famous Internet Guru Forced me to roll back the Change...](/wiki/talks/2019/49-icM133fkYZ4.md) — Tzvika Barenholz
- [A glimpse into a Data Scientist’s work - implementing algorithms from research papers](/wiki/talks/2019/60-MuETn0bBUZs.md) — Noa Raindel
- [Health KPIs of AI/ML models in production](/wiki/talks/2019/61-kMI5TXJ-AwQ.md) — Ofer Razon
- [Anomaly Detection: The Bad Boy of Data Science](/wiki/talks/2019/73-FOoLZwN-wMQ.md) — Bar Vinograd
- [Debugging (with) your mind](/wiki/talks/2019/75-JG37q97YDWM.md) — Gilad Ben Yossef

### 2018

- [The magic of distributed systems: when it all breaks and why](/wiki/talks/2018/03-iLZo2G_3C_Q.md) — Holden Karau
- [Same same, but different: Lessons learned from building the same feature twice a 1Y/ Shachar Brenner](/wiki/talks/2018/06-WgbX7vWCOPA.md)
- [Monitoria - A Monitoring Democracy](/wiki/talks/2018/32-R03hGovUvpw.md) — Yaron Idan
- [The Hall of shame](/wiki/talks/2018/40-UfvrBBLLmUQ.md) — Sohar Sacks & Ido Viron

### 2017

- [The Performance Investigator's Field Guide](/wiki/talks/2017/20-NgSxx-JO5Xo.md) — Sasha Goldshtein
- [Chaos Drills FTW - Introducing GomJabbar](/wiki/talks/2017/28-Jecwwd_xoiI.md) — Eran Harel
- [Detection of malicious footprints in large scale DNS traffic](/wiki/talks/2017/37-Ni0o7uhpTfQ.md) — Ada Sharoni
- [To err is human: Introduction to modern safety thinking](/wiki/talks/2017/42-vhYiL9xxwuE.md) — Avishai Ish Shalom
- [Baptism By Fire - why production issues make you a better developer](/wiki/talks/2017/46-kELjS_che_M.md) — Adi Belan
- [The Hall of Shame](/wiki/talks/2017/60-wC_GIP_C4fc.md)

### 2016

- [The Next Linux Superpower: eBPF Primer](/wiki/talks/2016/06-2_ueSCacllY.md) — Sasha Goldshtein
- [A Brand new Immune System for a Brand New Google Product](/wiki/talks/2016/19-R9CfZlbkd2g.md) — Itay Maman
- ["Operations" - you keep using that word, but I don’t think it means ...](/wiki/talks/2016/23-PfCeK6bxmoA.md) — Avishai Ish-Shalom
- [10 Real problems and solutions for your Build & Deploy process](/wiki/talks/2016/24-H5Yo5a8SG6g.md) — Ariel M. Moskovich
- [DevOps paradigm in R&D day-to-day](/wiki/talks/2016/25-nEu8zAIqTRQ.md) — Adi Shacham-Shavit
- [Measuring and monitoring client side performance](/wiki/talks/2016/38-EA-Cd0ZHt6M.md) — Nir Nahum
- [From Quality Assurance to Quality Enablement](/wiki/talks/2016/43-pRBrQW_Slo8.md) — Amit Roseberger
- [Ja-WAT?](/wiki/talks/2016/46-R_M7IgtwRO4.md) — ALLON MUREINIK
- [Flush your head! - an HTTP performance optimization tool](/wiki/talks/2016/50-f2u0w0n64Z8.md) — YONATAN MEVORACH
- [From 400 bugs to 0 in 2 weeks - What we found below the "Static Analysis hood" ...](/wiki/talks/2016/55-lsM346P9-K8.md) — Yonatan Maman
- [Anomaly detection in big data sets](/wiki/talks/2016/57-dedGFA5WGNE.md) — David Gruzman

### 2015

- [The Hall of Shame](/wiki/talks/2015/07-Cu6YrySKX9U.md) — Multiple speakers
- [Power Trip with a Power Drill - Monitoring distributed systems with Riemann](/wiki/talks/2015/17-3yVEeIyTHHE.md) — Itai Frenkel
- [Ignites, JVM Garbage Collection logs, you do not want to ignore them](/wiki/talks/2015/39-ATj3lCpjrU8.md) — Haim Yadid

### 2014

- [Open Source in Israel - Celestial](/wiki/talks/2014/17-h02GppHlZQg.md) — Ronen Narkis
- [Open Source in Israel - Ground Control](/wiki/talks/2014/19-02c0z_ErW1E.md) — Dotan Nachum
- [Open Source in Israel - Codein](/wiki/talks/2014/21-4I4O4n0jOg8.md) — Ohad Shai
- [The Hall of Shame](/wiki/talks/2014/52-JgEXPmkL5pg.md)
