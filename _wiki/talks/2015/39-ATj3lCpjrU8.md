# Ignites, JVM Garbage Collection logs, you do not want to ignore them

- Speaker: [Haim Yadid](/wiki/speakers/haim-yadid.md)
- Event: [Reversim Summit 2015](/wiki/years/2015.md)
- Video: https://www.youtube.com/watch?v=ATj3lCpjrU8
- Transcript: [/transcripts/2015/39-ATj3lCpjrU8.md](/transcripts/2015/39-ATj3lCpjrU8.md)
- Language: Hebrew · Type: ignite · Level: intermediate
- Topics: [Performance](/wiki/topics/performance.md), [Java](/wiki/topics/java.md), [Debugging](/wiki/topics/debugging.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk highlights the critical importance of monitoring Java Virtual Machine Garbage Collection logs in modern applications. The speaker explains that developers should focus on two key metrics: Garbage Collection Overhead and pause time. He demonstrates how to collect these logs reliably and introduces tools available for analyzing them effectively. Finally, the audience learns basic troubleshooting strategies, such as increasing heap size or considering architectural changes to resolve performance bottlenecks.

## Key points

- [0:07](https://www.youtube.com/watch?v=ATj3lCpjrU8&t=7s) The speaker introduces Garbage Collection monitoring, focusing on two main parameters: GC Overhead and GC stop time.
- [1:11](https://www.youtube.com/watch?v=ATj3lCpjrU8&t=71s) Garbage Collection pauses occur when the JVM stops the application to release objects, which can severely impact performance.
- [2:23](https://www.youtube.com/watch?v=ATj3lCpjrU8&t=143s) Garbage Collection logs are the only reliable way to collect this data and should be enabled in all environments.
- [3:38](https://www.youtube.com/watch?v=ATj3lCpjrU8&t=218s) Although the raw logs are difficult to read for both humans and machines, specialized tools can analyze them.
- [4:42](https://www.youtube.com/watch?v=ATj3lCpjrU8&t=282s) High GC Overhead can often be fixed simply by increasing the heap size, whereas handling stop times requires more complex tuning or architectural changes.

## Takeaways

- Always enable Garbage Collection logging across all environments including production and development.
- Monitor GC Overhead and pause times to catch application performance issues early.
- Use dedicated open-source or commercial tools to parse and visualize complex Garbage Collection logs.

## Questions this talk answers

- How do I enable and configure Garbage Collection logs in the JVM?
- What is the difference between GC Overhead and pause time, and how do I fix issues related to each?
- Which tools can effectively parse and visualize complex JVM Garbage Collection logs?

## Technologies

Java, Scala, JRuby, Elasticsearch, Hadoop, Kafka

## Tags

garbage collection, java, jvm, memory management, monitoring, performance tuning
