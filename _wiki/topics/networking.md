# Networking

TCP/IP, DNS, web protocols, CDNs, and edge computing infrastructure.

30 talks, 2013–2025.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community views networking and web protocols as foundational layers that directly impact application scale, security, and user experience. Across multiple talks, engineers emphasize that understanding network primitives—ranging from browser caching and HTTP/2 multiplexing to low-level packet tracing and zero-trust architectures—is vital for building reliable, responsive distributed systems.

## Start here

- [I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) — Dimitri Krassovski & Eugene Olshenbaum (2013)
- [ignites, HTTP2 in 5 Minutes](/wiki/talks/2015/09-fJ0C4zN5uOQ.md) — Ben Maraney (2015)
- [How Kernel Programming Escaped the Kernel](/wiki/talks/2025/06-3szsVuuMrFw.md) — Ori Shussman (2025)

## How it changed over the years

In 2013 and 2015, talks focused on foundational web optimization and scaling challenges, such as mobile radio battery efficiency, HTTP/2 adoption, and server-side caching vs. browser caching. By 2016 to 2021, the focus shifted toward advanced kernel-level observability via eBPF, zero-trust security for untrusted and IoT edge environments, and WebRTC streaming. In 2024 and 2025, discussions evolved to handle extreme traffic surges via automated load shedding and explored the emerging fragmented web driven by AI agents and protocols like MCP.

## Themes

### Web Performance and Caching

Techniques for accelerating web applications through efficient browser caching, content delivery networks, HTTP/2, and progressive HTML chunk streaming.

- [I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) — Dimitri Krassovski & Eugene Olshenbaum (2013)
- [ignites, HTTP2 in 5 Minutes](/wiki/talks/2015/09-fJ0C4zN5uOQ.md) — Ben Maraney (2015)
- [Flush your head! - an HTTP performance optimization tool](/wiki/talks/2016/50-f2u0w0n64Z8.md) — YONATAN MEVORACH (2016)

### Network Proxies and Testing Tools

Building and using lightweight proxies, load-testing tools, and performance monitors to simulate network latency, inspect traffic, and diagnose application issues.

- [Open Source in Israel - Go Proxy](/wiki/talks/2014/18-UEcs_Ih3qlI.md) — Elazar Leibovitch (2014)
- [open source, gobench :: ApacheBench (ab) on steroids](/wiki/talks/2015/15-QJ7NBPU-RuA.md) — Uri Shamay (2015)
- [How I Used "Cyber" to Beat my Little Brother](/wiki/talks/2021/54-abyNOiFsKro.md) — Akiva Schiff Blass (2021)

### Security and Zero Trust at the Edge

Securing resource-constrained IoT and edge environments using Zero Trust principles, dynamic short-lived certificates, and robust network segmentation.

- [Edge Security in Untrusted Environments](/wiki/talks/2021/28-ItmGvSG3juc.md) — Issac Goldstand (2021)
- [What the Premier League can teach us about Zero Trust Security](/wiki/talks/2022/33-YSC6mVUx25w.md) — Michal Davidson (2022)
- [How to Spy on Your Neighbors: Discover What You Can't See](/wiki/talks/2024/44-b2w26PUy3HA.md) — Noa Bratman Tomer Lev (2024)

### Kernel Tracing and Infrastructure Observability

Leveraging advanced Linux technologies like eBPF for high-performance event tracing, packet filtering, and deep server insights without recompiling code.

- [The Next Linux Superpower: eBPF Primer](/wiki/talks/2016/06-2_ueSCacllY.md) — Sasha Goldshtein (2016)
- [How Kernel Programming Escaped the Kernel](/wiki/talks/2025/06-3szsVuuMrFw.md) — Ori Shussman (2025)

### Resilience and Real-Time Communication

Architecting systems to handle high concurrency, WebRTC streaming, and extreme traffic spikes through automated throttling and graceful degradation.

- [Introduction to node.js](/wiki/talks/2013/19-hVyHwU1gfjg.md) — Ran Mizrahi (2013)
- [WebRTC for Live Video Streaming](/wiki/talks/2021/03-ym_U2Nm6qXM.md) — Evyatar Rosner (2021)
- [Throttling your service: the good, the bad and the ugly](/wiki/talks/2024/24-teloyUxPAyc.md) — Yonatan Zusman (2024)

## Different views

- Some talks advocate for client-side caching and browser controls as primary optimization layers, while others emphasize managing server-side proxies and batching pipelines to protect downstream databases. [2013: I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) [2015: Reactive by Example](/wiki/talks/2015/20-IPPoyxSwgC4.md)

## Related topics

[Infrastructure](/wiki/topics/infrastructure.md), [Cloud Computing](/wiki/topics/cloud.md), [Performance](/wiki/topics/performance.md), [Security](/wiki/topics/security.md), [Distributed Systems](/wiki/topics/distributed-systems.md)

## All talks

### 2025

- [How Kernel Programming Escaped the Kernel](/wiki/talks/2025/06-3szsVuuMrFw.md) — Ori Shussman
- [Prepare for the Fragmented Web Revolution](/wiki/talks/2025/52-hkd0NBNJsDY.md) — Liad Yosef & Ido Salomon

### 2024

- [Throttling your service: the good, the bad and the ugly](/wiki/talks/2024/24-teloyUxPAyc.md) — Yonatan Zusman
- [Playful Programming: Trolling Friends with Hilarious Code](/wiki/talks/2024/40-Rsbqb_zvZw8.md) — Eyal Trabelsi
- [How to Spy on Your Neighbors: Discover What You Can't See](/wiki/talks/2024/44-b2w26PUy3HA.md) — Noa Bratman Tomer Lev

### 2022

- [Jam session: Jamming the world for fun and profit (or just for fun)](/wiki/talks/2022/32-OHtIJ8rliZs.md) — Ran Bar-Zik
- [What the Premier League can teach us about Zero Trust Security](/wiki/talks/2022/33-YSC6mVUx25w.md) — Michal Davidson

### 2021

- [WebRTC for Live Video Streaming](/wiki/talks/2021/03-ym_U2Nm6qXM.md) — Evyatar Rosner
- [Edge Security in Untrusted Environments](/wiki/talks/2021/28-ItmGvSG3juc.md) — Issac Goldstand
- [Censor Everything! Save the Children!](/wiki/talks/2021/29-98u9t2CC-UQ.md) — Ran Bar Zik
- [How I Used "Cyber" to Beat my Little Brother](/wiki/talks/2021/54-abyNOiFsKro.md) — Akiva Schiff Blass

### 2020

- [Building a self-brand, for introverts as well](/wiki/talks/2020/13-qGtCI7sWPXM.md) — Iris Shoor

### 2019

- [Track all users! How to locate & track users and bypass all those nagging privacy...](/wiki/talks/2019/08-DQw64BdyOAQ.md) — Ran Bar Zik
- [Public Cloud vs Private Data Center deployments](/wiki/talks/2019/25-2LcRJd3Mq5E.md) — Benny Schnaider

### 2018

- [Developers' Communities: Building your Personal Brand and Creating Real Impact](/wiki/talks/2018/29-SklIgwU-umI.md) — Morad Stern
- [Don't Panic! (even if you get some really crazy data science project)](/wiki/talks/2018/56-qj8xl_itwkg.md) — Dana Averbuch

### 2017

- [The ultimate 5 min practical guide on how to casually chat with the people...](/wiki/talks/2017/18-McoyJZE1o6o.md) — Michal Brosh
- [What do we care about?](/wiki/talks/2017/21-u_eX8vW5mM4.md) — Nir Kriss
- [A David vs. Goliath Tale of Triumph](/wiki/talks/2017/38-6v_SA81jB-Q.md) — Nati Shalom
- [Building a Product That Both Your Grandma and Chuck Norris Can Use](/wiki/talks/2017/55-H_AnSGHh8YI.md) — Eynav Dagan

### 2016

- [The Next Linux Superpower: eBPF Primer](/wiki/talks/2016/06-2_ueSCacllY.md) — Sasha Goldshtein
- [Flush your head! - an HTTP performance optimization tool](/wiki/talks/2016/50-f2u0w0n64Z8.md) — YONATAN MEVORACH

### 2015

- [Putting your local Israeli Open Source community on the international map](/wiki/talks/2015/03-bT3-E38btbs.md) — Miriam Schwab
- [ignites, HTTP2 in 5 Minutes](/wiki/talks/2015/09-fJ0C4zN5uOQ.md) — Ben Maraney
- [open source, gobench :: ApacheBench (ab) on steroids](/wiki/talks/2015/15-QJ7NBPU-RuA.md) — Uri Shamay
- [Reactive by Example](/wiki/talks/2015/20-IPPoyxSwgC4.md) — Eran Harel

### 2014

- [Open Source in Israel - Go Proxy](/wiki/talks/2014/18-UEcs_Ih3qlI.md) — Elazar Leibovitch

### 2013

- [I want to cache it. Now](/wiki/talks/2013/02-b-Lt5SI72cM.md) — Dimitri Krassovski & Eugene Olshenbaum
- [Building Network and Battery Efficient Apps](/wiki/talks/2013/16-EHgtBq2zz4Q.md) — Ran Nachmani
- [Introduction to node.js](/wiki/talks/2013/19-hVyHwU1gfjg.md) — Ran Mizrahi
