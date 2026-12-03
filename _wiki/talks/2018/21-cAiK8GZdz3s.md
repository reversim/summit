# How I built the fastest graph database on earth

- Speaker: [Roi Lipman](/wiki/speakers/roi-lipman.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=cAiK8GZdz3s
- Transcript: [/transcripts/2018/21-cAiK8GZdz3s.md](/transcripts/2018/21-cAiK8GZdz3s.md)
- Language: Hebrew · Type: talk · Level: advanced
- Topics: [Databases](/wiki/topics/databases.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Algorithms](/wiki/topics/algorithms.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares the journey of developing a high-performance graph database utilizing linear algebra and matrix operations. By mapping graph traversal and queries into matrix multiplications using sparse matrices, the database achieves exceptional speed and efficiency. The audience learns how mathematical concepts from linear algebra can solve complex computer science problems in graph data processing.

## Key points

- [0:12](https://www.youtube.com/watch?v=cAiK8GZdz3s&t=12s) The speaker introduces the project of building a graph database within an in-memory key-value store.
- [11:09](https://www.youtube.com/watch?v=cAiK8GZdz3s&t=669s) Graph algorithms can be mapped to linear algebra using adjacency matrices as described in literature.
- [13:18](https://www.youtube.com/watch?v=cAiK8GZdz3s&t=798s) Graph traversal operations can be performed efficiently using matrix-vector multiplication.
- [15:34](https://www.youtube.com/watch?v=cAiK8GZdz3s&t=934s) Dense matrices consume too much memory, leading to the necessity of using sparse matrices for real-world graph data.
- [17:39](https://www.youtube.com/watch?v=cAiK8GZdz3s&t=1059s) The standard GraphBLAS API provides the necessary mathematical operations for sparse matrices and vectors.
- [21:48](https://www.youtube.com/watch?v=cAiK8GZdz3s&t=1308s) Cypher queries can be translated from a node-centric execution plan into algebraic expressions.
- [27:59](https://www.youtube.com/watch?v=cAiK8GZdz3s&t=1679s) Matrix representation enables easy distribution of computations across blocks, threads, or machines.
- [29:04](https://www.youtube.com/watch?v=cAiK8GZdz3s&t=1744s) Benchmarks show that loading millions of entities and finding neighbors take fractions of a second.

## Takeaways

- Representing graph structures as matrices allows the use of linear algebra for fast traversals.
- Sparse matrices are essential for handling large-scale, real-world graphs without running out of memory.
- Translating query languages like Cypher into algebraic expressions optimizes execution paths.

## Questions this talk answers

- How can graph traversals be implemented using matrix multiplication?
- Why are sparse matrices preferred over dense matrices for graph databases?
- How do you translate graph query languages into linear algebra expressions?

## Technologies

Redis, GraphBLAS

## Tags

distributed systems, graph database, linear algebra, performance optimization, query languages, sparse matrices
