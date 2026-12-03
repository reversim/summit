# Timeouts, Retries and the Devil

- Speaker: [Alon Nativ](/wiki/speakers/alon-nativ.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=wGf2Y6wkESw
- Transcript: [/transcripts/2025/44-wGf2Y6wkESw.md](/transcripts/2025/44-wGf2Y6wkESw.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Distributed Systems](/wiki/topics/distributed-systems.md), [Debugging](/wiki/topics/debugging.md), [Scalability](/wiki/topics/scalability.md), [Architecture](/wiki/topics/architecture.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how the speaker and their team overcame catastrophic system failures while building a large-scale data system by properly managing queues, timeouts, and retries. The speaker explains that every asynchronous operation in a system is essentially a queue that can spiral out of control during traffic spikes. By implementing smart timeouts based on P99 metrics, exponential backoff with jitter, and retry budgets, developers can dramatically improve system resilience. Ultimately, these practical patterns transform fragile architectures into robust, high-scale systems capable of withstanding heavy loads.

## Key points

- [0:10](https://www.youtube.com/watch?v=wGf2Y6wkESw&t=10s) The speaker shares a personal story of how their high-scale weather data system completely collapsed during traffic spikes, regardless of how many computing resources were added.
- [6:37](https://www.youtube.com/watch?v=wGf2Y6wkESw&t=397s) Every asynchronous action in software architecture, from task pools to database locks and disk IO, behaves as a queue that scales exponentially in latency as utilization increases.
- [12:28](https://www.youtube.com/watch?v=wGf2Y6wkESw&t=748s) To manage queues effectively, developers must apply limits, carefully select timeouts, and implement proper retry mechanisms.
- [14:37](https://www.youtube.com/watch?v=wGf2Y6wkESw&t=877s) Timeouts should not be chosen at random; they should be derived from observational data, specifically placed just after the P99 latency threshold.
- [17:41](https://www.youtube.com/watch?v=wGf2Y6wkESw&t=1061s) Exponential backoff alone is insufficient because it creates synchronized traffic waves, which can still overwhelm a server.
- [18:44](https://www.youtube.com/watch?v=wGf2Y6wkESw&t=1124s) Adding jitter (randomization) to backoff intervals breaks synchronization and flattens the request curve into a manageable linear pattern.
- [21:56](https://www.youtube.com/watch?v=wGf2Y6wkESw&t=1316s) Implementing retry budgets prevents clients from overwhelming a struggling server with endless retry attempts.
- [22:58](https://www.youtube.com/watch?v=wGf2Y6wkESw&t=1378s) Context propagation and deadlines allow servers to instantly drop requests that have already exceeded their time budget, saving valuable resources during high load.

## Takeaways

- Always set explicit limits and timeouts on queues to prevent them from growing infinitely.
- Base your timeout values on actual telemetry data like P99 latency rather than guessing.
- Always combine exponential backoff with jitter to prevent synchronized retry storms on servers.
- Use retry budgets and context propagation to protect downstream services from dying under heavy load.

## Questions this talk answers

- How do I determine the optimal timeout value for my API requests?
- Why does exponential backoff fail without jitter, and how does randomization fix it?
- How can I prevent my retry logic from accidentally taking down a recovering server?

## Technologies

Redis, PostgreSQL, Java, Node.js, AWS, Datadog, Grafana

## Tags

observability, queueing theory, resilience, retries, scalability, system architecture, timeouts
