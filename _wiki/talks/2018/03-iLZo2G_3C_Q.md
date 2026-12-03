# The magic of distributed systems: when it all breaks and why

- Speaker: [Holden Karau](/wiki/speakers/holden-karau.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=iLZo2G_3C_Q
- Transcript: [/transcripts/2018/03-iLZo2G_3C_Q.md](/transcripts/2018/03-iLZo2G_3C_Q.md)
- Language: English · Type: talk · Level: intermediate
- Topics: [Data Engineering](/wiki/topics/data-engineering.md), [Data Science](/wiki/topics/data-science.md), [Debugging](/wiki/topics/debugging.md), [Distributed Systems](/wiki/topics/distributed-systems.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the inherent challenges and failure modes of distributed data-processing systems, drawing parallels from tools like Apache Spark. The main argument is that while these systems abstract away complexity, they eventually break down due to issues like data skew, serialization costs, and leaky abstractions. The audience learns practical ways to anticipate these failures, optimize queries, and debug cross-language code more effectively.

## Key points

- [4:12](https://www.youtube.com/watch?v=iLZo2G_3C_Q&t=252s) The speaker introduces various distributed data-parallel systems such as Apache Spark, Kafka Streams, and Flink.
- [8:29](https://www.youtube.com/watch?v=iLZo2G_3C_Q&t=509s) Distributed systems promise to make a cluster of many computers look and act like a single large computer.
- [13:30](https://www.youtube.com/watch?v=iLZo2G_3C_Q&t=810s) Deterministic partitioners in distributed systems can lead to severe data skew, such as a single node becoming overloaded with null keys.
- [21:10](https://www.youtube.com/watch?v=iLZo2G_3C_Q&t=1270s) Without declarative optimizers or specialized operators, optimizers cannot always pipeline transformations efficiently.
- [25:20](https://www.youtube.com/watch?v=iLZo2G_3C_Q&t=1520s) Running Python or R in big data environments introduces significant performance overhead and difficult cross-language debugging challenges.

## Takeaways

- Design data pipelines carefully to avoid key skew bottlenecks caused by deterministic partitioning.
- Use declarative APIs like SQL or specific framework optimizers rather than arbitrary lambda functions when possible to allow better query pipelining.
- Always incorporate thorough automated testing for distributed data code rather than relying solely on notebook experiments.

## Questions this talk answers

- Why do distributed data systems suffer from performance bottlenecks when processing skewed keys?
- How does mixing Python code with JVM-based distributed engines impact debugging and performance?
- What strategies can developers use to help query optimizers effectively pipeline operations?

## Technologies

Apache Spark, Kafka, Flink, Apache Beam, Storm, Scala, Python, Java, Kubernetes

## Tags

apache spark, big data, data engineering, debugging, distributed systems, performance
