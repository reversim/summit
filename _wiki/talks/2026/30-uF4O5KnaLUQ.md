# Minicloud: a High-Fidelity Multi-Cloud Simulator

- Speaker: [Avi Kivity](/wiki/speakers/avi-kivity.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=uF4O5KnaLUQ
- Transcript: [/transcripts/2026/30-uF4O5KnaLUQ.md](/transcripts/2026/30-uF4O5KnaLUQ.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [AI and LLMs](/wiki/topics/generative-ai.md), [Developer Experience](/wiki/topics/developer-experience.md), [Architecture](/wiki/topics/architecture.md), [DevOps](/wiki/topics/devops.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker introduces Minicloud, a high-fidelity multi-cloud simulator designed to improve local development and continuous integration workflows by mimicking public cloud providers. The project focuses on high accuracy, low cost, and low effort, running on-premises and on developers' laptops without incurring heavy cloud bills. The talk explains how artificial intelligence coding assistants were heavily utilized to build this lightweight, stateless architecture. Ultimately, the audience learns how custom cloud simulators can be efficiently created to streamline testing for distributed software.

## Key points

- [0:14](https://www.youtube.com/watch?v=uF4O5KnaLUQ&t=14s) The speaker introduces Minicloud, a simulator for public clouds like Amazon, Google, and Azure, built to improve local testing and development.
- [1:17](https://www.youtube.com/watch?v=uF4O5KnaLUQ&t=77s) The core goals for the simulator are high accuracy, low development effort, low operating cost, and fast performance.
- [3:09](https://www.youtube.com/watch?v=uF4O5KnaLUQ&t=189s) The speaker explains that without artificial intelligence coding tools, building this complex project with low effort would not have been possible.
- [4:19](https://www.youtube.com/watch?v=uF4O5KnaLUQ&t=259s) The background involves testing NoSQL database software and SaaS cloud management environments that require multi-cloud support.
- [14:02](https://www.youtube.com/watch?v=uF4O5KnaLUQ&t=842s) The architectural approach shifted from a multi-process Linux namespace design to a lightweight, single-process model that handles networking in user space.
- [23:02](https://www.youtube.com/watch?v=uF4O5KnaLUQ&t=1382s) High fidelity is achieved by accurately simulating instance metadata, BIOS information, and EBS versus local SSD disk models so the database remains unmodified.
- [27:44](https://www.youtube.com/watch?v=uF4O5KnaLUQ&t=1664s) A brief demonstration shows creating a multi-instance cluster, verifying simulated AWS metadata, and successfully running the database locally.

## Takeaways

- Use lightweight, single-process architectures and user-space networking to simplify running complex local infrastructure simulators.
- Leverage AI coding assistants to rapidly implement specifications and debug low-level networking problems in side projects.
- Prioritize high fidelity in specific areas like metadata and disk models so that applications run without requiring code modifications.

## Questions this talk answers

- How can you simulate public cloud environments locally without incurring high cloud usage costs?
- What architectural patterns help build a lightweight multi-cloud simulator that supports both control plane and data plane operations?
- How can artificial intelligence tools accelerate the development of complex infrastructure and networking tools?

## Technologies

AWS, Google Cloud, Azure, Rust, Linux, QEMU, Docker, macOS

## Tags

ai-assisted development, architecture, ci/cd, cloud simulation, testing, virtualization
