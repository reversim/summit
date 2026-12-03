# Databases

SQL, NoSQL, database design, data persistence, and query optimization.

53 talks, 2013–2025.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community has extensively explored databases, data persistence, and architecture across more than a decade of talks. A central theme is that choosing and managing data stores requires balancing performance, consistency, and operational complexity. Engineers frequently highlight the trade-offs between traditional relational databases, NoSQL stores, and distributed systems, noting that no single database solves every use case and that premature abstractions often lead to production incidents.

## Start here

- [PostgreSQL + JSON -- the best of both worlds](/wiki/talks/2014/14-WUhM13j2aCk.md) — Hadar Davidovitch (2014)
- [An Abridged Guide to Event Sourcing](/wiki/talks/2017/57-AvRnY9pDmSw.md) — Tomer Gabel (2017)
- [A Brief History of Data](/wiki/talks/2021/46-Tz9pbW8E4PE.md) — Josef Goldstein (2021)

## How it changed over the years

In 2013, talks focused on foundational scaling challenges, monolithic architectures, and transitioning to relational key-value storage or massively parallel processing data warehouses. By 2014 and 2017, the discourse expanded into the CAP theorem, PostgreSQL JSON capabilities, event sourcing, and custom database modules like Redis extensions. The 2019 to 2021 period emphasized microservices data distribution, streaming algorithms, data meshes, and object-storage version control. By 2024 and 2025, discussions matured into declarative database schema management, open table formats like Iceberg, advanced vector search, and consensus systems.

## Themes

### Relational Databases & Schema Management

Explores scaling, optimizing, and managing schema changes in relational databases like PostgreSQL and MySQL.

- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami (2013)
- [PostgreSQL + JSON -- the best of both worlds](/wiki/talks/2014/14-WUhM13j2aCk.md) — Hadar Davidovitch (2014)
- [Journey to the Realtime Analytics in Extreme Growth](/wiki/talks/2016/26-kuJ--_yWKYM.md) — Yulia Trakhtenberg (2016)
- [Orchestrator: MySQL high availability and management](/wiki/talks/2017/25-dd4p8V8C1Ak.md) — Shlomi Noach (2017)
- [After analyzing 30,000 SQL queries, these are the top mistakes developers make](/wiki/talks/2018/46-65yjjYfUPVE.md) — Tomer Shay Shimshi (2018)
- [It’s time for relational databases to focus on developers](/wiki/talks/2022/31-4alePSc9DVg.md) — Shlomi Noach (2022)
- [Stop using your ORM to manage your database schema](/wiki/talks/2024/13-PezOrCKBYEM.md) — Rotem Tamir (2024)

### Distributed Systems & NoSQL Data Stores

Covers the complexities of distributed databases, CAP theorem trade-offs, consistency models, and alternative data stores.

- [Scaling-out datastores and the CAP theorem](/wiki/talks/2014/10-78PApLdvOQo.md) — Yoav Abrahami (2014)
- [Cross Region Data Replication - Design Considerations](/wiki/talks/2017/12-6q2nZq8mEfE.md) — Itai Friendinger (2017)
- [To DB or not to DB, or, Why Databases are like Religions](/wiki/talks/2018/37-iL8GUwvUqqw.md) — Amit Lichtenberg (2018)
- [A scalable, available, searchable and near realtime system. but at what cost?](/wiki/talks/2019/53-_KQCLIwa5qM.md) — Tamar Rucham (2019)
- [Consensus: Quorum, Minority Quorum, Administered Quorum, and Beyond](/wiki/talks/2025/02-DWC1tqvPNJQ.md) — Shlomi Noach (2025)

### Event Sourcing & Event-Driven Architecture

Examines storing immutable facts, CQRS patterns, and handling state synchronization across microservices.

- [An Abridged Guide to Event Sourcing](/wiki/talks/2017/57-AvRnY9pDmSw.md) — Tomer Gabel (2017)
- [How shit works: Time](/wiki/talks/2018/19-1rD--ADwX3I.md) — Tomer Gabel (2018)
- [Event Sourcing Scaling - Pay Less, Do More](/wiki/talks/2018/31-p0oe2BPl6zw.md) — Michael Feinstein (2018)
- [Scaling Production data across Microservices @ Fiverr](/wiki/talks/2019/69-cZnlssdwG4Y.md) — Erik Ashepa (2019)
- [QnA: Successfully Working with Microservices Architectures](/wiki/talks/2020/16-xcI06LHG1k4.md) (2020)
- [Lessons learned from working with 2000 event-driven microservices](/wiki/talks/2022/21-MqRL2vwRlJg.md) — Natan Silnitsky (2022)

### Big Data, Lakehouses & Analytics

Discusses massively parallel processing databases, streaming algorithms, Spark ETL pipelines, and modern cloud data lakes.

- [Kenshoo and the GreenPlum](/wiki/talks/2013/24-hGF-Y1uFZyE.md) — Lior Harel (2013)
- [Strike gold (and avoid drowning) with streaming algorithms](/wiki/talks/2019/03-0HNr_cB8GEs.md) — Guy Smoilovsky (2019)
- [Breaking Down Our Billion User Reach with HyperLogLog](/wiki/talks/2019/05-uokr9WbYm10.md) — Daniel Avramson (2019)
- [Metorikku: spark ETL made super simple](/wiki/talks/2019/46-GicM1h9KVl4.md) — Liran Yogev (2019)
- [Immutable Rules: Git-like Commits for Data at S3 Scale](/wiki/talks/2021/15-ZeE-JxMZDLk.md) — Ariel Shaqed Scolnicov (2021)
- [Iceberg Lakehouses: Scaling Data & AI Without Breaking the Bank](/wiki/talks/2025/34-psiqrVjyurM.md) — Guy Gadon (2025)

### Search, Indexing & Caching

Focuses on extending key-value stores with custom search modules, text morphology, and vector retrieval.

- [Rise of the (content) chat bots - how NLP, search and recommendations play together](/wiki/talks/2016/27-gB_1mJ58aDk.md) — Shaked Bar (2016)
- [Open Source / HebMorph - Hebrew made searchable](/wiki/talks/2016/33-v8w32wC6ppI.md) — Itamar Syn-Hershko (2016)
- [Redis Modules and The Joy of specificity](/wiki/talks/2017/06-_EUMawqEfyc.md) — Adam Lev Libfeld (2017)
- [Searching Billions of Documents with Redis](/wiki/talks/2017/29-tgDpQUiykjg.md) — Dvir Volk (2017)
- [Beyond Vector Similarity - Making Your Search Smarter](/wiki/talks/2025/26-eKydsQc6UbM.md) — Guy Wiener (2025)

## Different views

- Some talks recommend using relational databases as high-performance key-value stores or document stores using JSON, while others advocate for specialized NoSQL distributed databases like Cassandra for scale. [2013: Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) [2014: PostgreSQL + JSON -- the best of both worlds](/wiki/talks/2014/14-WUhM13j2aCk.md) [2019: A scalable, available, searchable and near realtime system. but at what cost?](/wiki/talks/2019/53-_KQCLIwa5qM.md)
- Certain speakers warn against using ORMs to manage database schemas and recommend separate declarative infrastructure tooling, whereas others discuss integrating ORMs into data access layers. [2024: Stop using your ORM to manage your database schema](/wiki/talks/2024/13-PezOrCKBYEM.md) [2025: Dali's DAL - Designing a Data Access Layer Like an Artist](/wiki/talks/2025/55-_yV5t-lLlmU.md)

## Related topics

[Architecture](/wiki/topics/architecture.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Scalability](/wiki/topics/scalability.md), [Microservices](/wiki/topics/microservices.md), [Data Engineering](/wiki/topics/data-engineering.md)

## All talks

### 2025

- [Consensus: Quorum, Minority Quorum, Administered Quorum, and Beyond](/wiki/talks/2025/02-DWC1tqvPNJQ.md) — Shlomi Noach
- [Beyond Vector Similarity - Making Your Search Smarter](/wiki/talks/2025/26-eKydsQc6UbM.md) — Guy Wiener
- [Iceberg Lakehouses: Scaling Data & AI Without Breaking the Bank](/wiki/talks/2025/34-psiqrVjyurM.md) — Guy Gadon
- [Uncovering My Holocaust Legacy: Using LLMs for Historical Exploration](/wiki/talks/2025/48-iclyuci2P4A.md) — Dean Langsam
- [Curiosity Driven Development](/wiki/talks/2025/50-a2djnPt4gsY.md) — Gwen Shapira
- [Dali's DAL - Designing a Data Access Layer Like an Artist](/wiki/talks/2025/55-_yV5t-lLlmU.md) — Inbal Levy

### 2024

- [Real-time Market Event Notifications: Plus500's Scalable Fanout Architecture](/wiki/talks/2024/04-2SLUiD4Xc1E.md) — Gal Barak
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

- [Digital Information Preservation](/wiki/talks/2016/07-YEPz_VmVcx0.md) — Ran Levy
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
- [PostgreSQL + JSON -- the best of both worlds](/wiki/talks/2014/14-WUhM13j2aCk.md) — Hadar Davidovitch
- [Open Source in Israel - re:dash](/wiki/talks/2014/24-41TgPVkmJqA.md) — Arik Fraimovitch
- [Ignites - The query which is the peak of my career](/wiki/talks/2014/36-CuBmC5IfOy4.md) — Shlomi Noach

### 2013

- [Building a web infrastructure for 10M user](/wiki/talks/2013/18-C5XRptocF90.md) — Yoav Abrahami
- [Kenshoo and the GreenPlum](/wiki/talks/2013/24-hGF-Y1uFZyE.md) — Lior Harel
- [To provide & serve...content](/wiki/talks/2013/31-wle8Qghlzu0.md) — Roy Benyosef
