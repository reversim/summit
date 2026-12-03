# Architecting for a Reasonable Future

- Speaker: [Tomer Gabel](/wiki/speakers/tomer-gabel.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=1_MDwZVh99o
- Transcript: [/transcripts/2021/22-1_MDwZVh99o.md](/transcripts/2021/22-1_MDwZVh99o.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Software Engineering](/wiki/topics/software-engineering.md), [Architecture](/wiki/topics/architecture.md), [Databases](/wiki/topics/databases.md), [Distributed Systems](/wiki/topics/distributed-systems.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the vague and often contradictory definitions of software architecture and the role of architects in the industry. By comparing successful architectural patterns like Unix pipes with flawed approaches like object-relational mappers (ORMs), the speaker argues that architecture is fundamentally about the art of layering and maintaining thin, clear boundaries. The audience learns to evaluate architectural decisions based on coupling and the long-term impact on system complexity.

## Key points

- [0:11](https://www.youtube.com/watch?v=1_MDwZVh99o&t=11s) Searching for a standard industry definition of software architecture or the role of a system architect yields contradictory and unhelpful answers.
- [4:27](https://www.youtube.com/watch?v=1_MDwZVh99o&t=267s) Modern software systems are growing infinitely more complex across every dimension, yet the industry still lacks a unified agreement on what system architects actually do.
- [8:31](https://www.youtube.com/watch?v=1_MDwZVh99o&t=511s) The core root of the problem is treating architecture and software development as the same discipline, whereas development focuses on value delivery and architecture often focuses on underlying infrastructure.
- [11:44](https://www.youtube.com/watch?v=1_MDwZVh99o&t=704s) Software architecture is not about what the software does, but rather the art of assembling layers, deciding which layers talk to each other, in what form, and for what purpose.
- [13:50](https://www.youtube.com/watch?v=1_MDwZVh99o&t=830s) Unix pipes represent a successful, boring architecture because they operate on a very thin layer with minimal constraints, allowing absolute freedom for components before and after.
- [17:02](https://www.youtube.com/watch?v=1_MDwZVh99o&t=1022s) Object-relational mappers (ORMs) serve as an example of a failed architecture because they couple too many unrelated layers and concepts, creating massive complexity.
- [24:30](https://www.youtube.com/watch?v=1_MDwZVh99o&t=1470s) Good software architecture relies on establishing very clear boundaries and narrow interfaces between distinct layers of the software.
- [28:40](https://www.youtube.com/watch?v=1_MDwZVh99o&t=1720s) While learning standard solutions and options can be taught, the ability to deduce the potential long-term consequences of an architectural decision is an innate aptitude rather than a learned skill.

## Takeaways

- Focus architectural design on keeping layer boundaries thin and interfaces minimal to preserve maximum flexibility.
- Avoid tightly coupling unrelated concepts, such as type systems and database schemas, to prevent long-term scaling and debugging pain.
- Evaluate architectural choices through the lens of cost of change and future system complexity rather than just immediate feature delivery.

## Questions this talk answers

- What is the actual difference between software development and software architecture?
- Why are ORMs considered an architectural anti-pattern by some senior engineers?
- How can architects design systems with thin layers that minimize unnecessary coupling?

## Technologies

AWS, Hibernate, SQLite, Java

## Tags

coupling, orm, software architecture, software engineering, system design, unix philosophy
