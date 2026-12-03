# Data Engineering

ETL pipelines, data lakes, data warehousing, and stream processing.

31 talks, 2013–2025.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community views data engineering as a critical discipline that evolves alongside enterprise scaling, transforming simple scripts into complex, reliable data platforms. Main ideas center on managing massive data volumes economically, moving beyond batch processing to low-latency streaming architectures, and treating data as a first-class product with robust governance. Key lessons emphasize that distributed systems introduce leaky abstractions and failure modes like data skew, making architectural choices crucial for long-term scalability.

## Start here

- [Kenshoo and the GreenPlum](/wiki/talks/2013/24-hGF-Y1uFZyE.md) — Lior Harel (2013)
- [Orchestrating Data Workflows Using a Fully Serverless Architecture](/wiki/talks/2019/02-T7x4fC-9H9c.md) — Tomer Levi (2019)
- [A Brief History of Data](/wiki/talks/2021/46-Tz9pbW8E4PE.md) — Josef Goldstein (2021)

## How it changed over the years

In 2013, talks focused on early cloud migrations, massively parallel processing (MPP) columnar databases, and introducing real-time streaming frameworks like Storm and Hadoop. By 2014 through 2019, discussions shifted toward Apache Spark pipelines, data flow orchestration, serverless architecture, and probabilistic streaming algorithms like HyperLogLog to handle big data constraints. In 2021 and beyond, the focus matured into organizational and architectural paradigms such as data mesh, Git-like version control for data lakes, and modern open table formats for cost-effective data and AI scaling.

## Themes

### Stream Processing and Real-Time Analytics

Building low-latency processing pipelines using distributed frameworks, message brokers, and streaming architectures.

- [Introduction to Storm](/wiki/talks/2013/25-vutizEzkGFY.md) — Shay Elkin (2013)
- [Streaming BI](/wiki/talks/2013/29-Yo5EKwpGLto.md) — Haggai Sachar (2013)
- [Strike gold (and avoid drowning) with streaming algorithms](/wiki/talks/2019/03-0HNr_cB8GEs.md) — Guy Smoilovsky (2019)
- [Massive Scale Anomaly Detection Framework](/wiki/talks/2019/43-YxRNT_8yeFc.md) — Uri Silberstein & Guy Gerson (2019)

### Data Architecture and Storage Scaling

Managing massive datasets, selecting appropriate databases or data warehouses, and evolving data lakes with version control.

- [Big data in the cloud](/wiki/talks/2013/10-JyyBuDN6Qn0.md) — Nati Shalom (2013)
- [Kenshoo and the GreenPlum](/wiki/talks/2013/24-hGF-Y1uFZyE.md) — Lior Harel (2013)
- [To DB or not to DB, or, Why Databases are like Religions](/wiki/talks/2018/37-iL8GUwvUqqw.md) — Amit Lichtenberg (2018)
- [Immutable Rules: Git-like Commits for Data at S3 Scale](/wiki/talks/2021/15-ZeE-JxMZDLk.md) — Ariel Shaqed Scolnicov (2021)
- [Iceberg Lakehouses: Scaling Data & AI Without Breaking the Bank](/wiki/talks/2025/34-psiqrVjyurM.md) — Guy Gadon (2025)

### Pipelines, Orchestration, and ETL

Automating, orchestrating, and simplifying data workflows and Spark-based ETL jobs across distributed environments.

- [River - A data flow management infrastructure](/wiki/talks/2013/28-EzsckTggDiM.md) — Harel Ben Attia (2013)
- [Graph computation framework for SPARK](/wiki/talks/2017/39-ariZeH1QUZA.md) — Elior Malul (2017)
- [Orchestrating Data Workflows Using a Fully Serverless Architecture](/wiki/talks/2019/02-T7x4fC-9H9c.md) — Tomer Levi (2019)
- [Metorikku: spark ETL made super simple](/wiki/talks/2019/46-GicM1h9KVl4.md) — Liran Yogev (2019)

### Organizational Paradigms and Governance

Transitioning from centralized monolithic data architectures to decentralized domain-driven data mesh models.

- [Everything You Always Wanted to Know About Data Mesh* (*But Were Afraid to Ask)](/wiki/talks/2021/13-VIJmFlkUVMU.md) — Erez Lotan (2021)
- [A Brief History of Data](/wiki/talks/2021/46-Tz9pbW8E4PE.md) — Josef Goldstein (2021)

## Different views

- Disagreement on framework selection for massive parallel processing, with one team choosing a commercial MPP columnar database over Hadoop for operational simplicity and standard SQL, while others lean toward distributed open-source frameworks like Hadoop or Spark. [2013: Kenshoo and the GreenPlum](/wiki/talks/2013/24-hGF-Y1uFZyE.md) [2013: Introduction to Storm](/wiki/talks/2013/25-vutizEzkGFY.md)

## Related topics

[Distributed Systems](/wiki/topics/distributed-systems.md), [Cloud Computing](/wiki/topics/cloud.md), [Databases](/wiki/topics/databases.md), [Infrastructure](/wiki/topics/infrastructure.md)

## All talks

### 2025

- [When Labels Are Missing: Building ML Pipelines Without Annotated Data](/wiki/talks/2025/25-eQRWhX4ou2U.md) — Amit Avni Yaccobi
- [Iceberg Lakehouses: Scaling Data & AI Without Breaking the Bank](/wiki/talks/2025/34-psiqrVjyurM.md) — Guy Gadon

### 2024

- [Chaos Engineering and How to Manage Data Stages in Large-Scale Complex Data Flow](/wiki/talks/2024/18-TMoIEX_0DiI.md) — Einat Orr

### 2022

- [Stop Labelling Everything! How Self-Supervision Can Reduce Labelling Costs](/wiki/talks/2022/43-TQ5UuIphdSg.md) — Shira Navot

### 2021

- [Everything You Always Wanted to Know About Data Mesh* (*But Were Afraid to Ask)](/wiki/talks/2021/13-VIJmFlkUVMU.md) — Erez Lotan
- [Immutable Rules: Git-like Commits for Data at S3 Scale](/wiki/talks/2021/15-ZeE-JxMZDLk.md) — Ariel Shaqed Scolnicov
- [Quality Over Quantity - The Secret Behind Active Learning](/wiki/talks/2021/33-wlRLI1J-nFs.md) — Sivan Biham
- [A Brief History of Data](/wiki/talks/2021/46-Tz9pbW8E4PE.md) — Josef Goldstein

### 2019

- [Orchestrating Data Workflows Using a Fully Serverless Architecture](/wiki/talks/2019/02-T7x4fC-9H9c.md) — Tomer Levi
- [Strike gold (and avoid drowning) with streaming algorithms](/wiki/talks/2019/03-0HNr_cB8GEs.md) — Guy Smoilovsky
- [Breaking Down Our Billion User Reach with HyperLogLog](/wiki/talks/2019/05-uokr9WbYm10.md) — Daniel Avramson
- [Data Driven - I don't think it means what you think it means](/wiki/talks/2019/37-lq6lvIkA5VM.md) — Erez Lotan
- [Massive Scale Anomaly Detection Framework](/wiki/talks/2019/43-YxRNT_8yeFc.md) — Uri Silberstein & Guy Gerson
- [Metorikku: spark ETL made super simple](/wiki/talks/2019/46-GicM1h9KVl4.md) — Liran Yogev

### 2018

- [Reversim Summit 2018 Clip](/wiki/talks/2018/01-65muE6zmWPU.md)
- [The magic of distributed systems: when it all breaks and why](/wiki/talks/2018/03-iLZo2G_3C_Q.md) — Holden Karau
- [To DB or not to DB, or, Why Databases are like Religions](/wiki/talks/2018/37-iL8GUwvUqqw.md) — Amit Lichtenberg

### 2017

- [Digital Culture/Clutter](/wiki/talks/2017/02-EYLqAQN4lOU.md) — Sheizaf Rafaeli
- [Detection of malicious footprints in large scale DNS traffic](/wiki/talks/2017/37-Ni0o7uhpTfQ.md) — Ada Sharoni
- [Graph computation framework for SPARK](/wiki/talks/2017/39-ariZeH1QUZA.md) — Elior Malul
- [איך באג בשער של החניון של הקלפי כמעט עלה לאבי גבאי בפריימריז](/wiki/talks/2017/56-md8uf3Yo5h8.md) — Itai Friendinger

### 2016

- [Anomaly detection in big data sets](/wiki/talks/2016/57-dedGFA5WGNE.md) — David Gruzman

### 2015

- [Power Trip with a Power Drill - Monitoring distributed systems with Riemann](/wiki/talks/2015/17-3yVEeIyTHHE.md) — Itai Frenkel
- [Interactive Deep Analytics Dashboard](/wiki/talks/2015/26-klVngDBpceU.md) — Yaniv Shalev

### 2014

- [Taboola's experience with Apache Spark](/wiki/talks/2014/08-vtNecC94nb8.md) — Tal Sliwowicz
- [Automating Machine Learning from Lab to Production](/wiki/talks/2014/56-nySEJG0ojYE.md) — Ofer Ron

### 2013

- [Big data in the cloud](/wiki/talks/2013/10-JyyBuDN6Qn0.md) — Nati Shalom
- [Kenshoo and the GreenPlum](/wiki/talks/2013/24-hGF-Y1uFZyE.md) — Lior Harel
- [Introduction to Storm](/wiki/talks/2013/25-vutizEzkGFY.md) — Shay Elkin
- [River - A data flow management infrastructure](/wiki/talks/2013/28-EzsckTggDiM.md) — Harel Ben Attia
- [Streaming BI](/wiki/talks/2013/29-Yo5EKwpGLto.md) — Haggai Sachar
