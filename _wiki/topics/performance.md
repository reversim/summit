# Performance

Low-level optimization, memory management, latency reduction, and profiling.

98 talks, 2013–2026.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

Performance optimization at Reversim Summit spans a wide spectrum, from low-level memory management and hardware co-design to high-scale caching strategies and client-side web acceleration. Across multiple editions, speakers emphasize that performance should be treated as a primary architectural requirement rather than an afterthought. Common themes include leveraging mechanical sympathy, utilizing profiling tools, understanding the nuances of garbage collection and memory layouts, and identifying actual user pain points rather than optimizing minor local metrics prematurely.

## Start here

- [The Performance Investigator's Field Guide](/wiki/talks/2017/20-NgSxx-JO5Xo.md) — Sasha Goldshtein (2017)
- [Googlies! Grubbers! Lollies! How cricket helped us improve our throughput by 200%](/wiki/talks/2019/04-aejjRzjGYOE.md) — Ethan Pransky (2019)
- [Beyond Big O: real world performance explained](/wiki/talks/2024/36-MVkIplMDDSk.md) — Avishai Ish Shalom (2024)

## How it changed over the years

In the early years (2013-2016), talks heavily focused on foundational client-side and mobile constraints, such as browser caching, DOM layouts, mobile radio battery states, and early cross-platform runtimes like React Native. By 2017-2020, the focus broadened to distributed backend optimization, in-memory grids, key-value store internals, garbage collection tuning, and hardware-level profiling methods. In the 2021-2026 era, discussions increasingly centered around optimizing modern workloads such as large language models, GPU acceleration, eBPF kernel tracing, and specialized data structures for resource-constrained environments.

## Themes

### Caching & Storage Strategies

Explores how to implement effective caching layers, key-value stores, and data structures while avoiding synchronization traps and cache stampedes.

- [I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) — Dimitri Krassovski & Eugene Olshenbaum (2013)
- [Searching Billions of Documents with Redis](/wiki/talks/2017/29-tgDpQUiykjg.md) — Dvir Volk (2017)
- [The cache that broke the camel's back](/wiki/talks/2022/12-MKnc31NWIOs.md) — Rami Stern (2022)
- [Behind the doors of key-value stores](/wiki/talks/2022/13-PuyuDvWhH4E.md) — Eran Gilad (2022)
- [Optimizing the Deployment of LLMs for Cost Efficiency](/wiki/talks/2025/09-BgJsdS9bLTg.md) — Michael Levinger (2025)
- [4+3 Strategies to Boost Your Caches](/wiki/talks/2026/53-M_26pMqU7vY.md) — Yonatan Zusman (2026)

### Memory Management & Garbage Collection

Examines how memory allocation, stack versus heap usage, weak references, and garbage collection pauses affect runtime performance.

- [Android App to the challenge](/wiki/talks/2013/12-f-C9BJtkfbU.md) — Udi Cohen (2013)
- [Ignites, JVM Garbage Collection logs, you do not want to ignore them](/wiki/talks/2015/39-ATj3lCpjrU8.md) — Haim Yadid (2015)
- [Clarizen adventures with the wild GC in the holiday season](/wiki/talks/2019/34-bOs9jr2dlrY.md) — Tamir Dresher (2019)
- [“Show Me the Garbage!”, Understanding Garbage Collection](/wiki/talks/2019/52--nGvI8NFrS8.md) — Haim Yadid (2019)
- [Strength in weakness: JavaScript memory management and weak references](/wiki/talks/2021/06-XwV9H3_m4lY.md) — Dan Shappir (2021)
- [Don’t Forget about Memory Management](/wiki/talks/2021/23-HQiCPwfBWwQ.md) — Shachar Langbeheim (2021)
- [RAM is your friend - implement FIFO wisely](/wiki/talks/2024/32-Gd3NJef7aS0.md) — Ron Klein (2024)

### Client-Side & Web Performance

Focuses on reducing latency, managing JavaScript bundle sizes, optimizing DOM rendering, and improving user-centric metrics.

- [Ember.js for Large Scale Applications](/wiki/talks/2013/05-0R8omuCREMw.md) — Oren Rubin (2013)
- [Building Network and Battery Efficient Apps](/wiki/talks/2013/16-EHgtBq2zz4Q.md) — Ran Nachmani (2013)
- [Latency & Client Side Performance](/wiki/talks/2014/55-pBRK578RVeM.md) — Gilly Barr (2014)
- [ignites, HTTP2 in 5 Minutes](/wiki/talks/2015/09-fJ0C4zN5uOQ.md) — Ben Maraney (2015)
- [How to Create a Native-Like experience in the Mobile Web](/wiki/talks/2015/33-aFL33q2U7eM.md) — Amit Zur (2015)
- [Measuring and monitoring client side performance](/wiki/talks/2016/38-EA-Cd0ZHt6M.md) — Nir Nahum (2016)
- [Flush your head! - an HTTP performance optimization tool](/wiki/talks/2016/50-f2u0w0n64Z8.md) — Yonatan Mevorach (2016)
- [DevTools and Headless Chrome - The Automation Power-Couple](/wiki/talks/2017/47-vLvhilFjGq0.md) — Yonatan Mevorach (2017)
- [My Website is Slow, Now What?](/wiki/talks/2019/30-PF2Hj2zPveM.md) — Dan Shappir (2019)
- [Bundling at scale: How Javascript bundling works at Facebook](/wiki/talks/2019/44-OvHsP5bUmMY.md) — Noam Elboim (2019)
- [The Unique Challenges of Data-rich UI Applications](/wiki/talks/2022/06-r2Sdvo4E3Do.md) — Hava Babay-Adi (2022)
- [ZTML - Extreme inline text compression for HTML/JS](/wiki/talks/2022/17-7rz_MfAIJnY.md) — Eyal Gruss (2022)
- [Winning the Performance Race](/wiki/talks/2024/17-SKyHuxl92ZQ.md) — Gil Eckstein (2024)
- [Why you should never use Local Storage](/wiki/talks/2024/52-uzNambAk9DU.md) — Ron Hagafny (2024)
- [Building CSS Features your Browser Doesn’t Have Yet](/wiki/talks/2025/08-9uon3gU7JrE.md) — Shay Davidson (2025)
- [Server-Side Apps: The Real Alternative to React](/wiki/talks/2026/06-Nf4cE_Zns3o.md) — Gil Tayar (2026)

### Hardware, Kernel, & Low-Level Optimization

Discusses hardware-software co-design, GPU acceleration, eBPF tracing, and processor-level performance analysis methods.

- [A Hypervisor, a container and a zeroVm were sitting in a restaurant](/wiki/talks/2014/51-DtspTq7yFPk.md) — Dor Laor (2014)
- [Hardware Transactional Memory - Why You Should Care](/wiki/talks/2016/44-gRUXJRTvjqM.md) — Uri Shamay (2016)
- [How TMA* Addresses Performance Analysis Challenges through the IceLake Processor](/wiki/talks/2019/51-NabAgEgopLs.md) — Ahmad Yasin (2019)
- [What If I Told You, You're Only Using Half of Your Chip](/wiki/talks/2021/07-EX-cYcThGK4.md) — Barak Yoresh (2021)
- [Hardware/software co-design - what does it mean from the software perspective?](/wiki/talks/2022/24-gPBwtckdHL4.md) — Anat Heilper (2022)
- [Glueing bits by hand: Building an Apple 2 clone on FPGA from scratch](/wiki/talks/2022/55-_ajfVpwXdTA.md) — Shachar Shemesh (2022)
- [Bragging with math at parties: Visualizing your music with shaders and math/ Sagie Levy Genadi Iosad](/wiki/talks/2024/27-yxdIw6-PaK4.md) (2024)
- [How Kernel Programming Escaped the Kernel](/wiki/talks/2025/06-3szsVuuMrFw.md) — Ori Shussman (2025)
- [From a Minute to a Second: Hardcore Engineering Behind Making Video Generation Fast](/wiki/talks/2026/07-ClYXL_LYAGg.md) — Barak Yoresh (2026)

## Different views

- Some speakers argue that server-side caching and middleware layers mask architectural flaws and introduce update complexities, whereas others emphasize that aggressive caching and eager loading are essential for surviving extreme scale. [2013: I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) [2022: The cache that broke the camel's back](/wiki/talks/2022/12-MKnc31NWIOs.md) [2026: 4+3 Strategies to Boost Your Caches](/wiki/talks/2026/53-M_26pMqU7vY.md)
- Certain talks advocate for client-side SPAs and advanced frontend bundling algorithms, while alternative viewpoints argue for returning to server-side applications with minimal JavaScript to solve performance and maintenance issues. [2019: Bundling at scale: How Javascript bundling works at Facebook](/wiki/talks/2019/44-OvHsP5bUmMY.md) [2026: Server-Side Apps: The Real Alternative to React](/wiki/talks/2026/06-Nf4cE_Zns3o.md)

## Related topics

[Architecture](/wiki/topics/architecture.md), [Scalability](/wiki/topics/scalability.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Databases](/wiki/topics/databases.md), [Infrastructure](/wiki/topics/infrastructure.md)

## All talks

### 2026

- [Server-Side Apps: The Real Alternative to React](/wiki/talks/2026/06-Nf4cE_Zns3o.md) — Gil Tayar
- [From a Minute to a Second: Hardcore Engineering Behind Making Video Generation Fast](/wiki/talks/2026/07-ClYXL_LYAGg.md) — Barak Yoresh
- [Reward Hacking: Fusing the Cultures of AI and Security Research](/wiki/talks/2026/20-1rhdjDeKa-A.md) — Dan Padnos & Elad Meged
- [Hear No Evil: When AI Guardrails Can't Hear the Threat](/wiki/talks/2026/45-HCpVF6w9BzI.md) — Tsofit Zazon
- [4+3 Strategies to Boost Your Caches](/wiki/talks/2026/53-M_26pMqU7vY.md) — Yonatan Zusman

### 2025

- [How Kernel Programming Escaped the Kernel](/wiki/talks/2025/06-3szsVuuMrFw.md) — Ori Shussman
- [Building CSS Features your Browser Doesn’t Have Yet](/wiki/talks/2025/08-9uon3gU7JrE.md) — Shay Davidson
- [Optimizing the Deployment of LLMs for Cost Efficiency](/wiki/talks/2025/09-BgJsdS9bLTg.md) — Michael Levinger
- [Beyond Doctor GPT: Fine-Tuning Open-Source LLMs for Real-World Clinical Data Research](/wiki/talks/2025/14-DyS09rcCGls.md) — Talia Tron
- [Seven Process Optimization Techniques That Just Work](/wiki/talks/2025/22-_Qgn3qRX6Hw.md) — Uri Lifshitz
- [The Illusion of Success: Rethinking Frontend Monitoring](/wiki/talks/2025/24-bKfjnMmcQzU.md) — Boris Litvinsky

### 2024

- [Tips for Building Multi-Architecture Containers](/wiki/talks/2024/15-QjYo8eJj0tg.md) — Nati Cohen
- [Winning the Performance Race](/wiki/talks/2024/17-SKyHuxl92ZQ.md) — Gil Eckstein
- [Throttling your service: the good, the bad and the ugly](/wiki/talks/2024/24-teloyUxPAyc.md) — Yonatan Zusman
- [Bragging with math at parties: Visualizing your music with shaders and math/ Sagie Levy Genadi Iosad](/wiki/talks/2024/27-yxdIw6-PaK4.md)
- [RAM is your friend - implement FIFO wisely](/wiki/talks/2024/32-Gd3NJef7aS0.md) — Ron Klein
- [Beyond Big O: real world performance explained](/wiki/talks/2024/36-MVkIplMDDSk.md) — Avishai Ish Shalom
- [How to generate text without generation?](/wiki/talks/2024/38-OB6cih-UDI8.md) — Nitzan Cohen
- [Decoding the DNA of Innovation: The Dynamic Landscape of C++ Standardization](/wiki/talks/2024/49-mydvwR4IRVE.md) — Inbal Levi
- [DRYing up your CI/CD with Git Rebase](/wiki/talks/2024/51-tanetBVMefc.md) — Erik Zaadi
- [Why you should never use Local Storage](/wiki/talks/2024/52-uzNambAk9DU.md) — Ron Hagafny

### 2022

- [Living in Perfect Harmony - Where Music and Machine Learning Meet](/wiki/talks/2022/05-Iv6ifIAQX7M.md) — Yama Anin Aminof
- [The Unique Challenges of Data-rich UI Applications](/wiki/talks/2022/06-r2Sdvo4E3Do.md) — Hava Babay-Adi
- [My Browser can be a Musical Instrument?](/wiki/talks/2022/08-BzkV-9pvpaA.md) — Marik Shnitman
- [Winning with SEO on Facebook and Instagram](/wiki/talks/2022/09-Z2Zf7H316Kw.md) — Noam Elboim
- [The cache that broke the camel's back](/wiki/talks/2022/12-MKnc31NWIOs.md) — Rami Stern
- [Behind the doors of key-value stores](/wiki/talks/2022/13-PuyuDvWhH4E.md) — Eran Gilad
- [ZTML - Extreme inline text compression for HTML/JS](/wiki/talks/2022/17-7rz_MfAIJnY.md) — Eyal Gruss
- [Hardware/software co-design - what does it mean from the software perspective?](/wiki/talks/2022/24-gPBwtckdHL4.md) — Anat Heilper
- [How I became the world's first Quantum DevOps engineer](/wiki/talks/2022/25-D15eKbqqmDc.md) — Shahak Lahav
- ['kushkubayes': The easy way to stay focused during meetings](/wiki/talks/2022/39-ckQ4VBDH4IU.md) — Bracha Elitzur
- [Glueing bits by hand: Building an Apple 2 clone on FPGA from scratch](/wiki/talks/2022/55-_ajfVpwXdTA.md) — Shachar Shemesh

### 2021

- [Web is a Great IDEa! - Salto's Story of Developing a Web Based IDE](/wiki/talks/2021/04-zcKnUhlyC2s.md) — Noam Hammer
- [Strength in weakness: JavaScript memory management and weak references](/wiki/talks/2021/06-XwV9H3_m4lY.md) — Dan Shappir
- [What If I Told You, You're Only Using Half of Your Chip](/wiki/talks/2021/07-EX-cYcThGK4.md) — Barak Yoresh
- [Let's Build a Load Balancer](/wiki/talks/2021/12-Fi-jIiI6IM0.md) — Amir Hadadi
- [Understanding Java’s Debugging Internals](/wiki/talks/2021/14-0EgZrL7hxSM.md) — Liran Haimovitch
- [Don’t Forget about Memory Management](/wiki/talks/2021/23-HQiCPwfBWwQ.md) — Shachar Langbeheim
- [Neurosurgery for Neural Networks - How we Cut a Language Model in Half ...](/wiki/talks/2021/32-SdSqQMwgw_4.md) — Tomer Asida
- [Reverse Engineering: an Insider Story](/wiki/talks/2021/41-nf63PkCeUjA.md) — Dotan Nahum
- [Using Data Visualization to Fight COVID-19](/wiki/talks/2021/57-9K4ZulR_7Ew.md) — Gil Fink

### 2020

- [Welcome Session - Day 1 and Introduction - Invincibility & Excellence Tracks](/wiki/talks/2020/01-1VbkG9CaoU8.md)
- [The Art of Performance - A Panel Discussion](/wiki/talks/2020/02-JWknJNtOnVU.md) — Tamar Rucham, Adam Lev Libfeld & Guy Kobrinsky
- [Deno + Node.js: State of the Union](/wiki/talks/2020/07-GAQls8vM95I.md) — Benjamin Gruenbaum
- [QnA: Keep your Logic Close and Your Data Closer - How to Share data Between Services](/wiki/talks/2020/17-NmvK4pHUuaw.md)

### 2019

- [Googlies! Grubbers! Lollies! How cricket helped us improve our throughput by 200%](/wiki/talks/2019/04-aejjRzjGYOE.md) — Ethan Pransky
- [From Clever code to Better code](/wiki/talks/2019/22-IHmgcO4Gaw0.md) — Dror Helper
- [My Website is Slow, Now What?](/wiki/talks/2019/30-PF2Hj2zPveM.md) — Dan Shappir
- [Clarizen adventures with the wild GC in the holiday season](/wiki/talks/2019/34-bOs9jr2dlrY.md) — Tamir Dresher
- [Bundling at scale: How Javascript bundling works at Facebook](/wiki/talks/2019/44-OvHsP5bUmMY.md) — Noam Elboim
- [Ensuring 100% uptime in the cloud of failing GPUs](/wiki/talks/2019/50-ap5QD9yeqss.md) — Jonatan Bien
- [How TMA* Addresses Performance Analysis Challenges through the IceLake Processor](/wiki/talks/2019/51-NabAgEgopLs.md) — Ahmad Yasin
- [“Show Me the Garbage!”, Understanding Garbage Collection](/wiki/talks/2019/52--nGvI8NFrS8.md) — Haim Yadid
- [Your career choices as an optimization problem](/wiki/talks/2019/59-dTBV3kCxklA.md) — Gil Hoffer
- [React Native - Under The Bridge](/wiki/talks/2019/76-2eZ4G-loZkY.md) — Chen Feldman

### 2018

- [How I built the fastest graph database on earth](/wiki/talks/2018/21-cAiK8GZdz3s.md) — Roi Lipman
- [Sequence Alignment for Ride Sharing](/wiki/talks/2018/24-rZSdHKyp55M.md) — Dalya Gartzman
- [Evolution 3.0 : solve your everyday problems with genetic algorithm](/wiki/talks/2018/30-hNYvEYA5Zx4.md) — Mey Maayan Akiva
- [How I Built Klarna's Experimentation System, and a LISP](/wiki/talks/2018/35-DtsaKDSbVoc.md) — Dotan Nahum

### 2017

- [Build a High-Performance Microservices Architecture with NATS.io & Golang](/wiki/talks/2017/04-kvc6fE9yPr8.md) — Uri Shamay
- [Redis Modules and The Joy of specificity](/wiki/talks/2017/06-_EUMawqEfyc.md) — Adam Lev Libfeld
- [The Performance Investigator's Field Guide](/wiki/talks/2017/20-NgSxx-JO5Xo.md) — Sasha Goldshtein
- [Searching Billions of Documents with Redis](/wiki/talks/2017/29-tgDpQUiykjg.md) — Dvir Volk
- [Swarm Intelligence and Emergent Behavior](/wiki/talks/2017/30-RATSlFznPwI.md) — Eyal Gruss
- [It ain't necessarily so!](/wiki/talks/2017/44-TW3X7i4-QYM.md) — Victor Bronstein
- [DevTools and Headless Chrome - The Automation Power-Couple](/wiki/talks/2017/47-vLvhilFjGq0.md) — Yonatan Mevorach
- [Cheat, Scale, Win](/wiki/talks/2017/59-NSNmwETCCh0.md) — Adam Lev Libfeld

### 2016

- [Performance Limitations of React Native and How to Overcome Them](/wiki/talks/2016/05-VOBHQCQ9Xs4.md) — Tal Kol
- [The Next Linux Superpower: eBPF Primer](/wiki/talks/2016/06-2_ueSCacllY.md) — Sasha Goldshtein
- [How to make a Lisp interpreter in 56 languages](/wiki/talks/2016/17-VzI0CIqT6s8.md) — Dov Murik
- [Cloud Patterns](/wiki/talks/2016/29-fQjshljdEdA.md) — Tamir Dresher
- [Measuring and monitoring client side performance](/wiki/talks/2016/38-EA-Cd0ZHt6M.md) — Nir Nahum
- [Hardware Transactional Memory - Why You Should Care](/wiki/talks/2016/44-gRUXJRTvjqM.md) — Uri Shamay
- [Flush your head! - an HTTP performance optimization tool](/wiki/talks/2016/50-f2u0w0n64Z8.md) — Yonatan Mevorach

### 2015

- [Storm in under a second](/wiki/talks/2015/06-zcqcZ_0d5Lk.md) — Reem Bensimhon
- [ignites, HTTP2 in 5 Minutes](/wiki/talks/2015/09-fJ0C4zN5uOQ.md) — Ben Maraney
- [open source, gobench :: ApacheBench (ab) on steroids](/wiki/talks/2015/15-QJ7NBPU-RuA.md) — Uri Shamay
- [Same Problems, Different Actors- Symmetry in the Content Discovery Marketplace](/wiki/talks/2015/21-EgB5OTfF9Do.md) — Ronny Lempel
- [Should you move from Objective-C to Swift](/wiki/talks/2015/24-GZzmFGFGVoo.md) — Yoni Tsafir
- [Isomorphic Javascript - The Next Big Thing in Web Development](/wiki/talks/2015/27-XGo-GjbaL9U.md) — Elad Levy
- [How to Create a Native-Like experience in the Mobile Web](/wiki/talks/2015/33-aFL33q2U7eM.md) — Amit Zur
- [Ignites, JVM Garbage Collection logs, you do not want to ignore them](/wiki/talks/2015/39-ATj3lCpjrU8.md) — Haim Yadid
- [Ignites, Loop into the Javascript Event Loop](/wiki/talks/2015/40-uWg8Vuz_k94.md) — Yonatan Mevorach

### 2014

- [Ignites - How to Increase Your Brain's Cache Hits?](/wiki/talks/2014/04-vAltVK7aMEw.md) — Yaron Wittenstein
- [Taboola's experience with Apache Spark](/wiki/talks/2014/08-vtNecC94nb8.md) — Tal Sliwowicz
- [PostgreSQL + JSON -- the best of both worlds](/wiki/talks/2014/14-WUhM13j2aCk.md) — Hadar Davidovich
- [Open Source in Israel - Sneakers](/wiki/talks/2014/20-9JNPixvF_T8.md) — Dotan Nahum
- [Functional programming in Javascript](/wiki/talks/2014/41-bU_apDqC5fM.md) — Yoav Rubin
- [Evolutionary & Genetic Algorithms](/wiki/talks/2014/42-qNY7QNJEM6U.md) — Tzofia Shiftan
- [Concurrency and Multi-Threading Demystified](/wiki/talks/2014/46-haJp9GxLzOE.md) — Haim Yadid
- [10 Reasons to be excited about Go](/wiki/talks/2014/50-qvbBSpjbf7o.md) — Dvir Volk
- [A Hypervisor, a container and a zeroVm were sitting in a restaurant](/wiki/talks/2014/51-DtspTq7yFPk.md) — Dor Laor
- [Latency & Client Side Performance](/wiki/talks/2014/55-pBRK578RVeM.md) — Gilly Barr

### 2013

- [I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) — Dimitri Krassovski & Eugene Olshenbaum
- [Ember.js for Large Scale Applications](/wiki/talks/2013/05-0R8omuCREMw.md) — Oren Rubin
- [Android App to the challenge](/wiki/talks/2013/12-f-C9BJtkfbU.md) — Udi Cohen
- [Building Network and Battery Efficient Apps](/wiki/talks/2013/16-EHgtBq2zz4Q.md) — Ran Nachmani
- [To provide & serve...content](/wiki/talks/2013/31-wle8Qghlzu0.md) — Royi Benyossef
