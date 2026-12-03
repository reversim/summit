# Hardware Transactional Memory - Why You Should Care

- Speaker: [URI SHAMAY](/wiki/speakers/uri-shamay.md)
- Event: [Reversim Summit 2016](/wiki/years/2016.md)
- Video: https://www.youtube.com/watch?v=gRUXJRTvjqM
- Transcript: [/transcripts/2016/44-gRUXJRTvjqM.md](/transcripts/2016/44-gRUXJRTvjqM.md)
- Language: Hebrew · Type: talk · Level: advanced
- Topics: [Performance](/wiki/topics/performance.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Scalability](/wiki/topics/scalability.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker introduces Hardware Transactional Memory, a hardware-level primitive designed to improve performance in multi-threaded concurrent computing. The talk explains the historical limitations of Moore's Law, the evolution of multi-core processors, and the challenges of using traditional locks like race conditions and bottlenecks. The speaker demonstrates how hardware transactions work, why they can fail due to system operations or data conflicts, and how developers must structure their code to benefit from this technology.

## Key points

- [0:00](https://www.youtube.com/watch?v=gRUXJRTvjqM) Hardware Transactional Memory is a hardware primitive that improves performance in parallel computing across multi-core processors.
- [5:23](https://www.youtube.com/watch?v=gRUXJRTvjqM&t=323s) Moore's Law hit a physical wall, leading processor manufacturers to shift towards multi-core architectures instead of single-core frequency scaling.
- [7:48](https://www.youtube.com/watch?v=gRUXJRTvjqM&t=468s) Traditional software locks and primitive operations help prevent race conditions but introduce bottlenecks and serialization into parallel code.
- [14:13](https://www.youtube.com/watch?v=gRUXJRTvjqM&t=853s) Amdahl's Law demonstrates that as CPU counts increase, serial sections in code severely limit the potential performance gains.
- [21:27](https://www.youtube.com/watch?v=gRUXJRTvjqM&t=1287s) Hardware transactional memory allows the runtime engine to replace locks with transactional code blocks, increasing concurrency.
- [23:46](https://www.youtube.com/watch?v=gRUXJRTvjqM&t=1426s) Transactions can fail permanently due to system operations or context switches, requiring a fallback mechanism to standard locks.
- [30:00](https://www.youtube.com/watch?v=gRUXJRTvjqM&t=1800s) Data conflicts are evaluated at the cache-line granularity level, meaning disjoint memory access patterns allow transactions to succeed.
- [37:44](https://www.youtube.com/watch?v=gRUXJRTvjqM&t=2264s) Developers must write code tailored for transactional memory by minimizing lock contention and avoiding shared scalar bottlenecks.

## Takeaways

- Design concurrent code with low contention to maximize the success rate of hardware transactions.
- Avoid performing system calls, memory allocations, or I/O operations inside critical transactional code blocks.
- Understand that hardware transactional memory is not a drop-in magic fix and requires mindful data structures.

## Questions this talk answers

- How does Hardware Transactional Memory differ from traditional software locks?
- What causes hardware transactions to fail, and how do runtimes handle these failures?
- How should data structures be designed to prevent cache-line conflicts in transactional code?

## Technologies

Java, C, C++, Ruby, Python, Linux

## Tags

concurrency, cpu architecture, low level programming, memory management, multithreading, performance optimization
