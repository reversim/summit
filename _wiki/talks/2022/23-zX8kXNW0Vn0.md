# Designing for production: Stability patterns and antipatterns

- Speaker: [Amir Belgi](/wiki/speakers/amir-belgi.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=zX8kXNW0Vn0
- Transcript: [/transcripts/2022/23-zX8kXNW0Vn0.md](/transcripts/2022/23-zX8kXNW0Vn0.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Architecture](/wiki/topics/architecture.md), [Cloud Computing](/wiki/topics/cloud.md), [Infrastructure](/wiki/topics/infrastructure.md), [Software Engineering](/wiki/topics/software-engineering.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses how to design resilient production systems to avoid being woken up in the middle of the night by cascading failures. The talk outlines common antipatterns like slow responses, unbalanced capacities, and long responses that exacerbate production issues. To mitigate these risks, the speaker introduces three stability patterns: timeouts with exponential backoff and jitter, circuit breakers, and bulkheads. Ultimately, the audience learns how to build defensive mechanisms at integration points to gracefully contain damage when things go wrong.

## Key points

- [1:26](https://www.youtube.com/watch?v=zX8kXNW0Vn0&t=86s) The speaker challenges the misconception that simply having multiple instances in the cloud is enough to prevent outages and midnight phone calls.
- [3:31](https://www.youtube.com/watch?v=zX8kXNW0Vn0&t=211s) Slow responses, unbalanced capacities, and long responses are highlighted as major antipatterns that easily bypass fresh development environments and cause production failures.
- [6:57](https://www.youtube.com/watch?v=zX8kXNW0Vn0&t=417s) Timeout configurations are essential because most client libraries default to infinite waits if not set explicitly.
- [8:04](https://www.youtube.com/watch?v=zX8kXNW0Vn0&t=484s) Using exponential backoff with jitter prevents retry storms from overwhelming an already struggling service.
- [13:32](https://www.youtube.com/watch?v=zX8kXNW0Vn0&t=812s) Circuit breakers act like electrical fuses, allowing systems to fail fast and trigger fallbacks when downstream services degrade.
- [18:44](https://www.youtube.com/watch?v=zX8kXNW0Vn0&t=1124s) The bulkhead pattern isolates resources and traffic, drawing a parallel to Titanic's compartments to prevent failures from sinking the entire system.
- [24:48](https://www.youtube.com/watch?v=zX8kXNW0Vn0&t=1488s) Stability patterns provide a safety net for the night, but engineers must still address the root causes of underlying resource issues during the day.

## Takeaways

- Always explicitly configure timeouts on external calls instead of relying on library defaults.
- Implement exponential backoff combined with randomized jitter for retries to avoid compounding traffic spikes.
- Use circuit breakers with fallback mechanisms to fail fast when third-party dependencies become unresponsive.
- Apply bulkhead isolation to thread pools and clusters to limit the blast radius of localized failures.

## Questions this talk answers

- How can I prevent retry storms from taking down an already overloaded dependency?
- When should I use a circuit breaker versus a standard timeout and retry mechanism?
- How do I isolate different clients or workloads to prevent a noisy neighbor from crashing my entire service?

## Technologies

Kubernetes

## Tags

architecture, cloud, error handling, microservices, production stability, resilience
