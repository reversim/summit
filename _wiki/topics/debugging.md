# Debugging

Troubleshooting, monitoring, observability, logging, and production incident response.

77 talks, 2014–2026.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community views debugging, troubleshooting, and incident response not merely as technical chores, but as cognitive and cultural challenges that demand structured methodologies and psychological safety. Across numerous talks, engineers emphasize that system failures are inevitable in complex distributed architectures, shifting the primary goal from impossible perfection to rapid detection, graceful degradation, and robust observability. Key lessons include abandoning unverified assumptions, prioritizing percentiles and behavioral signals over misleading averages, and building blame-free cultures that treat production crises as vital learning opportunities.

## Start here

- [The Performance Investigator's Field Guide](/wiki/talks/2017/20-NgSxx-JO5Xo.md) — Sasha Goldshtein (2017)
- [Goodbye Logs, Hello Distributed Tracing!](/wiki/talks/2021/25-tLc0OGrNRbI.md) — Ilai Fallach (2021)
- [A Brief History of Observability](/wiki/talks/2022/15-uzy3exRq-v4.md) — Assaf Dayan (2022)

## How it changed over the years

Discussions on debugging and observability evolved from manual log inspection and primitive print statements in 2014 toward sophisticated distributed tracing, eBPF kernel tracing, and automated anomaly detection by the mid-2010s and 2020s. Recent talks from 2025 and 2026 reflect a paradigm shift toward AI-driven autonomous operations, LLM-based on-call agents, and semantic code analysis using Abstract Syntax Trees.

## Themes

### Production Failures and Post-Mortems

Engineers share humorous and humbling disaster stories from production, analyzing the root causes of catastrophic outages and the importance of blameless post-mortems.

- [The Hall of Shame](/wiki/talks/2014/52-JgEXPmkL5pg.md) (2014)
- [The Hall of Shame](/wiki/talks/2015/07-Cu6YrySKX9U.md) — Multiple speakers (2015)
- [The Hall of Shame](/wiki/talks/2017/60-wC_GIP_C4fc.md) (2017)
- [The Hall of shame](/wiki/talks/2018/40-UfvrBBLLmUQ.md) — Sohar Sacks & Ido Viron (2018)
- [Nothing Good Ever Happens After 2am](/wiki/talks/2019/33-vueK_1Gm93c.md) — Daniel Korn (2019)
- [Getting to Love Incidents](/wiki/talks/2022/40-pb-8jChZAsE.md) — Oleg Chernoguz (2022)
- [Antifragile Teams - how to build teams that gain from disorder and randomness](/wiki/talks/2022/41-CKQ5hIUVano.md) — Guy Grinapell (2022)

### Observability and Monitoring

Explores the transition from basic logs to comprehensive metrics, distributed tracing, eBPF profiling, and advanced frontend and backend monitoring tools.

- [Open Source in Israel - Ground Control](/wiki/talks/2014/19-02c0z_ErW1E.md) — Dotan Nahum (2014)
- [Power Trip with a Power Drill - Monitoring distributed systems with Riemann](/wiki/talks/2015/17-3yVEeIyTHHE.md) — Itai Frenkel (2015)
- [Ignites, JVM Garbage Collection logs, you do not want to ignore them](/wiki/talks/2015/39-ATj3lCpjrU8.md) — Haim Yadid (2015)
- [The Next Linux Superpower: eBPF Primer](/wiki/talks/2016/06-2_ueSCacllY.md) — Sasha Goldshtein (2016)
- [Monitoria - A Monitoring Democracy](/wiki/talks/2018/32-R03hGovUvpw.md) — Yaron Idan (2018)
- [Goodbye Logs, Hello Distributed Tracing!](/wiki/talks/2021/25-tLc0OGrNRbI.md) — Ilai Fallach (2021)
- [A Brief History of Observability](/wiki/talks/2022/15-uzy3exRq-v4.md) — Assaf Dayan (2022)
- [Not Broken Yet: Observability Beyond the Obvious](/wiki/talks/2025/15-PpF3gOQoRiQ.md) — Oren Efraim (2025)
- [The Illusion of Success: Rethinking Frontend Monitoring](/wiki/talks/2025/24-bKfjnMmcQzU.md) — Boris Litvinsky (2025)
- [Standard Score for Trend Analysis](/wiki/talks/2025/37-rOiINwgpdYs.md) — Guy Louzon (2025)
- [Logs For The AI Era: Observability When Humans Are No Longer The Only Readers](/wiki/talks/2026/47-PZm6fHuELLM.md) — Melanie Shoresh (2026)

### Cognitive Biases and Mental Models

Examines how human psychology, cognitive biases, and mental models influence troubleshooting speed, incident response, and debugging efficiency.

- [To err is human: Introduction to modern safety thinking](/wiki/talks/2017/42-vhYiL9xxwuE.md) — Avishai Ish Shalom (2017)
- [Debugging (with) your mind](/wiki/talks/2019/75-JG37q97YDWM.md) — Gilad Ben Yossef (2019)
- [The (ir)rational Incident Response: How Psychological Biases Affects Incident...](/wiki/talks/2021/26-mrYfZVsjXFs.md) — Boris Cherkasky (2021)
- [Duck Debugging Deadlocked Humans: A Practical Guide to Getting Unstuck](/wiki/talks/2026/39-1FQfxnMO5ZU.md) — Lea Cohen Tannoudji (2026)

### Resilience, Throttling, and Chaos Engineering

Focuses on proactive methods like chaos engineering, failure injection drills, proper timeout and retry management, and automated traffic throttling to prevent cascading failures.

- [Chaos Drills FTW - Introducing GomJabbar](/wiki/talks/2017/28-Jecwwd_xoiI.md) — Eran Harel (2017)
- [Chaos Engineering and How to Manage Data Stages in Large-Scale Complex Data Flow](/wiki/talks/2024/18-TMoIEX_0DiI.md) — Einat Orr (2024)
- [Throttling your service: the good, the bad and the ugly](/wiki/talks/2024/24-teloyUxPAyc.md) — Yonatan Zusman (2024)
- [Timeouts, Retries and the Devil](/wiki/talks/2025/44-wGf2Y6wkESw.md) — Alon Nativ (2025)
- [Paranoia Driven Development: Learning from Production Incidents](/wiki/talks/2026/03-ahYEwdChTIw.md) — Karina Nosenko (2026)

### AI and Autonomous Operations

Investigates how large language models, autonomous agents, and structured service graphs are transforming incident response, debugging, and system evaluation.

- [Evaluating Your AI Agent: How Do You Properly Measure Performance?](/wiki/talks/2025/27-YIHAw85KVTA.md) — Linoy Cohen (2025)
- [Stop Lying to Your Agent! Build a Service Graph It Can Trust](/wiki/talks/2026/05-Iil6igIJ6XE.md) — Alon Nativ (2026)
- [Rubber Ducking for LLMs](/wiki/talks/2026/11-Vj_AInrVjlQ.md) — Moran Weber (2026)
- [Who Wants to Be an AI Practitioner? The Million-Token Gameshow](/wiki/talks/2026/23-mmAnZl2ObUY.md) — Rotem Pinchover (2026)
- [Sleep Tight, the Agent’s On-Call: Autonomous Ops in the Real World](/wiki/talks/2026/36-BXPnRPw_VGs.md) — Shira Navot (2026)

## Different views

- Some talks argue that logs and traditional debugging tools are sufficient for diagnosing issues, whereas others contend that modern distributed systems require moving entirely to distributed tracing and metric-driven observability. [2021: Goodbye Logs, Hello Distributed Tracing!](/wiki/talks/2021/25-tLc0OGrNRbI.md) [2022: A Brief History of Observability](/wiki/talks/2022/15-uzy3exRq-v4.md)

## Related topics

[DevOps](/wiki/topics/devops.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Scalability](/wiki/topics/scalability.md), [Cloud Computing](/wiki/topics/cloud.md), [AI and LLMs](/wiki/topics/generative-ai.md)

## All talks

### 2026

- [Paranoia Driven Development: Learning from Production Incidents](/wiki/talks/2026/03-ahYEwdChTIw.md) — Karina Nosenko
- [Stop Lying to Your Agent! Build a Service Graph It Can Trust](/wiki/talks/2026/05-Iil6igIJ6XE.md) — Alon Nativ
- [Rubber Ducking for LLMs](/wiki/talks/2026/11-Vj_AInrVjlQ.md) — Moran Weber
- [Who's Running Something on Our Servers at 3 AM?](/wiki/talks/2026/19-TwriK47qEIg.md) — Yoni Lindenfeld
- [Who Wants to Be an AI Practitioner? The Million-Token Gameshow](/wiki/talks/2026/23-mmAnZl2ObUY.md) — Rotem Pinchover
- [Sleep Tight, the Agent’s On-Call: Autonomous Ops in the Real World](/wiki/talks/2026/36-BXPnRPw_VGs.md) — Shira Navot
- [Duck Debugging Deadlocked Humans: A Practical Guide to Getting Unstuck](/wiki/talks/2026/39-1FQfxnMO5ZU.md) — Lea Cohen Tannoudji
- [Logs For The AI Era: Observability When Humans Are No Longer The Only Readers](/wiki/talks/2026/47-PZm6fHuELLM.md) — Melanie Shoresh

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
- [10 Real problems and solutions for your Build & Deploy process](/wiki/talks/2016/24-H5Yo5a8SG6g.md) — Ariel Moskovich
- [DevOps paradigm in R&D day-to-day](/wiki/talks/2016/25-nEu8zAIqTRQ.md) — Adi Shacham-Shavit
- [Measuring and monitoring client side performance](/wiki/talks/2016/38-EA-Cd0ZHt6M.md) — Nir Nahum
- [From Quality Assurance to Quality Enablement](/wiki/talks/2016/43-pRBrQW_Slo8.md) — Amit Roseberger
- [Ja-WAT?](/wiki/talks/2016/46-R_M7IgtwRO4.md) — Allon Mureinik
- [Flush your head! - an HTTP performance optimization tool](/wiki/talks/2016/50-f2u0w0n64Z8.md) — Yonatan Mevorach
- [From 400 bugs to 0 in 2 weeks - What we found below the "Static Analysis hood" ...](/wiki/talks/2016/55-lsM346P9-K8.md) — Yonatan Maman
- [Anomaly detection in big data sets](/wiki/talks/2016/57-dedGFA5WGNE.md) — David Gruzman

### 2015

- [The Hall of Shame](/wiki/talks/2015/07-Cu6YrySKX9U.md) — Multiple speakers
- [Power Trip with a Power Drill - Monitoring distributed systems with Riemann](/wiki/talks/2015/17-3yVEeIyTHHE.md) — Itai Frenkel
- [Ignites, JVM Garbage Collection logs, you do not want to ignore them](/wiki/talks/2015/39-ATj3lCpjrU8.md) — Haim Yadid

### 2014

- [Open Source in Israel - Celestial](/wiki/talks/2014/17-h02GppHlZQg.md) — Ronen Narkis
- [Open Source in Israel - Ground Control](/wiki/talks/2014/19-02c0z_ErW1E.md) — Dotan Nahum
- [Open Source in Israel - Codein](/wiki/talks/2014/21-4I4O4n0jOg8.md) — Ohad Shai
- [The Hall of Shame](/wiki/talks/2014/52-JgEXPmkL5pg.md)
