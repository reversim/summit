# “Show Me the Garbage!”, Understanding Garbage Collection

- Speaker: [Haim Yadid](/wiki/speakers/haim-yadid.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=-nGvI8NFrS8
- Transcript: [/transcripts/2019/52--nGvI8NFrS8.md](/transcripts/2019/52--nGvI8NFrS8.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Performance](/wiki/topics/performance.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Java](/wiki/topics/java.md), [Scalability](/wiki/topics/scalability.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk provides a comprehensive overview of garbage collection mechanics in modern software runtimes. The speaker explains how memory is structured across the static area, stack, and heap, and details different memory management approaches including manual management, reference counting, and tracing garbage collection. The audience learns about trade-offs involving CPU overhead, latency, and throughput, as well as how different runtimes like Java and Go approach these challenges.

## Key points

- [2:26](https://www.youtube.com/watch?v=-nGvI8NFrS8&t=146s) Understanding the underlying mechanics of your system, known as mechanical sympathy, helps you write better code and fix issues faster.
- [3:33](https://www.youtube.com/watch?v=-nGvI8NFrS8&t=213s) Application memory is divided into a static area, per-thread stacks, and a heap where objects reference each other.
- [4:36](https://www.youtube.com/watch?v=-nGvI8NFrS8&t=276s) Manual memory management using explicit allocation and deletion introduces serious bugs like dangling pointers and memory leaks.
- [5:40](https://www.youtube.com/watch?v=-nGvI8NFrS8&t=340s) Automatic reference counting simplifies cleanup but struggles with reference cycles and concurrency contention.
- [8:57](https://www.youtube.com/watch?v=-nGvI8NFrS8&t=537s) Tracing garbage collectors automate cleanup but introduce overhead in memory usage, CPU consumption, and application latency.
- [18:21](https://www.youtube.com/watch?v=-nGvI8NFrS8&t=1101s) The foundational Mark and Sweep algorithm identifies live objects from the root set and sweeps away unreachable garbage.
- [24:13](https://www.youtube.com/watch?v=-nGvI8NFrS8&t=1453s) Generational garbage collection improves performance by leveraging the weak generational hypothesis that most objects die young.
- [25:22](https://www.youtube.com/watch?v=-nGvI8NFrS8&t=1522s) Different runtimes make distinct trade-offs, where Java offers versatile generational algorithms while Go prioritizes low latency.

## Takeaways

- Monitor garbage collection logs to analyze CPU overhead and latency percentiles in production systems.
- Understand your runtime's memory management model to better anticipate performance bottlenecks and pauses.
- Consider breaking down massive monolithic heaps into microservices to reduce memory footprint and garbage collection pressure.

## Questions this talk answers

- How do tracing garbage collectors distinguish between live objects and unreachable garbage in the heap?
- What are the primary trade-offs between reference counting and tracing garbage collection in multithreaded systems?
- How do Go and Java differ in their approach to garbage collection pauses, throughput, and memory organization?

## Technologies

Java, Go, Python, Ruby, .NET, C, C++

## Tags

concurrency, garbage collection, latency, memory management, performance optimization, runtime
