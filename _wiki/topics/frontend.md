# Frontend

Web development, UI components, frontend frameworks, and browser performance.

74 talks, 2013–2026.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community has extensively explored frontend development across the years, focusing on building high-performance, responsive, and resilient user interfaces. Key discussions center around balancing client-side framework capabilities with browser performance, optimizing web assets, and managing architectural scaling as applications grow from simple prototypes to massive portals.

## Start here

- [Open Source in Israel - MEAN](/wiki/talks/2014/16-BoTP_EruJHE.md) — Lior Kisos (2014)
- [My Website is Slow, Now What?](/wiki/talks/2019/30-PF2Hj2zPveM.md) — Dan Shappir (2019)
- [Winning the Performance Race](/wiki/talks/2024/17-SKyHuxl92ZQ.md) — Gil Eckstein (2024)

## How it changed over the years

Discussions on frontend development have shifted dramatically from early HTML5 APIs, basic single-page applications, and client-side MVC frameworks like Ember.js in 2013 and 2014, toward isomorphic JavaScript and component-driven development around 2015-2018. The later years, from 2019 to 2026, introduced advanced bundlers, micro frontends, design systems, Web Components, and eventually modern paradigms like Generative UI, on-device AI agents, and server-side alternatives to heavy client-side frameworks.

## Themes

### Frameworks and Architecture

Explores how to structure large-scale web applications, evaluate client-side frameworks, apply SOLID principles, and manage micro frontends.

- [Ember.js for Large Scale Applications](/wiki/talks/2013/05-0R8omuCREMw.md) — Oren Rubin (2013)
- [open source, Build a big data dashboard with Ember](/wiki/talks/2015/12-lNk-Kz_WqdY.md) — Shai (Tutango) (2015)
- [Subdivision - a tiny library for building highly decoupled and modular web apps](/wiki/talks/2016/11-fZy1tO3SGW4.md) — Boris Kozorovitzky (2016)
- [MicroApps Architecture -- The way to do microservices for web apps](/wiki/talks/2016/30-XtHCs2odiec.md) — Yonatan Maman (2016)
- [Do we need yet another web framework](/wiki/talks/2017/49-_Q3yUb3yADc.md) — Shimi Bar (2017)
- [When S.O.L.I.D met front-end components](/wiki/talks/2018/11-OlYURxvOReI.md) — Shiri Haim (2018)
- [“Micro Frontends”- You Keep Using That Word...](/wiki/talks/2019/06-Q5p2L-gVR04.md) — Shem Magnezi (2019)

### Performance and Optimization

Focuses on measuring and reducing page load latency, optimizing bundling and streaming chunks, and managing browser resource consumption.

- [Android App to the challenge](/wiki/talks/2013/12-f-C9BJtkfbU.md) — Udi Cohen (2013)
- [Latency & Client Side Performance](/wiki/talks/2014/55-pBRK578RVeM.md) — Gilly Barr (2014)
- [ignites, HTTP2 in 5 Minutes](/wiki/talks/2015/09-fJ0C4zN5uOQ.md) — Ben Maraney (2015)
- [How to Create a Native-Like experience in the Mobile Web](/wiki/talks/2015/33-aFL33q2U7eM.md) — Amit Zur (2015)
- [Measuring and monitoring client side performance](/wiki/talks/2016/38-EA-Cd0ZHt6M.md) — Nir Nahum (2016)
- [Flush your head! - an HTTP performance optimization tool](/wiki/talks/2016/50-f2u0w0n64Z8.md) — Yonatan Mevorach (2016)
- [My Website is Slow, Now What?](/wiki/talks/2019/30-PF2Hj2zPveM.md) — Dan Shappir (2019)
- [Bundling at scale: How Javascript bundling works at Facebook](/wiki/talks/2019/44-OvHsP5bUmMY.md) — Noam Elboim (2019)
- [Winning the Performance Race](/wiki/talks/2024/17-SKyHuxl92ZQ.md) — Gil Eckstein (2024)

### State Management and Data Flow

Addresses how to handle UI state, component-local state versus global stores, and data-rich user interfaces.

- [Deeper Than Abstractions (Let’s Dive into Source Code!!)](/wiki/talks/2018/14-UXhsOoma4ss.md) — Netta Bondy (2018)
- [The Unique Challenges of Data-rich UI Applications](/wiki/talks/2022/06-r2Sdvo4E3Do.md) — Hava Babay-Adi (2022)
- [You (probably) Don't Need Global State Management](/wiki/talks/2022/07-48nIJc1ek8o.md) — Shai Yalin (2022)

### Testing and Quality Assurance

Discusses test automation strategies for frontends, visual regressions, design systems testing, and framework-agnostic testing patterns.

- [Front End Test Automation: past, present and future](/wiki/talks/2016/08-JZ_KMkHOR7M.md) — Oren Rubin (2016)
- [Gain velocity by switching to Safe Mode](/wiki/talks/2018/07-p8j0_BYB4Ng.md) — Vlad Ioffe (2018)
- [The wild side of visual tests](/wiki/talks/2019/36-zjmo3u7-Gig.md) — Eran Shapira (2019)
- [Bullet Proof Testing for your Design System](/wiki/talks/2020/08-5xfKDrmCL4k.md) — Chen Feldman (2020)
- [Three Flavors of Pokémon - Framework Agnostic UI Testing](/wiki/talks/2024/20-ZPDgqJKocvs.md) — Shelly Goldblit (2024)

### Advanced Browser Capabilities and AI Integration

Examines native browser APIs, Web Audio, Web Bluetooth, on-device AI agents, and Generative UI patterns.

- [Reactive Brain Waves](/wiki/talks/2017/52-rjvmdwOogqY.md) — Uri Shaked (2017)
- [Unlocking JavaScript's Hidden Gems](/wiki/talks/2024/09-EIj8WwqHgFU.md) — Yanai Edri (2024)
- [🔥 Generative UI: The Future of Frontend (And Why You Should Care)](/wiki/talks/2025/39-lfCWbBoN_W8.md) — Daniel Ostrovsky (2025)
- [Building On-Device AI Agents for Web Apps](/wiki/talks/2026/02-OXkx8EAKSFc.md) — Gil Fink (2026)

## Different views

- Some speakers argue for using robust global state management and modular frameworks for large apps, while others advise against global state libraries in favor of local state and component encapsulation. [2013: Ember.js for Large Scale Applications](/wiki/talks/2013/05-0R8omuCREMw.md) [2022: You (probably) Don't Need Global State Management](/wiki/talks/2022/07-48nIJc1ek8o.md)
- While many talks emphasize building feature-rich client-side single-page applications, others advocate returning to server-side apps and minimal JavaScript using tools like HTMX to avoid bundle-size bloat. [2015: Isomorphic Javascript - The Next Big Thing in Web Development](/wiki/talks/2015/27-XGo-GjbaL9U.md) [2026: Server-Side Apps: The Real Alternative to React](/wiki/talks/2026/06-Nf4cE_Zns3o.md)

## Related topics

[JavaScript](/wiki/topics/javascript.md), [Architecture](/wiki/topics/architecture.md), [Performance](/wiki/topics/performance.md), [UX Design](/wiki/topics/ux-design.md)

## All talks

### 2026

- [Building On-Device AI Agents for Web Apps](/wiki/talks/2026/02-OXkx8EAKSFc.md) — Gil Fink
- [Server-Side Apps: The Real Alternative to React](/wiki/talks/2026/06-Nf4cE_Zns3o.md) — Gil Tayar
- [How to Navigate T-Rex-Sized Codebases](/wiki/talks/2026/24-f5nweQSxbI0.md) — Omri Bar-Zik

### 2025

- [Building CSS Features your Browser Doesn’t Have Yet](/wiki/talks/2025/08-9uon3gU7JrE.md) — Shay Davidson
- [Flattening the Curve: Rediscovering Web UI Through Historic Geometric..](/wiki/talks/2025/13-LBL77DIEoLE.md) — Liri Sokol & Mia Joskowicz
- [The Illusion of Success: Rethinking Frontend Monitoring](/wiki/talks/2025/24-bKfjnMmcQzU.md) — Boris Litvinsky
- [🔥 Generative UI: The Future of Frontend (And Why You Should Care)](/wiki/talks/2025/39-lfCWbBoN_W8.md) — Daniel Ostrovsky
- [How We Handed the Keys to Marketing - Building a Self-Serve Marketing Stack](/wiki/talks/2025/42-ud4TBzbMY6c.md) — Yonatan Bergman
- [Prepare for the Fragmented Web Revolution](/wiki/talks/2025/52-hkd0NBNJsDY.md) — Liad Yosef & Ido Salomon

### 2024

- [Unlocking JavaScript's Hidden Gems](/wiki/talks/2024/09-EIj8WwqHgFU.md) — Yanai Edri
- [Winning the Performance Race](/wiki/talks/2024/17-SKyHuxl92ZQ.md) — Gil Eckstein
- [Losing your Components' Head](/wiki/talks/2024/19-V2W_D2s_0bw.md) — Gil Fink
- [Three Flavors of Pokémon - Framework Agnostic UI Testing](/wiki/talks/2024/20-ZPDgqJKocvs.md) — Shelly Goldblit
- [Figma for Engineers](/wiki/talks/2024/25-uHj5e7Hmfeo.md) — Omer Shlifka Gurvitz
- [Bragging with math at parties: Visualizing your music with shaders and math/ Sagie Levy Genadi Iosad](/wiki/talks/2024/27-yxdIw6-PaK4.md)
- [Why you should never use Local Storage](/wiki/talks/2024/52-uzNambAk9DU.md) — Ron Hagafny

### 2022

- [The Unique Challenges of Data-rich UI Applications](/wiki/talks/2022/06-r2Sdvo4E3Do.md) — Hava Babay-Adi
- [You (probably) Don't Need Global State Management](/wiki/talks/2022/07-48nIJc1ek8o.md) — Shai Yalin
- [My Browser can be a Musical Instrument?](/wiki/talks/2022/08-BzkV-9pvpaA.md) — Marik Shnitman
- [ZTML - Extreme inline text compression for HTML/JS](/wiki/talks/2022/17-7rz_MfAIJnY.md) — Eyal Gruss
- [Build a 3D Solar System with Hand Recognition and Three.js](/wiki/talks/2022/56-_ajyx6ry22A.md) — Liad Yosef

### 2021

- [WebRTC for Live Video Streaming](/wiki/talks/2021/03-ym_U2Nm6qXM.md) — Evyatar Rosner
- [Web is a Great IDEa! - Salto's Story of Developing a Web Based IDE](/wiki/talks/2021/04-zcKnUhlyC2s.md) — Noam Hammer
- [Board Games Frontend Joyride](/wiki/talks/2021/05-QolZN1oxI3Q.md) — Shay Davidson
- [From developer to AR developer in 30 minutes - RealityKit live coding session](/wiki/talks/2021/08-If_544UO3fw.md) — Arad Seroussi
- [GraphQL in HTML with Apollo Elements](/wiki/talks/2021/09-qNn01T1xV8o.md) — Benny Powers
- [The Impact of Clustering on the Animation World](/wiki/talks/2021/56-BgfRs3oG2nw.md) — Yonit Hoffman
- [Using Data Visualization to Fight COVID-19](/wiki/talks/2021/57-9K4ZulR_7Ew.md) — Gil Fink

### 2020

- [Welcome Session - Day 2 and Introduction - Visuals & Skynet Tracks](/wiki/talks/2020/06-jTwbRkC8SWk.md)
- [Bullet Proof Testing for your Design System](/wiki/talks/2020/08-5xfKDrmCL4k.md) — Chen Feldman
- [PyGraphicsGui for Human-in-the-Loop Machine Learning](/wiki/talks/2020/10-v_T4SrODHTw.md) — Dalya Gartzman

### 2019

- [“Micro Frontends”- You Keep Using That Word...](/wiki/talks/2019/06-Q5p2L-gVR04.md) — Shem Magnezi
- [Track all users! How to locate & track users and bypass all those nagging privacy...](/wiki/talks/2019/08-DQw64BdyOAQ.md) — Ran Bar Zik
- [My Website is Slow, Now What?](/wiki/talks/2019/30-PF2Hj2zPveM.md) — Dan Shappir
- [Refactoring React code with Glean](/wiki/talks/2019/31-4hhRDiWVOg0.md) — Boris Litvinsky
- [Rethinking JS form validations. Say hi to Passable](/wiki/talks/2019/32-_R5WfSXBruk.md) — Evyatar Alush
- [The wild side of visual tests](/wiki/talks/2019/36-zjmo3u7-Gig.md) — Eran Shapira
- [Can Your UX Be So Bad You Get Sued? Ask Domino's USA!](/wiki/talks/2019/38-Cz_0Dfg2KvA.md) — Eynav Dagan
- [Functional Reactive Programming: What Does It Solve? Does It Solve Things? Let's Fi...](/wiki/talks/2019/39-bLv9J0B8ySQ.md) — Netta Bondy
- [Bundling at scale: How Javascript bundling works at Facebook](/wiki/talks/2019/44-OvHsP5bUmMY.md) — Noam Elboim
- [RESTool - Stop Developing Apps for Managing RESTful APIs](/wiki/talks/2019/47-uxEX5Bopufs.md) — Daniel Sternlicht
- [In a galaxy far, far away - A procedural generation tale](/wiki/talks/2019/54-yuKDBN490oQ.md) — Shay Davidson
- [Building your first malicious chrome extension 😈](/wiki/talks/2019/74-2rZBx2iy-EE.md) — Alon Kiriati

### 2018

- [Gain velocity by switching to Safe Mode](/wiki/talks/2018/07-p8j0_BYB4Ng.md) — Vlad Ioffe
- [When S.O.L.I.D met front-end components](/wiki/talks/2018/11-OlYURxvOReI.md) — Shiri Haim
- [Progressive Web Applications and an Offline First Mentality](/wiki/talks/2018/12-6JEjnxlwNuM.md) — Omer Goldberg
- [Deeper Than Abstractions (Let’s Dive into Source Code!!)](/wiki/talks/2018/14-UXhsOoma4ss.md) — Netta Bondy
- [REST in peace? - cause APIs are much more than REST](/wiki/talks/2018/17-4a8CM1vzjIs.md) — Yonatan Maman
- [Building Bit: Lessons Learned In The Trenches](/wiki/talks/2018/27-ZhDUEHww3t4.md) — Gilad Shoham

### 2017

- [Future of Serverless](/wiki/talks/2017/09-GWQbnpFpSJc.md) — Yoav Abrahami
- [DevTools and Headless Chrome - The Automation Power-Couple](/wiki/talks/2017/47-vLvhilFjGq0.md) — Yonatan Mevorach
- [Do we need yet another web framework](/wiki/talks/2017/49-_Q3yUb3yADc.md) — Shimi Bar
- [From zero to hero in 30 minutes: Serverless GraphQL/React...](/wiki/talks/2017/50-aBnIeAk5Ua8.md) — Dafna Rosenblum
- [Reactive Brain Waves](/wiki/talks/2017/52-rjvmdwOogqY.md) — Uri Shaked

### 2016

- [Mobile Development in 2016 - A song](/wiki/talks/2016/02-iYjrLoT-0iY.md) — Yoni Tsafir
- [Front End Test Automation: past, present and future](/wiki/talks/2016/08-JZ_KMkHOR7M.md) — Oren Rubin
- [Social Soccer Betting Application](/wiki/talks/2016/10-JxdYo_X-H_A.md) — Roi Ezra
- [Subdivision - a tiny library for building highly decoupled and modular web apps](/wiki/talks/2016/11-fZy1tO3SGW4.md) — Boris Kozorovitzky
- [MicroApps Architecture -- The way to do microservices for web apps](/wiki/talks/2016/30-XtHCs2odiec.md) — Yonatan Maman
- [Measuring and monitoring client side performance](/wiki/talks/2016/38-EA-Cd0ZHt6M.md) — Nir Nahum
- [Flush your head! - an HTTP performance optimization tool](/wiki/talks/2016/50-f2u0w0n64Z8.md) — Yonatan Mevorach

### 2015

- [ignites, HTTP2 in 5 Minutes](/wiki/talks/2015/09-fJ0C4zN5uOQ.md) — Ben Maraney
- [open source, Build a big data dashboard with Ember](/wiki/talks/2015/12-lNk-Kz_WqdY.md) — Shai (Tutango)
- [Isomorphic Javascript - The Next Big Thing in Web Development](/wiki/talks/2015/27-XGo-GjbaL9U.md) — Elad Levy
- [How to Create a Native-Like experience in the Mobile Web](/wiki/talks/2015/33-aFL33q2U7eM.md) — Amit Zur
- [Ignites, Loop into the Javascript Event Loop](/wiki/talks/2015/40-uWg8Vuz_k94.md) — Yonatan Mevorach

### 2014

- [Open Source in Israel - MEAN](/wiki/talks/2014/16-BoTP_EruJHE.md) — Lior Kisos
- [Ignites - Rails Girls in Tel Aviv](/wiki/talks/2014/34-bBZz-a_wwoI.md) — Inbal Gilai
- [Latency & Client Side Performance](/wiki/talks/2014/55-pBRK578RVeM.md) — Gilly Barr

### 2013

- [HTML5 APIs For Modern Web Apps](/wiki/talks/2013/01-p12xEOD4d5w.md) — Ido Green
- [Ember.js for Large Scale Applications](/wiki/talks/2013/05-0R8omuCREMw.md) — Oren Rubin
- [Data, Design, Meaning](/wiki/talks/2013/09-Iuiy283SZvU.md) — Idan Gazit
- [Android App to the challenge](/wiki/talks/2013/12-f-C9BJtkfbU.md) — Udi Cohen
- [Play framework](/wiki/talks/2013/26-SbHa3gG6WQU.md) — Andrew Skiba
