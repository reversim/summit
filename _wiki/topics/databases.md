# Databases

SQL, NoSQL, database design, data persistence, and query optimization.

56 talks, 2013–2026.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community approaches databases and data persistence with a practical, problem-driven mindset, emphasizing that no single storage engine fits every use case. Engineers across various talks share experiences scaling relational databases like MySQL and PostgreSQL for massive throughput, adopting NoSQL or specialized columnar databases for analytical workloads, and building event-driven architectures backed by Kafka and distributed stores like Cassandra and Elasticsearch. A recurring lesson is that premature optimization, heavy reliance on ORMs for complex schemas, and blindly adopting trendy storage engines often lead to severe performance bottlenecks, operational overhead, and production incidents. Instead, successful data management requires careful attention to schema design, clear boundaries, and understanding the physical trade-offs of disk versus memory storage.

## Start here

- [PostgreSQL + JSON -- the best of both worlds](/wiki/talks/2014/14-WUhM13j2aCk.md) — Hadar Davidovich (2014)
- [Cross Region Data Replication - Design Considerations](/wiki/talks/2017/12-6q2nZq8mEfE.md) — Itai Friendinger (2017)
- [A Brief History of Data](/wiki/talks/2021/46-Tz9pbW8E4PE.md) — Josef Goldstein (2021)

## How it changed over the years

Talks on databases and data storage evolved significantly from 2013, when teams primarily debated scaling monolithic relational databases and moving to early NoSQL or columnar data warehouses like Greenplum for analytics. By 2017 and 2018, the focus shifted toward advanced distributed data patterns, event sourcing, custom Redis modules, and consensus protocols. In the 2020s, discussions matured into organizational and architectural paradigms like data mesh, lakehouse formats on cloud object storage, data version control, and integrating vector similarity search with modern AI workloads.

## Themes

### Relational Databases and SQL Optimization

Explores how to scale, query, and manage relational databases like MySQL and PostgreSQL, avoiding common performance mistakes and ORM pitfalls.

- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami (2013)
- [PostgreSQL + JSON -- the best of both worlds](/wiki/talks/2014/14-WUhM13j2aCk.md) — Hadar Davidovich (2014)
- [Ignites - The query which is the peak of my career](/wiki/talks/2014/36-CuBmC5IfOy4.md) — Shlomi Noach (2014)
- [Journey to the Realtime Analytics in Extreme Growth](/wiki/talks/2016/26-kuJ--_yWKYM.md) — Yulia Trakhtenberg (2016)
- [After analyzing 30,000 SQL queries, these are the top mistakes developers make](/wiki/talks/2018/46-65yjjYfUPVE.md) — Tomer Shay Shimshi (2018)
- [It’s time for relational databases to focus on developers](/wiki/talks/2022/31-4alePSc9DVg.md) — Shlomi Noach (2022)
- [Stop using your ORM to manage your database schema](/wiki/talks/2024/13-PezOrCKBYEM.md) — Rotem Tamir (2024)
- [Expired Truths: Engineering Advice That Stopped Being True](/wiki/talks/2026/34-vVeNL73ecCY.md) — Nadav Beker (2026)

### Distributed Databases and Scalable Storage

Covers the trade-offs of distributed systems, CAP theorem, cross-region replication, key-value stores, columnar databases, and modern lakehouses.

- [Kenshoo and the GreenPlum](/wiki/talks/2013/24-hGF-Y1uFZyE.md) — Lior Harel (2013)
- [Scaling-out datastores and the CAP theorem](/wiki/talks/2014/10-78PApLdvOQo.md) — Yoav Abrahami (2014)
- [Cross Region Data Replication - Design Considerations](/wiki/talks/2017/12-6q2nZq8mEfE.md) — Itai Friendinger (2017)
- [Orchestrator: MySQL high availability and management](/wiki/talks/2017/25-dd4p8V8C1Ak.md) — Shlomi Noach (2017)
- [A scalable, available, searchable and near realtime system. but at what cost?](/wiki/talks/2019/53-_KQCLIwa5qM.md) — Tamar Rucham (2019)
- [Behind the doors of key-value stores](/wiki/talks/2022/13-PuyuDvWhH4E.md) — Eran Gilad (2022)
- [Consensus: Quorum, Minority Quorum, Administered Quorum, and Beyond](/wiki/talks/2025/02-DWC1tqvPNJQ.md) — Shlomi Noach (2025)
- [Iceberg Lakehouses: Scaling Data & AI Without Breaking the Bank](/wiki/talks/2025/34-psiqrVjyurM.md) — Guy Gadon (2025)

### Event Sourcing and Streaming Data

Focuses on storing immutable facts, managing event-driven architectures, processing real-time streams, and handling time and versioning.

- [Microservices and Event-Driven-Architecture with Clojure and Kafka](/wiki/talks/2015/16-fLLxGJNb8bY.md) — Nir Rubinstein (2015)
- [An Abridged Guide to Event Sourcing](/wiki/talks/2017/57-AvRnY9pDmSw.md) — Tomer Gabel (2017)
- [How shit works: Time](/wiki/talks/2018/19-1rD--ADwX3I.md) — Tomer Gabel (2018)
- [Event Sourcing Scaling - Pay Less, Do More](/wiki/talks/2018/31-p0oe2BPl6zw.md) — Michael Feinstein (2018)
- [Strike gold (and avoid drowning) with streaming algorithms](/wiki/talks/2019/03-0HNr_cB8GEs.md) — Guy Smoilovsky (2019)
- [Breaking Down Our Billion User Reach with HyperLogLog](/wiki/talks/2019/05-uokr9WbYm10.md) — Daniel Avramson (2019)
- [Lessons learned from working with 2000 event-driven microservices](/wiki/talks/2022/21-MqRL2vwRlJg.md) — Natan Silnitsky (2022)

### Search, Vectors, and Data Processing

Examines full-text search, probabilistic algorithms like HyperLogLog, vector similarity, and natural language processing techniques for data retrieval.

- [Rise of the (content) chat bots - how NLP, search and recommendations play together](/wiki/talks/2016/27-gB_1mJ58aDk.md) — Shaked Bar (2016)
- [Open Source / HebMorph - Hebrew made searchable](/wiki/talks/2016/33-v8w32wC6ppI.md) — Itamar Syn-Hershko (2016)
- [Searching Billions of Documents with Redis](/wiki/talks/2017/29-tgDpQUiykjg.md) — Dvir Volk (2017)
- [To DB or not to DB, or, Why Databases are like Religions](/wiki/talks/2018/37-iL8GUwvUqqw.md) — Amit Lichtenberg (2018)
- [Beyond Vector Similarity - Making Your Search Smarter](/wiki/talks/2025/26-eKydsQc6UbM.md) — Guy Wiener (2025)

### Data Architecture and Governance

Addresses organizational data scaling, data mesh, data version control, and designing robust data access layers.

- [Everything You Always Wanted to Know About Data Mesh* (*But Were Afraid to Ask)](/wiki/talks/2021/13-VIJmFlkUVMU.md) — Erez Lotan (2021)
- [Immutable Rules: Git-like Commits for Data at S3 Scale](/wiki/talks/2021/15-ZeE-JxMZDLk.md) — Ariel Shaqed Scolnicov (2021)
- [Chaos Engineering and How to Manage Data Stages in Large-Scale Complex Data Flow](/wiki/talks/2024/18-TMoIEX_0DiI.md) — Einat Orr (2024)
- [Dali's DAL - Designing a Data Access Layer Like an Artist](/wiki/talks/2025/55-_yV5t-lLlmU.md) — Inbal Levi (2025)

## Different views

- Some talks argue that relational databases can scale effectively and handle massive throughput when paired with proper indexing or append-only usage, while others claim that relational systems and traditional SQL tables hit severe bottlenecks requiring migration to distributed stores like Cassandra or columnar appliances. [2013: Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) [2013: Kenshoo and the GreenPlum](/wiki/talks/2013/24-hGF-Y1uFZyE.md) [2019: A scalable, available, searchable and near realtime system. but at what cost?](/wiki/talks/2019/53-_KQCLIwa5qM.md) [2026: Expired Truths: Engineering Advice That Stopped Being True](/wiki/talks/2026/34-vVeNL73ecCY.md)
- Some presenters advocate for using ORMs and built-in database tools to simplify application development, while others strongly warn against using ORMs for managing database schemas or complex analytical queries, recommending raw SQL or declarative schema tools instead. [2014: PostgreSQL + JSON -- the best of both worlds](/wiki/talks/2014/14-WUhM13j2aCk.md) [2024: Stop using your ORM to manage your database schema](/wiki/talks/2024/13-PezOrCKBYEM.md)

## Related topics

[Architecture](/wiki/topics/architecture.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Scalability](/wiki/topics/scalability.md), [Data Engineering](/wiki/topics/data-engineering.md), [Performance](/wiki/topics/performance.md)

## All talks

### 2026

- [Expired Truths: Engineering Advice That Stopped Being True](/wiki/talks/2026/34-vVeNL73ecCY.md) — Nadav Beker
- [Logs For The AI Era: Observability When Humans Are No Longer The Only Readers](/wiki/talks/2026/48-PZm6fHuELLM.md) — Melanie Shoresh
- [Edut 710's Living Archive of the Present](/wiki/talks/2026/51-hQkOMU49C84.md) — Renana Keydar & Yael Netzer

### 2025

- [Consensus: Quorum, Minority Quorum, Administered Quorum, and Beyond](/wiki/talks/2025/02-DWC1tqvPNJQ.md) — Shlomi Noach
- [Beyond Vector Similarity - Making Your Search Smarter](/wiki/talks/2025/26-eKydsQc6UbM.md) — Guy Wiener
- [Iceberg Lakehouses: Scaling Data & AI Without Breaking the Bank](/wiki/talks/2025/34-psiqrVjyurM.md) — Guy Gadon
- [Uncovering My Holocaust Legacy: Using LLMs for Historical Exploration](/wiki/talks/2025/48-iclyuci2P4A.md) — Dean Langsam
- [Curiosity Driven Development](/wiki/talks/2025/50-a2djnPt4gsY.md) — Gwen Shapira
- [Dali's DAL - Designing a Data Access Layer Like an Artist](/wiki/talks/2025/55-_yV5t-lLlmU.md) — Inbal Levi

### 2024

- [Real-time Market Event Notifications: Plus500's Scalable Fanout Architecture](/wiki/talks/2024/04-2SLUiD4Xc1E.md) — Gal Bar
- [Stop using your ORM to manage your database schema](/wiki/talks/2024/13-PezOrCKBYEM.md) — Rotem Tamir
- [Chaos Engineering and How to Manage Data Stages in Large-Scale Complex Data Flow](/wiki/talks/2024/18-TMoIEX_0DiI.md) — Einat Orr
- [Why you should never use Local Storage](/wiki/talks/2024/52-uzNambAk9DU.md) — Ron Hagafny

### 2022

- [Behind the doors of key-value stores](/wiki/talks/2022/13-PuyuDvWhH4E.md) — Eran Gilad
- [Lessons learned from working with 2000 event-driven microservices](/wiki/talks/2022/21-MqRL2vwRlJg.md) — Natan Silnitsky
- [It’s time for relational databases to focus on developers](/wiki/talks/2022/31-4alePSc9DVg.md) — Shlomi Noach

### 2021

- [Everything You Always Wanted to Know About Data Mesh* (*But Were Afraid to Ask)](/wiki/talks/2021/13-VIJmFlkUVMU.md) — Erez Lotan
- [Immutable Rules: Git-like Commits for Data at S3 Scale](/wiki/talks/2021/15-ZeE-JxMZDLk.md) — Ariel Shaqed Scolnicov
- [Scale Up the Architecture - Divergence vs. Convergence](/wiki/talks/2021/16-OdcOH78KLaM.md) — Roni Cohen
- [Architecting for a Reasonable Future](/wiki/talks/2021/22-1_MDwZVh99o.md) — Tomer Gabel
- [דת האנליסט](/wiki/talks/2021/42-8FzwxGqYQzM.md) — Efrat Garber Aran
- [A Brief History of Data](/wiki/talks/2021/46-Tz9pbW8E4PE.md) — Josef Goldstein
- [Using Data Visualization to Fight COVID-19](/wiki/talks/2021/57-9K4ZulR_7Ew.md) — Gil Fink

### 2020

- [Keep your Logic Close and Your Data Closer - How to Share data Between Services](/wiki/talks/2020/05-GB1IXhqEn70.md) — Yonatan Maman
- [QnA: Successfully Working with Microservices Architectures](/wiki/talks/2020/16-xcI06LHG1k4.md)
- [QnA: Keep your Logic Close and Your Data Closer - How to Share data Between Services](/wiki/talks/2020/17-NmvK4pHUuaw.md)

### 2019

- [Strike gold (and avoid drowning) with streaming algorithms](/wiki/talks/2019/03-0HNr_cB8GEs.md) — Guy Smoilovsky
- [Breaking Down Our Billion User Reach with HyperLogLog](/wiki/talks/2019/05-uokr9WbYm10.md) — Daniel Avramson
- [Metorikku: spark ETL made super simple](/wiki/talks/2019/46-GicM1h9KVl4.md) — Liran Yogev
- [A scalable, available, searchable and near realtime system. but at what cost?](/wiki/talks/2019/53-_KQCLIwa5qM.md) — Tamar Rucham
- [Scaling Production data across Microservices @ Fiverr](/wiki/talks/2019/69-cZnlssdwG4Y.md) — Erik Ashepa

### 2018

- [How shit works: Time](/wiki/talks/2018/19-1rD--ADwX3I.md) — Tomer Gabel
- [How I built the fastest graph database on earth](/wiki/talks/2018/21-cAiK8GZdz3s.md) — Roi Lipman
- [Event Sourcing Scaling - Pay Less, Do More](/wiki/talks/2018/31-p0oe2BPl6zw.md) — Michael Feinstein
- [To DB or not to DB, or, Why Databases are like Religions](/wiki/talks/2018/37-iL8GUwvUqqw.md) — Amit Lichtenberg
- [After analyzing 30,000 SQL queries, these are the top mistakes developers make](/wiki/talks/2018/46-65yjjYfUPVE.md) — Tomer Shay Shimshi

### 2017

- [Redis Modules and The Joy of specificity](/wiki/talks/2017/06-_EUMawqEfyc.md) — Adam Lev Libfeld
- [Cross Region Data Replication - Design Considerations](/wiki/talks/2017/12-6q2nZq8mEfE.md) — Itai Friendinger
- [Orchestrator: MySQL high availability and management](/wiki/talks/2017/25-dd4p8V8C1Ak.md) — Shlomi Noach
- [Searching Billions of Documents with Redis](/wiki/talks/2017/29-tgDpQUiykjg.md) — Dvir Volk
- [An Abridged Guide to Event Sourcing](/wiki/talks/2017/57-AvRnY9pDmSw.md) — Tomer Gabel

### 2016

- [Digital Information Preservation](/wiki/talks/2016/07-YEPz_VmVcx0.md) — Ran Levi
- [Journey to the Realtime Analytics in Extreme Growth](/wiki/talks/2016/26-kuJ--_yWKYM.md) — Yulia Trakhtenberg
- [Rise of the (content) chat bots - how NLP, search and recommendations play together](/wiki/talks/2016/27-gB_1mJ58aDk.md) — Shaked Bar
- [Open Source / HebMorph - Hebrew made searchable](/wiki/talks/2016/33-v8w32wC6ppI.md) — Itamar Syn-Hershko

### 2015

- [The Hall of Shame](/wiki/talks/2015/07-Cu6YrySKX9U.md) — Multiple speakers
- [open source, Batyam - a simple, stronger, collaborative dashboard](/wiki/talks/2015/11-AzM1U8NmGV0.md) — Sella Rafaeli
- [Microservices and Event-Driven-Architecture with Clojure and Kafka](/wiki/talks/2015/16-fLLxGJNb8bY.md) — Nir Rubinstein

### 2014

- [Software Architecture](/wiki/talks/2014/09-HoiLV_6b_qg.md) — Yoav Abrahami
- [Scaling-out datastores and the CAP theorem](/wiki/talks/2014/10-78PApLdvOQo.md) — Yoav Abrahami
- [PostgreSQL + JSON -- the best of both worlds](/wiki/talks/2014/14-WUhM13j2aCk.md) — Hadar Davidovich
- [Open Source in Israel - re:dash](/wiki/talks/2014/24-41TgPVkmJqA.md) — Arik Fraimovich
- [Ignites - The query which is the peak of my career](/wiki/talks/2014/36-CuBmC5IfOy4.md) — Shlomi Noach

### 2013

- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami
- [Kenshoo and the GreenPlum](/wiki/talks/2013/24-hGF-Y1uFZyE.md) — Lior Harel
- [To provide & serve...content](/wiki/talks/2013/31-wle8Qghlzu0.md) — Royi Benyossef
