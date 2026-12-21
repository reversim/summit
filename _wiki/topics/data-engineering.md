# Data Engineering

ETL pipelines, data lakes, data warehousing, and stream processing.

33 talks, 2013–2026.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

The Reversim community views data engineering as a critical foundation for modern analytics, machine learning, and business intelligence, evolving from basic batch scripts into complex distributed architectures. Across the years, engineers have grappled with the massive scale of data, high storage and computational costs, and the operational friction of managing data workflows. The main lessons emphasize that no single database or tool fits every use case, that data quality and smart sampling outweigh sheer data volume, and that robust automation, monitoring, and version control are essential to prevent catastrophic production failures.

## Start here

- [Streaming BI](/wiki/talks/2013/29-Yo5EKwpGLto.md) — Haggai Sachar (2013)
- [A Brief History of Data](/wiki/talks/2021/46-Tz9pbW8E4PE.md) — Josef Goldstein (2021)
- [Chaos Engineering and How to Manage Data Stages in Large-Scale Complex Data Flow](/wiki/talks/2024/18-TMoIEX_0DiI.md) — Einat Orr (2024)

## How it changed over the years

In 2013, talks focused on early cloud big data adoption, massive parallel processing, and real-time streaming frameworks like Storm. By 2014 and 2015, the focus shifted to Apache Spark, in-memory data processing, and monitoring distributed event streams. The years 2017 to 2019 saw a rise in custom graph frameworks, streaming algorithms, probabilistic data structures like HyperLogLog, and simplified ETL libraries. In 2021 and 2022, discussions matured into architectural shifts like data mesh, data lakes with Git-like version control, and self-supervised learning to reduce labeling costs. By 2024 to 2026, concerns shifted toward lakehouse optimizations, ice-cold storage, chaos engineering, and rigorous Generative AI evaluation frameworks.

## Themes

### Distributed Stream Processing and Real-Time Analytics

Techniques and frameworks for processing massive data streams with low latency using tools like Storm, Kafka, and streaming algorithms.

- [Introduction to Storm](/wiki/talks/2013/25-vutizEzkGFY.md) — Shay Elkin (2013)
- [Streaming BI](/wiki/talks/2013/29-Yo5EKwpGLto.md) — Haggai Sachar (2013)
- [Power Trip with a Power Drill - Monitoring distributed systems with Riemann](/wiki/talks/2015/17-3yVEeIyTHHE.md) — Itai Frenkel (2015)
- [Strike gold (and avoid drowning) with streaming algorithms](/wiki/talks/2019/03-0HNr_cB8GEs.md) — Guy Smoilovsky (2019)
- [Breaking Down Our Billion User Reach with HyperLogLog](/wiki/talks/2019/05-uokr9WbYm10.md) — Daniel Avramson (2019)
- [Massive Scale Anomaly Detection Framework](/wiki/talks/2019/43-YxRNT_8yeFc.md) — Uri Silberstein & Guy Gerson (2019)

### Data Architecture, Warehousing, and Scale

Architectural strategies including cloud adoption, massively parallel processing databases, data lakes, and modern open table formats.

- [Big data in the cloud](/wiki/talks/2013/10-JyyBuDN6Qn0.md) — Nati Shalom (2013)
- [Kenshoo and the GreenPlum](/wiki/talks/2013/24-hGF-Y1uFZyE.md) — Lior Harel (2013)
- [To DB or not to DB, or, Why Databases are like Religions](/wiki/talks/2018/37-iL8GUwvUqqw.md) — Amit Lichtenberg (2018)
- [Immutable Rules: Git-like Commits for Data at S3 Scale](/wiki/talks/2021/15-ZeE-JxMZDLk.md) — Ariel Shaqed Scolnicov (2021)
- [A Brief History of Data](/wiki/talks/2021/46-Tz9pbW8E4PE.md) — Josef Goldstein (2021)
- [Iceberg Lakehouses: Scaling Data & AI Without Breaking the Bank](/wiki/talks/2025/34-psiqrVjyurM.md) — Guy Gadon (2025)

### Data Pipelines, Orchestration, and Governance

Building, automating, and version-controlling data workflows, custom graph frameworks, and decentralizing data via data mesh.

- [River - A data flow management infrastructure](/wiki/talks/2013/28-EzsckTggDiM.md) — Harel Ben Attia (2013)
- [Taboola's experience with Apache Spark](/wiki/talks/2014/08-vtNecC94nb8.md) — Tal Sliwowicz (2014)
- [Graph computation framework for SPARK](/wiki/talks/2017/39-ariZeH1QUZA.md) — Elior Malul (2017)
- [Orchestrating Data Workflows Using a Fully Serverless Architecture](/wiki/talks/2019/02-T7x4fC-9H9c.md) — Tomer Levi (2019)
- [Metorikku: spark ETL made super simple](/wiki/talks/2019/46-GicM1h9KVl4.md) — Liran Yogev (2019)
- [Everything You Always Wanted to Know About Data Mesh* (*But Were Afraid to Ask)](/wiki/talks/2021/13-VIJmFlkUVMU.md) — Erez Lotan (2021)
- [Chaos Engineering and How to Manage Data Stages in Large-Scale Complex Data Flow](/wiki/talks/2024/18-TMoIEX_0DiI.md) — Einat Orr (2024)

### Data Quality and Smart Learning Strategies

Approaches to handle missing annotations, active learning, and probabilistic data selection to optimize training and reduce labeling costs.

- [Automating Machine Learning from Lab to Production](/wiki/talks/2014/56-nySEJG0ojYE.md) — Ofer Ron (2014)
- [Anomaly detection in big data sets](/wiki/talks/2016/57-dedGFA5WGNE.md) — David Gruzman (2016)
- [Quality Over Quantity - The Secret Behind Active Learning](/wiki/talks/2021/33-wlRLI1J-nFs.md) — Sivan Biham (2021)
- [Stop Labelling Everything! How Self-Supervision Can Reduce Labelling Costs](/wiki/talks/2022/43-TQ5UuIphdSg.md) — Shira Navot (2022)
- [When Labels Are Missing: Building ML Pipelines Without Annotated Data](/wiki/talks/2025/25-eQRWhX4ou2U.md) — Amit Avni Yaccobi (2025)

## Related topics

[Architecture](/wiki/topics/architecture.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Databases](/wiki/topics/databases.md), [Machine Learning](/wiki/topics/machine-learning.md), [Infrastructure](/wiki/topics/infrastructure.md)

## All talks

### 2026

- [Would You Let an LLM Close a Highway? Evaluating GenAI Road Closures at Waze](/wiki/talks/2026/10-3QaUe-DHi1M.md) — Lital Goldhaber Hana
- [A Cellist's Path: Three Bets on the Space Between Fields](/wiki/talks/2026/31-r7yCcJ69B1Q.md) — Neta Maimon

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
