# Cloud Computing

AWS, multi-cloud strategies, serverless computing, and cloud cost optimization.

36 talks, 2013–2025.

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Overview

Cloud computing discussions in the Reversim community center around balancing scalability, architecture, and total cost of ownership. Speakers emphasize that while cloud adoption offers elastic resources and managed services, it also introduces hidden expenses like cross-availability-zone data transfers, expensive GPU hardware, and complex multi-region disaster recovery. To manage these systems effectively, teams rely on automation, open object storage, and specialized infrastructure patterns.

## Start here

- [Storing your data in the cloud: doing it right](/wiki/talks/2018/39-Lf4WULRsUQI.md) — Orit Wasserman (2018)
- [Future of Serverless](/wiki/talks/2017/09-GWQbnpFpSJc.md) — Yoav Abrahami (2017)
- [Micro Service - Mega Cost: Architectural Styles and Their Hidden Price Tags](/wiki/talks/2025/54-n53OrKRjHUI.md) — Devora Roth Goldshmidt (2025)

## How it changed over the years

Discussions on cloud computing have matured significantly from early adoption concerns to advanced operational optimization. In 2013 and 2014, talks focused on foundational cloud shifts, containerization, and the economics of big data in the cloud. By 2017 to 2019, the focus expanded to serverless architectures, multi-cloud platforms, and managing data lakes and GPU workloads at scale. Between 2021 and 2025, talks increasingly addressed cloud security, multi-architecture container optimization, infrastructure resilience, and the severe hidden financial costs of microservices.

## Themes

### Cloud Storage and Data Lakes

Architectural patterns for storing, versioning, and processing massive datasets efficiently using cloud object storage and open table formats.

- [Storing your data in the cloud: doing it right](/wiki/talks/2018/39-Lf4WULRsUQI.md) — Orit Wasserman (2018)
- [Immutable Rules: Git-like Commits for Data at S3 Scale](/wiki/talks/2021/15-ZeE-JxMZDLk.md) — Ariel Shaqed Scolnicov (2021)
- [Iceberg Lakehouses: Scaling Data & AI Without Breaking the Bank](/wiki/talks/2025/34-psiqrVjyurM.md) — Guy Gadon (2025)

### Serverless and Data Orchestration

Leveraging fully managed serverless infrastructure and event-driven patterns to run workflows without provisioning virtual machines.

- [Future of Serverless](/wiki/talks/2017/09-GWQbnpFpSJc.md) — Yoav Abrahami (2017)
- [From zero to hero in 30 minutes: Serverless GraphQL/React...](/wiki/talks/2017/50-aBnIeAk5Ua8.md) — Dafna Rosenblum (2017)
- [Orchestrating Data Workflows Using a Fully Serverless Architecture](/wiki/talks/2019/02-T7x4fC-9H9c.md) — Tomer Levi (2019)

### Cost Optimization and Architectural Economics

Evaluating the hidden financial price tags of distributed microservices, data transfer fees, and infrastructure scaling strategies.

- [Journey to the Realtime Analytics in Extreme Growth](/wiki/talks/2016/26-kuJ--_yWKYM.md) — Yulia Trakhtenberg (2016)
- [Event Sourcing Scaling - Pay Less, Do More](/wiki/talks/2018/31-p0oe2BPl6zw.md) — Michael Feinstein (2018)
- [Micro Service - Mega Cost: Architectural Styles and Their Hidden Price Tags](/wiki/talks/2025/54-n53OrKRjHUI.md) — Devora Roth Goldshmidt (2025)

### Cloud Resilience and Disaster Recovery

Designing high-availability systems, handling hardware unreliability, and building validated disaster recovery plans across regions.

- [Ensuring 100% uptime in the cloud of failing GPUs](/wiki/talks/2019/50-ap5QD9yeqss.md) — Jonatan Bien (2019)
- [Designing for production: Stability patterns and antipatterns](/wiki/talks/2022/23-zX8kXNW0Vn0.md) — Amir Belgi (2022)
- [Building Resilience: A Journey of Crafting and Validating Our DR Plan](/wiki/talks/2024/54-wY3GHppd4l0.md) — Yedidya Schwartz (2024)

### Containerization and Multi-Architecture Builds

Optimizing containers, hypervisors, and multi-architecture builds to leverage cost-effective ARM instances and cloud platforms.

- [A Hypervisor, a container and a zeroVm were sitting in a restaurant](/wiki/talks/2014/51-DtspTq7yFPk.md) — Dor Laor (2014)
- [Tips for Building Multi-Architecture Containers](/wiki/talks/2024/15-QjYo8eJj0tg.md) — Nati Cohen (2024)
- [Turbocharge your kubernetes cluster with Operators](/wiki/talks/2024/48-kwACp1K_yrQ.md) — Gil Bahat (2024)

## Different views

- While some talks advocate for breaking applications into distributed microservices across multiple clouds or availability zones for flexibility, others warn that this approach introduces severe hidden costs such as cross-AZ network traffic and complex infrastructure management. [2013: Big data in the cloud](/wiki/talks/2013/10-JyyBuDN6Qn0.md) [2013: HTML5 APIs For Modern Web Apps](/wiki/talks/2013/01-p12xEOD4d5w.md) [2025: Micro Service - Mega Cost: Architectural Styles and Their Hidden Price Tags](/wiki/talks/2025/54-n53OrKRjHUI.md)

## Related topics

[Architecture](/wiki/topics/architecture.md), [DevOps](/wiki/topics/devops.md), [Scalability](/wiki/topics/scalability.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Infrastructure](/wiki/topics/infrastructure.md)

## All talks

### 2025

- [Iceberg Lakehouses: Scaling Data & AI Without Breaking the Bank](/wiki/talks/2025/34-psiqrVjyurM.md) — Guy Gadon
- [Micro Service - Mega Cost: Architectural Styles and Their Hidden Price Tags](/wiki/talks/2025/54-n53OrKRjHUI.md) — Devora Roth Goldshmidt

### 2024

- [Tips for Building Multi-Architecture Containers](/wiki/talks/2024/15-QjYo8eJj0tg.md) — Nati Cohen
- [How to generate text without generation?](/wiki/talks/2024/38-OB6cih-UDI8.md) — Nitzan Cohen
- [Turbocharge your kubernetes cluster with Operators](/wiki/talks/2024/48-kwACp1K_yrQ.md) — Gil Bahat
- [Building Resilience: A Journey of Crafting and Validating Our DR Plan](/wiki/talks/2024/54-wY3GHppd4l0.md) — Yedidya Schwartz

### 2022

- [Designing for production: Stability patterns and antipatterns](/wiki/talks/2022/23-zX8kXNW0Vn0.md) — Amir Belgi
- [What the Premier League can teach us about Zero Trust Security](/wiki/talks/2022/33-YSC6mVUx25w.md) — Michal Davidson
- [Handling the (Ground) Truth in the Fraud Detection domain](/wiki/talks/2022/50-S2NmneEGq_0.md) — Amir Dolev

### 2021

- [Immutable Rules: Git-like Commits for Data at S3 Scale](/wiki/talks/2021/15-ZeE-JxMZDLk.md) — Ariel Shaqed Scolnicov
- [Breaking Out of CI Environments](/wiki/talks/2021/27-Y-LCKNytF1k.md) — Rotem Bar & Omer Gil
- [Edge Security in Untrusted Environments](/wiki/talks/2021/28-ItmGvSG3juc.md) — Issac Goldstand

### 2020

- [Bizzabo Transformation During COVID-19](/wiki/talks/2020/15-tT99auaS0jE.md) — Boaz Katz & Chen Salmon

### 2019

- [Orchestrating Data Workflows Using a Fully Serverless Architecture](/wiki/talks/2019/02-T7x4fC-9H9c.md) — Tomer Levi
- [Public Cloud vs Private Data Center deployments](/wiki/talks/2019/25-2LcRJd3Mq5E.md) — Benny Schnaider
- [Ensuring 100% uptime in the cloud of failing GPUs](/wiki/talks/2019/50-ap5QD9yeqss.md) — Jonatan Bien
- [How TMA* Addresses Performance Analysis Challenges through the IceLake Processor](/wiki/talks/2019/51-NabAgEgopLs.md) — Ahmad Yasin
- [You don’t have a production environment](/wiki/talks/2019/67-FEMf2prhZ-4.md) — Avishai Ish Shalom

### 2018

- [Event Sourcing Scaling - Pay Less, Do More](/wiki/talks/2018/31-p0oe2BPl6zw.md) — Michael Feinstein
- [Storing your data in the cloud: doing it right](/wiki/talks/2018/39-Lf4WULRsUQI.md) — Orit Wasserman
- [The Hall of shame](/wiki/talks/2018/40-UfvrBBLLmUQ.md) — Sohar Sacks & Ido Viron

### 2017

- [Future of Serverless](/wiki/talks/2017/09-GWQbnpFpSJc.md) — Yoav Abrahami
- [From zero to hero in 30 minutes: Serverless GraphQL/React...](/wiki/talks/2017/50-aBnIeAk5Ua8.md) — Dafna Rosenblum
- [Building a Product That Both Your Grandma and Chuck Norris Can Use](/wiki/talks/2017/55-H_AnSGHh8YI.md) — Eynav Dagan
- [The Hall of Shame](/wiki/talks/2017/60-wC_GIP_C4fc.md)

### 2016

- [The way to unified CI/CD using Ansible](/wiki/talks/2016/20-AT1M_MDDJKo.md) — Hadar Davidovich
- [Journey to the Realtime Analytics in Extreme Growth](/wiki/talks/2016/26-kuJ--_yWKYM.md) — Yulia Trakhtenberg
- [Cloud Patterns](/wiki/talks/2016/29-fQjshljdEdA.md) — Tamir Dresher

### 2015

- [The Hall of Shame](/wiki/talks/2015/07-Cu6YrySKX9U.md) — Multiple speakers
- [Scaling with microservices architecture and multi-cloud platforms](/wiki/talks/2015/23-AKuCYI7pKt0.md) — Aviran Mordo

### 2014

- [Open Source in Israel - Celestial](/wiki/talks/2014/17-h02GppHlZQg.md) — Ronen Narkis
- [Open Source in Israel - Tipa.li](/wiki/talks/2014/22-hiKA9ZnH62w.md) — Nir Yariv
- [Open Source in Israel - The making of a new open OS](/wiki/talks/2014/23-oOQ0XQZK0WY.md) — Dor Laor
- [A Hypervisor, a container and a zeroVm were sitting in a restaurant](/wiki/talks/2014/51-DtspTq7yFPk.md) — Dor Laor

### 2013

- [HTML5 APIs For Modern Web Apps](/wiki/talks/2013/01-p12xEOD4d5w.md) — Ido Green
- [Big data in the cloud](/wiki/talks/2013/10-JyyBuDN6Qn0.md) — Nati Shalom
