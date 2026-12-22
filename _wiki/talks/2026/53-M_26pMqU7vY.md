# 4+3 Strategies to Boost Your Caches

- Speaker: [Yonatan Zusman](/wiki/speakers/yonatan-zusman.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=M_26pMqU7vY
- Transcript: [/transcripts/2026/53-M_26pMqU7vY.md](/transcripts/2026/53-M_26pMqU7vY.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Scalability](/wiki/topics/scalability.md), [Software Engineering](/wiki/topics/software-engineering.md), [Performance](/wiki/topics/performance.md), [Architecture](/wiki/topics/architecture.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares practical caching strategies and architectural patterns to handle extreme scale, moving from a failing proof-of-concept to handling millions of requests per second. The talk explores four caching strategies and three advanced patterns like layered caching, cache warmers, and negative caching. The audience learns how to combine these techniques based on dataset characteristics to prevent system crashes and minimize latency.

## Key points

- [2:10](https://www.youtube.com/watch?v=M_26pMqU7vY&t=130s) Adding a basic cache to an overwhelmed service can introduce new problems, such as high latency on cache misses and thread starvation.
- [6:56](https://www.youtube.com/watch?v=M_26pMqU7vY&t=416s) Lazy loading is the default strategy, but it causes concurrent requests to hit the origin simultaneously when keys expire.
- [8:53](https://www.youtube.com/watch?v=M_26pMqU7vY&t=533s) Eager caching uses a soft TTL to refresh keys in the background before they expire, avoiding traffic spikes.
- [11:42](https://www.youtube.com/watch?v=M_26pMqU7vY&t=702s) In-memory loaders store the entire dataset directly in application memory for near-zero latency lookups.
- [13:36](https://www.youtube.com/watch?v=M_26pMqU7vY&t=816s) Choosing not to use a cache is the correct strategy for highly unique, rapidly changing, or rarely accessed data.
- [17:23](https://www.youtube.com/watch?v=M_26pMqU7vY&t=1043s) Layered caching combines fast local caches with shared remote caches to optimize performance.
- [19:17](https://www.youtube.com/watch?v=M_26pMqU7vY&t=1157s) Separating readers and writers using a message queue protects the main read path from slow or failing backend origins.
- [22:02](https://www.youtube.com/watch?v=M_26pMqU7vY&t=1322s) Negative caching and pending markers prevent repeated lookups or event emissions for non-existent or currently loading keys.

## Takeaways

- Select caching strategies per dataset based on access patterns and volatility rather than using a one-size-fits-all approach.
- Combine multiple caching patterns, such as local and remote layers or asynchronous writers, to build resilient architectures.
- Always measure cache behavior under real production traffic since theoretical hit rates can be misleading.

## Questions this talk answers

- How can I prevent cache stampedes and thundering herd problems when popular keys expire?
- When should I choose a local in-memory cache versus a distributed remote cache like Redis?
- How do I architect a caching layer when the underlying data source is slow or unreliable?

## Technologies

Redis, Memcached, Aerospike, Kafka, Caffeine, Guava

## Tags

backend, caching, high availability, performance, scalability, system architecture
