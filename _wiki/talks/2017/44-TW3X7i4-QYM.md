# It ain't necessarily so!

- Speaker: [Victor Bronstein](/wiki/speakers/victor-bronstein.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=TW3X7i4-QYM
- Transcript: [/transcripts/2017/44-TW3X7i4-QYM.md](/transcripts/2017/44-TW3X7i4-QYM.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Software Engineering](/wiki/topics/software-engineering.md), [Architecture](/wiki/topics/architecture.md), [Scalability](/wiki/topics/scalability.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker argues that traditional object-oriented software design, which heavily relies on domain objects and layered architectures, often fails as applications grow. Over time, business objects tend to bloat into monolithic entities, leading to severe performance bottlenecks and inefficient data retrieval. The speaker suggests taking a holistic, process-oriented view of the system rather than building everything out of rigid components, and warns against masking performance issues with global caching. Ultimately, the audience learns to critically evaluate software design choices and treat performance as a first-class architectural concern.

## Key points

- [2:38](https://www.youtube.com/watch?v=TW3X7i4-QYM&t=158s) Developers naturally start new projects by creating domain objects and layered architectures like data layers and business logic layers.
- [8:15](https://www.youtube.com/watch?v=TW3X7i4-QYM&t=495s) Domain objects tend to continually grow into massive mega-objects over time as the system expands and new features are added.
- [11:31](https://www.youtube.com/watch?v=TW3X7i4-QYM&t=691s) Traditional component-based architectures often cause systems to perform excessive and redundant data fetching operations.
- [12:34](https://www.youtube.com/watch?v=TW3X7i4-QYM&t=754s) Developers should design processes holistically from end to end rather than blindly assembling pre-built components.
- [13:35](https://www.youtube.com/watch?v=TW3X7i4-QYM&t=815s) Using metadata-driven abstractions and generic data access libraries can help handle data more flexibly than rigid domain models.
- [29:04](https://www.youtube.com/watch?v=TW3X7i4-QYM&t=1744s) Relying on global caching to solve performance issues hides underlying architectural problems and can lead to bloated memory usage.
- [57:12](https://www.youtube.com/watch?v=TW3X7i4-QYM&t=3432s) Performance should never be treated as a mere nuisance or a local bug, as bad performance often stems from fundamental design flaws.
- [1:04:25](https://www.youtube.com/watch?v=TW3X7i4-QYM&t=3865s) Developers must remember that software design is meant to serve them, and they should avoid becoming hostages to their own architectures.

## Takeaways

- Evaluate your system's architecture through the eyes of a profiler to understand how components truly communicate.
- Avoid letting domain objects grow indefinitely by tailoring data fetching to the specific subset needed for each process.
- Do not use global caching as a band-aid for poor data access design, as it delays inevitable scalability issues.

## Questions this talk answers

- Why do traditional domain objects and layered architectures hurt system performance as an application grows?
- How can you design data access layers more generically to avoid creating massive, bloated domain entities?
- What are the long-term dangers of using global caching to mask underlying database performance issues?

## Technologies

C++, Solaris, Java, Microsoft Windows, SQL, jOOQ, NoSQL

## Tags

anti patterns, domain driven design, object oriented programming, performance optimization, scalability, software architecture
