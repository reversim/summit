# A Brief History of Observability

- Speaker: [Assaf Dayan](/wiki/speakers/assaf-dayan.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=uzy3exRq-v4
- Transcript: [/transcripts/2022/15-uzy3exRq-v4.md](/transcripts/2022/15-uzy3exRq-v4.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Data Science](/wiki/topics/data-science.md), [Product Management](/wiki/topics/product-management.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the historical evolution of observability in software engineering, tracing it from simple monolithic applications to complex distributed systems. The speaker explains the emergence of the three pillars of observability—logs, metrics, and traces—and how each addresses specific monitoring challenges. The audience learns about the tools and architectures used to implement these components in modern microservices environments.

## Key points

- [0:11](https://www.youtube.com/watch?v=uzy3exRq-v4&t=11s) Observability is the ability to understand a system's internal state based on its external outputs, a concept borrowed from engineering.
- [0:11](https://www.youtube.com/watch?v=uzy3exRq-v4&t=11s) In the early days of simple applications, log files were introduced as a straightforward way to capture program output.
- [1:46](https://www.youtube.com/watch?v=uzy3exRq-v4&t=106s) The shift to microservices made manual log inspection impractical, leading to centralized logging solutions like Logstash, Elasticsearch, and Kibana.
- [1:46](https://www.youtube.com/watch?v=uzy3exRq-v4&t=106s) Time-series databases and metrics were introduced to efficiently handle high-level performance questions about request rates and latency.
- [3:12](https://www.youtube.com/watch?v=uzy3exRq-v4&t=192s) Distributed tracing was developed to track requests across multiple microservices and understand interactions between system components.
- [3:12](https://www.youtube.com/watch?v=uzy3exRq-v4&t=192s) Logs, metrics, and traces are established as the three pillars of observability in modern software architecture.
- [4:26](https://www.youtube.com/watch?v=uzy3exRq-v4&t=266s) As observability systems themselves grow increasingly complex, engineers must consider how to monitor and maintain the monitoring infrastructure.

## Takeaways

- Combine logs, metrics, and traces to achieve full visibility into distributed systems.
- Use centralized logging to manage outputs from multiple microservices effectively.
- Implement distributed tracing to track end-to-end request flows across complex architectures.

## Questions this talk answers

- What are the three pillars of observability and when should each be used?
- How do you handle log management in a distributed microservices architecture?
- Why are metrics and traces necessary if you already have application logs?

## Technologies

Logstash, Elasticsearch, Kibana, Prometheus, Grafana, Jaeger, Cassandra

## Tags

distributed tracing, logging, metrics, microservices, monitoring, observability
