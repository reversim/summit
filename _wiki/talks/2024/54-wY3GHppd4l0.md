# Building Resilience: A Journey of Crafting and Validating Our DR Plan

- Speaker: [Yedidya Schwartz](/wiki/speakers/yedidya-schwartz.md)
- Event: [Reversim Summit 2024](/wiki/years/2024.md)
- Video: https://www.youtube.com/watch?v=wY3GHppd4l0
- Transcript: [/transcripts/2024/54-wY3GHppd4l0.md](/transcripts/2024/54-wY3GHppd4l0.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Cloud Computing](/wiki/topics/cloud.md), [DevOps](/wiki/topics/devops.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Architecture](/wiki/topics/architecture.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the practical journey of designing, building, and validating a Disaster Recovery Plan (DRP) for a high-scale startup. The speaker details a seven-step methodology starting from business impact analysis and defining Recovery Point and Time Objectives to technical implementation using Terraform and managing AWS regional constraints. The audience learns how to balance the cost and complexity of multi-region architectures while ensuring system resilience.

## Key points

- [3:24](https://www.youtube.com/watch?v=wY3GHppd4l0&t=204s) The first step of building a DRP is analyzing business impact and identifying potential disasters such as regional outages or security breaches.
- [5:31](https://www.youtube.com/watch?v=wY3GHppd4l0&t=331s) Teams must define Recovery Point Objective (RPO) and Recovery Time Objective (RTO) targets, balancing financial costs against acceptable downtime and data loss.
- [8:50](https://www.youtube.com/watch?v=wY3GHppd4l0&t=530s) DRP architectural strategies range from active-active setups to backup-and-restore and pilot light approaches depending on budget and recovery speed needs.
- [12:03](https://www.youtube.com/watch?v=wY3GHppd4l0&t=723s) Stateful components like PostgreSQL databases require cross-region replicas to meet strict RPO requirements.
- [16:19](https://www.youtube.com/watch?v=wY3GHppd4l0&t=979s) Global cloud services often rely on regional control planes, meaning developers must consider service limitations when designing for disaster recovery.
- [19:37](https://www.youtube.com/watch?v=wY3GHppd4l0&t=1177s) Infrastructure-as-code tools like Terraform help automate multi-region environments by using modular configurations and deployment flags.
- [21:56](https://www.youtube.com/watch?v=wY3GHppd4l0&t=1316s) Testing the DRP execution plan on staging environments or new customer setups is critical before facing a real production outage.
- [25:10](https://www.youtube.com/watch?v=wY3GHppd4l0&t=1510s) Chaos engineering and resilience testing tools help validate system stability against smaller, non-catastrophic failures.

## Takeaways

- Define clear RPO and RTO metrics aligned with business agreements before writing any disaster recovery code.
- Evaluate cloud service control plane limitations to avoid unexpected single points of failure during regional outages.
- Maintain thorough documentation of the DRP execution steps so that team members can operate it smoothly under pressure.

## Questions this talk answers

- How do you choose between active-active and pilot-light disaster recovery architectures for a startup budget?
- What is the difference between data plane and control plane operations when designing multi-region cloud systems?
- How can you maintain and test a disaster recovery environment so it doesn't become stale over time?

## Technologies

AWS, Terraform, PostgreSQL, Redis, Kubernetes, Docker

## Tags

aws, cloud architecture, devops, disaster recovery, high availability, infrastructure as code, resilience
