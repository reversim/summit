# Turbocharge your kubernetes cluster with Operators

- Speaker: [Gil Bahat](/wiki/speakers/gil-bahat.md)
- Event: [Reversim Summit 2024](/wiki/years/2024.md)
- Video: https://www.youtube.com/watch?v=kwACp1K_yrQ
- Transcript: [/transcripts/2024/48-kwACp1K_yrQ.md](/transcripts/2024/48-kwACp1K_yrQ.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Infrastructure](/wiki/topics/infrastructure.md), [DevOps](/wiki/topics/devops.md), [Cloud Computing](/wiki/topics/cloud.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explains what Kubernetes operators are, how they work under the hood, and when it is appropriate to build them. By examining custom resources, APIs, and client libraries, the speaker demonstrates how operators extend Kubernetes naturally. The talk also explores real-world examples like tenant provisioning, message queue management, and cluster auto-scaling. Ultimately, listeners learn how to evaluate whether an operator fits their architectural needs, especially for day-two operations.

## Key points

- [3:32](https://www.youtube.com/watch?v=kwACp1K_yrQ&t=212s) The speaker introduces the agenda, which includes diving into Kubernetes resources, APIs, and custom resource extensions.
- [4:54](https://www.youtube.com/watch?v=kwACp1K_yrQ&t=294s) Kubernetes is fundamentally an orchestrator designed to place workloads and manage frequent object updates.
- [8:00](https://www.youtube.com/watch?v=kwACp1K_yrQ&t=480s) The Kubernetes API provides verbs like create, read, update, delete, patch, and watch to handle state changes.
- [11:30](https://www.youtube.com/watch?v=kwACp1K_yrQ&t=690s) Client libraries introduce the reconcile pattern, which ensures updates are processed by a single dedicated thread instead of flooding via watch events.
- [16:20](https://www.youtube.com/watch?v=kwACp1K_yrQ&t=980s) Custom resources act as first-class citizens in Kubernetes, allowing developers to extend the platform naturally.
- [17:25](https://www.youtube.com/watch?v=kwACp1K_yrQ&t=1045s) Real-world operator patterns include tenant provisioning, complex cluster management like RabbitMQ, and node auto-scaling systems.
- [20:11](https://www.youtube.com/watch?v=kwACp1K_yrQ&t=1211s) Operators are ideally suited for day-two operations and continuous lifecycle management rather than one-time day-one deployments.

## Takeaways

- Understand the difference between standard watch events and the reconcile pattern when building controllers.
- Treat Kubernetes as an orchestrator and state engine rather than a general-purpose database.
- Evaluate whether your automation use case fits day-two operations before deciding to build a custom operator.

## Questions this talk answers

- What is the difference between watch and reconcile in Kubernetes client libraries?
- When should I build a custom Kubernetes operator instead of using standard deployment scripts?
- How do custom resources integrate into the existing Kubernetes API and ecosystem?

## Technologies

Kubernetes, Go, RabbitMQ, Karpenter

## Tags

automation, cloud native, devops, infrastructure, kubernetes, operators
