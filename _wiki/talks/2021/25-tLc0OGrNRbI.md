# Goodbye Logs, Hello Distributed Tracing!

- Speaker: [Ilai Fallach](/wiki/speakers/ilai-fallach.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=tLc0OGrNRbI
- Transcript: [/transcripts/2021/25-tLc0OGrNRbI.md](/transcripts/2021/25-tLc0OGrNRbI.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Microservices](/wiki/topics/microservices.md), [Open Source](/wiki/topics/open-source.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses how distributed tracing can replace traditional logging to help developers debug complex microservices and cloud systems more efficiently. The talk covers the core concepts of telemetry, introduces Open Telemetry as a vendor-neutral standard, and shares practical approaches used in production to implement full tracing. The audience learns how to design systems with end-to-end traces, automate span creation, and overcome challenges related to high traffic loads.

## Key points

- [0:11](https://www.youtube.com/watch?v=tLc0OGrNRbI&t=11s) Debugging modern distributed systems and microservices is difficult due to system complexity and inadequate monitoring tools.
- [3:26](https://www.youtube.com/watch?v=tLc0OGrNRbI&t=206s) Telemetry consists of three pillars: logs, metrics, and traces, with traces offering a holistic view of request flows.
- [6:45](https://www.youtube.com/watch?v=tLc0OGrNRbI&t=405s) Open Telemetry provides an open-source, vendor-neutral collection of APIs, SDKs, and protocols for generating telemetry data.
- [10:08](https://www.youtube.com/watch?v=tLc0OGrNRbI&t=608s) Implementing full system tracing helps reduce mean time to detect and mean time to recover from production incidents.
- [15:23](https://www.youtube.com/watch?v=tLc0OGrNRbI&t=923s) Standardization and automation, such as automatically extracting span names from the call stack, reduce developer friction.
- [21:41](https://www.youtube.com/watch?v=tLc0OGrNRbI&t=1301s) Distributed tracing introduces challenges regarding storage costs and performance overhead, which can be managed with sampling techniques.
- [28:31](https://www.youtube.com/watch?v=tLc0OGrNRbI&t=1711s) Combining traces and metrics can often eliminate the need for traditional logs entirely.

## Takeaways

- Adopt Open Telemetry for vendor-neutral telemetry data collection.
- Automate span naming using runtime call stack inspection to save developers time.
- Use trace sampling and metrics when dealing with high-throughput systems to reduce overhead.

## Questions this talk answers

- How can I implement distributed tracing in a microservices architecture without vendor lock-in?
- What are the best strategies to handle performance overhead and storage costs when collecting traces at scale?
- How can we automate span creation and error reporting to minimize boilerplate code for developers?

## Technologies

OpenTelemetry, Go, Elasticsearch, Kibana, Prometheus, Jaeger, Datadog, New Relic, AWS, Semgrep

## Tags

distributed tracing, logging, microservices, monitoring, observability, open source
