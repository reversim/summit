# Security

Cybersecurity, cryptography, vulnerability management, authentication, and web safety.

51 talks, 2015–2026.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community views security as a fundamental engineering challenge that spans application code, infrastructure, physical hardware, and human behavior. A recurring lesson across the talks is that developers can never blindly trust client-side inputs, third-party libraries, or default configurations. Attackers routinely exploit overlooked threat surfaces, ranging from exposed cloud storage buckets and insecure open-source dependencies to social engineering and unvalidated archive extractions. Securing modern systems requires moving beyond perimeter defenses toward zero-trust models, continuous validation, automated sandboxing, and shifting security practices to the earliest stages of development.

## Start here

- [How hackers destroyed Mat Honan's life](/wiki/talks/2017/17-zxJ7j-Xwc_4.md) — Moria Ahi Mordehai (2017)
- [Web security](/wiki/talks/2018/34-kCoaNTayKEE.md) — Ran Bar Zik (2018)
- [What the Premier League can teach us about Zero Trust Security](/wiki/talks/2022/33-YSC6mVUx25w.md) — Michal Davidson (2022)

## How it changed over the years

Between 2015 and 2026, security talks at Reversim evolved from traditional infrastructure hacking, reverse engineering, and web vulnerabilities toward modern supply chain risks, cloud resource abuse, and the security of artificial intelligence and machine learning models. While early editions focused heavily on physical locks, mobile app APIs, and basic web injections, later years increasingly addressed CI/CD pipeline compromises, AI guardrail bypasses, prompt injection, and autonomous agent safety.

## Themes

### Application & Web Security

Explores fundamental web and software vulnerabilities such as code injection, cross-site scripting, path traversal in archives, and insecure default configurations.

- [Web security](/wiki/talks/2018/34-kCoaNTayKEE.md) — Ran Bar Zik (2018)
- [Stackoverflow, the vulnerability marketplace](/wiki/talks/2018/38-rx_zK-MIkvA.md) — Danny Grander (2018)
- [Stranger Danger: Your Node.js Attack Surface Just Got Bigger](/wiki/talks/2021/30-Qa-UfhkflIM.md) — Liran Tal (2021)
- [Don't get hacked!](/wiki/talks/2024/03-6hdvLeHzL88.md) — Ran Bar Zik (2024)

### Software Supply Chain & Secrets Management

Examines risks hiding in open-source dependencies, package managers, continuous integration pipelines, and credentials management.

- [Open-source: A Love/Hate Relationship](/wiki/talks/2018/20-ZvP0uLjy8dQ.md) — Uri Shamay (2018)
- [Shifting Sec to the Left with Conjur Open Source](/wiki/talks/2018/26-AUqQdzWc2Yc.md) — Inbal Zilberman Kubovsky (2018)
- [Developers as a Malware Distribution Vehicle](/wiki/talks/2019/35-PH5C-oDvZyw.md) — Danny Grander (2019)
- [Breaking Out of CI Environments](/wiki/talks/2021/27-Y-LCKNytF1k.md) — Rotem Bar & Omer Gil (2021)
- [The Dark Side of AI: The Hidden Risks in Open-Source AI Models](/wiki/talks/2024/06-8XysLIq-e3s.md) — Jossef Harush Kadouri (2024)

### Reverse Engineering & Hardware Hacking

Details the methods used by researchers and hackers to bypass firmware encryption, inspect mobile app traffic, pick physical locks, and jam wireless signals.

- [Lock Picking for Hackers](/wiki/talks/2017/24-VNvv825eaAM.md) — Michael Sverdlin (2017)
- [Breaking into my 3D Printer's Firmware](/wiki/talks/2018/33-ai-q50AB-9M.md) — Uri Shaked (2018)
- [Reverse Engineering: an Insider Story](/wiki/talks/2021/41-nf63PkCeUjA.md) — Dotan Nahum (2021)
- [Jam session: Jamming the world for fun and profit (or just for fun)](/wiki/talks/2022/32-OHtIJ8rliZs.md) — Ran Bar-Zik (2022)
- [Breakin ‘Em All – Overcoming Pokemon’s Go Anti-Cheat Mechanism](/wiki/talks/2025/35-njlcLQIm8t8.md) — Tal Skverer (2025)
- [Think Like a Hacker: Field Notes from Inside a Mobile App](/wiki/talks/2026/25-tp2M-npNmhM.md) — Yonatan Bergman (2026)

### AI & Multimodal Security

Investigates how attackers manipulate machine learning models, bypass text and audio guardrails, poison training data, and exploit autonomous agent loops.

- [Mastering LLMs for Source Code Classification: From Hype to Hands-On Success](/wiki/talks/2024/05-2duNtWZogRg.md) — Ori Abramovsky (2024)
- [A Picture is Worth a Thousand Words: Optimizing Attack Placement](/wiki/talks/2025/11-Uf3d6oA2zOk.md) — Tsofit Zazon & Margarita Vald (2025)
- [Attacks on Machine Learning Models](/wiki/talks/2025/41-yr1iVeDyEBw.md) — Ran Bar-Zik (2025)
- [Protecting your LLM Based Service from Fraud & Abuse - the Base44 Story](/wiki/talks/2025/47-vzzb1GpAWrI.md) — Oren Karmi (2025)
- [LLMs Suck at Cyber Intel—Unless You Hack Them Right](/wiki/talks/2025/51-Bk4Z_bthGV0.md) — Inga Cherny (2025)
- [Ask the Genie for More Wishes: When AI Can’t Keep Up with Real-Time Cyber Security](/wiki/talks/2026/34-YH8R9cs1aI0.md) — Elai Eckhaus (2026)
- [Hear No Evil: When AI Guardrails Can't Hear the Threat](/wiki/talks/2026/44-HCpVF6w9BzI.md) — Tsofit Zazon (2026)
- [The Agent Acts, The Owner Sleeps: Trust and Control For an Always-On AI Agent](/wiki/talks/2026/51-a9pnOlI9wTI.md) — Jenia Barabanov (2026)
- [Six Months Living with a Personal Agent: What Works, What Broke, What I Learned](/wiki/talks/2026/53-295ekDqnbmY.md) — Dvir Arad (2026)

### Network, Infrastructure & Cloud Security

Covers perimeter bypasses, DNS traffic anomalies, IoT vulnerabilities, cloud storage exploitation, and zero-trust architectures.

- [How hackers destroyed Mat Honan's life](/wiki/talks/2017/17-zxJ7j-Xwc_4.md) — Moria Ahi Mordehai (2017)
- [Detection of malicious footprints in large scale DNS traffic](/wiki/talks/2017/37-Ni0o7uhpTfQ.md) — Ada Sharoni (2017)
- [Edge Security in Untrusted Environments](/wiki/talks/2021/28-ItmGvSG3juc.md) — Issac Goldstand (2021)
- [Censor Everything! Save the Children!](/wiki/talks/2021/29-98u9t2CC-UQ.md) — Ran Bar Zik (2021)
- [What the Premier League can teach us about Zero Trust Security](/wiki/talks/2022/33-YSC6mVUx25w.md) — Michal Davidson (2022)
- [How to Spy on Your Neighbors: Discover What You Can't See](/wiki/talks/2024/44-b2w26PUy3HA.md) — Noa Bratman Tomer Lev (2024)
- [How Kernel Programming Escaped the Kernel](/wiki/talks/2025/06-3szsVuuMrFw.md) — Ori Shussman (2025)
- [Who's Running Something on Our Servers at 3 AM?](/wiki/talks/2026/19-TwriK47qEIg.md) — Yoni Lindenfeld (2026)

## Related topics

[Cloud Computing](/wiki/topics/cloud.md), [Networking](/wiki/topics/networking.md), [Machine Learning](/wiki/topics/machine-learning.md), [AI and LLMs](/wiki/topics/generative-ai.md)

## All talks

### 2026

- [Accidental Conversion: When better optimization leads to worse outcomes](/wiki/talks/2026/09-OwY797ccYCY.md) — Noa Sabar Dvoskin
- [Who's Running Something on Our Servers at 3 AM?](/wiki/talks/2026/19-TwriK47qEIg.md) — Yoni Lindenfeld
- [Think Like a Hacker: Field Notes from Inside a Mobile App](/wiki/talks/2026/25-tp2M-npNmhM.md) — Yonatan Bergman
- [Ask the Genie for More Wishes: When AI Can’t Keep Up with Real-Time Cyber Security](/wiki/talks/2026/34-YH8R9cs1aI0.md) — Elai Eckhaus
- [From Black To White](/wiki/talks/2026/38-5E1_JWDmBD4.md) — Elia Yehuda
- [Hear No Evil: When AI Guardrails Can't Hear the Threat](/wiki/talks/2026/44-HCpVF6w9BzI.md) — Tsofit Zazon
- [The Agent Acts, The Owner Sleeps: Trust and Control For an Always-On AI Agent](/wiki/talks/2026/51-a9pnOlI9wTI.md) — Jenia Barabanov
- [Six Months Living with a Personal Agent: What Works, What Broke, What I Learned](/wiki/talks/2026/53-295ekDqnbmY.md) — Dvir Arad

### 2025

- [How Kernel Programming Escaped the Kernel](/wiki/talks/2025/06-3szsVuuMrFw.md) — Ori Shussman
- [Wildlife S.O.S.: Why Isn't There an App for that?](/wiki/talks/2025/10-1mFHqZDUlt4.md) — Daniella Karni-Harel
- [A Picture is Worth a Thousand Words: Optimizing Attack Placement](/wiki/talks/2025/11-Uf3d6oA2zOk.md) — Tsofit Zazon & Margarita Vald
- [Breakin ‘Em All – Overcoming Pokemon’s Go Anti-Cheat Mechanism](/wiki/talks/2025/35-njlcLQIm8t8.md) — Tal Skverer
- [Attacks on Machine Learning Models](/wiki/talks/2025/41-yr1iVeDyEBw.md) — Ran Bar-Zik
- [Protecting your LLM Based Service from Fraud & Abuse - the Base44 Story](/wiki/talks/2025/47-vzzb1GpAWrI.md) — Oren Karmi
- [LLMs Suck at Cyber Intel—Unless You Hack Them Right](/wiki/talks/2025/51-Bk4Z_bthGV0.md) — Inga Cherny

### 2024

- [A Small Pod to Win the World](/wiki/talks/2024/02-UewAtdxY4-Y.md) — Eran Efrat
- [Don't get hacked!](/wiki/talks/2024/03-6hdvLeHzL88.md) — Ran Bar Zik
- [Mastering LLMs for Source Code Classification: From Hype to Hands-On Success](/wiki/talks/2024/05-2duNtWZogRg.md) — Ori Abramovsky
- [The Dark Side of AI: The Hidden Risks in Open-Source AI Models](/wiki/talks/2024/06-8XysLIq-e3s.md) — Jossef Harush Kadouri
- [The conspiracy of Quantum Computing](/wiki/talks/2024/35-KDs9ykZ2IMs.md) — Yotam Vaknin
- [How to Spy on Your Neighbors: Discover What You Can't See](/wiki/talks/2024/44-b2w26PUy3HA.md) — Noa Bratman Tomer Lev

### 2022

- [SourceCodeAI - NOT yet another NLP](/wiki/talks/2022/03-XXmTXMPD7j4.md) — Ori Abramovsky
- [Behind the scenes of the most famous bot in Israel](/wiki/talks/2022/14-0wNS3Ux3kX8.md) — Shilo Magen
- [Jam session: Jamming the world for fun and profit (or just for fun)](/wiki/talks/2022/32-OHtIJ8rliZs.md) — Ran Bar-Zik
- [What the Premier League can teach us about Zero Trust Security](/wiki/talks/2022/33-YSC6mVUx25w.md) — Michal Davidson

### 2021

- [Breaking Out of CI Environments](/wiki/talks/2021/27-Y-LCKNytF1k.md) — Rotem Bar & Omer Gil
- [Edge Security in Untrusted Environments](/wiki/talks/2021/28-ItmGvSG3juc.md) — Issac Goldstand
- [Censor Everything! Save the Children!](/wiki/talks/2021/29-98u9t2CC-UQ.md) — Ran Bar Zik
- [Stranger Danger: Your Node.js Attack Surface Just Got Bigger](/wiki/talks/2021/30-Qa-UfhkflIM.md) — Liran Tal
- [Reverse Engineering: an Insider Story](/wiki/talks/2021/41-nf63PkCeUjA.md) — Dotan Nahum
- [How I Used "Cyber" to Beat my Little Brother](/wiki/talks/2021/54-abyNOiFsKro.md) — Akiva Schiff Blass

### 2019

- [Track all users! How to locate & track users and bypass all those nagging privacy...](/wiki/talks/2019/08-DQw64BdyOAQ.md) — Ran Bar Zik
- [Deno](/wiki/talks/2019/21-948by_y1VKI.md) — Benjamin Gruenbaum
- [How we built a scalable end-to-end architecture for real-life machine learning](/wiki/talks/2019/24-hR8zRnIocwY.md) — Eilon Reshef
- [Developers as a Malware Distribution Vehicle](/wiki/talks/2019/35-PH5C-oDvZyw.md) — Danny Grander
- [A scalable, available, searchable and near realtime system. but at what cost?](/wiki/talks/2019/53-_KQCLIwa5qM.md) — Tamar Rucham
- [Labeling against all odds](/wiki/talks/2019/72-lSrFh4vOno4.md) — Dana Kaner
- [Building your first malicious chrome extension 😈](/wiki/talks/2019/74-2rZBx2iy-EE.md) — Alon Kiriati

### 2018

- [Open-source: A Love/Hate Relationship](/wiki/talks/2018/20-ZvP0uLjy8dQ.md) — Uri Shamay
- [Shifting Sec to the Left with Conjur Open Source](/wiki/talks/2018/26-AUqQdzWc2Yc.md) — Inbal Zilberman Kubovsky
- [Breaking into my 3D Printer's Firmware](/wiki/talks/2018/33-ai-q50AB-9M.md) — Uri Shaked
- [Web security](/wiki/talks/2018/34-kCoaNTayKEE.md) — Ran Bar Zik
- [Stackoverflow, the vulnerability marketplace](/wiki/talks/2018/38-rx_zK-MIkvA.md) — Danny Grander
- [Storing your data in the cloud: doing it right](/wiki/talks/2018/39-Lf4WULRsUQI.md) — Orit Wasserman

### 2017

- [How hackers destroyed Mat Honan's life](/wiki/talks/2017/17-zxJ7j-Xwc_4.md) — Moria Ahi Mordehai
- [Lock Picking for Hackers](/wiki/talks/2017/24-VNvv825eaAM.md) — Michael Sverdlin
- [A little trust goes a long way...](/wiki/talks/2017/32-a_bpEelXfG0.md) — Shay Palachy
- [Smart replies, dumb people](/wiki/talks/2017/36-whbgMCqrJZ0.md) — Shira Weinberg
- [Detection of malicious footprints in large scale DNS traffic](/wiki/talks/2017/37-Ni0o7uhpTfQ.md) — Ada Sharoni

### 2016

- [Reverse Engineering the "Human API" for Automation and Profit](/wiki/talks/2016/47-gzLFDc65VEY.md) — Nati Cohen

### 2015

- [Developing a public API](/wiki/talks/2015/42-LBL1Zlnovk8.md) — Yonatan Maman
