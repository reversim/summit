# The Reboot, Reloaded

- Speaker: [Avishai Ish Shalom](/wiki/speakers/avishai-ish-shalom.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=dEjeS2avtis
- Transcript: [/transcripts/2021/02-dEjeS2avtis.md](/transcripts/2021/02-dEjeS2avtis.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Architecture](/wiki/topics/architecture.md), [Scalability](/wiki/topics/scalability.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the methodology of recovery-oriented computing and the strategic use of regular reboots to build highly resilient software systems. The presentation explains how implicit state and software aging lead to unexpected failures during initialization and runtime. The audience learns how to design modular state rings, implement micro-reboots, and intentionally restart components to prevent catastrophic outages rather than treating reboots as emergency exceptions.

## Key points

- [0:00](https://www.youtube.com/watch?v=dEjeS2avtis) The talk introduces recovery-oriented computing, a methodology developed around 20 years ago focused on building computer systems that inherently know how to recover from disasters.
- [2:09](https://www.youtube.com/watch?v=dEjeS2avtis&t=129s) Reboots work because they reset the system state, which proves that even stateless servers contain hidden implicit state.
- [5:27](https://www.youtube.com/watch?v=dEjeS2avtis&t=327s) The initialization phase of software lifecycle is often neglected, leading to silent failures if dependent services are unavailable during boot.
- [8:39](https://www.youtube.com/watch?v=dEjeS2avtis&t=519s) Software ages over time due to internal memory allocations and data structures failing to shrink back, a phenomenon known as software aging.
- [10:55](https://www.youtube.com/watch?v=dEjeS2avtis&t=655s) By breaking system state into isolated state rings, engineers can perform lightweight micro-reboots of specific components in milliseconds.
- [15:09](https://www.youtube.com/watch?v=dEjeS2avtis&t=909s) Using generation IDs helps network connections and dependent services recognize when a component has rebooted and safely reset their shared state.
- [18:28](https://www.youtube.com/watch?v=dEjeS2avtis&t=1108s) Treating crashes as the sole exit point simplifies software operation, enabling automated core dumps, fast reboots, and continuous profiling.
- [22:51](https://www.youtube.com/watch?v=dEjeS2avtis&t=1371s) Proactively rebooting production instances at regular intervals prevents accumulated runtime decay and keeps overall system health high.

## Takeaways

- Embrace reboots as a normal, planned part of your software lifecycle rather than treating them only as emergency responses.
- Isolate system state into modular rings to enable fast, low-cost micro-reboots of specific components instead of restarting entire servers.
- Implement generation IDs in network protocols and sessions to gracefully handle component restarts and prevent stale connections.

## Questions this talk answers

- How can you implement micro-reboots to reduce downtime in complex distributed systems?
- What is the best way to handle implicit state and software aging in long-running services?
- How do generation IDs solve state synchronization issues across network boundaries after a component restarts?

## Technologies

AWS, Java, Node.js, Python, PHP, Cisco

## Tags

devops, production, recovery-oriented computing, reliability, resilience, software aging, system architecture
