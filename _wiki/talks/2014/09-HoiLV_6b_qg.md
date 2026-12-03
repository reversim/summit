# Software Architecture

- Speaker: [Yoav Abrahami](/wiki/speakers/yoav-abrahami.md)
- Event: [Reversim Summit 2014](/wiki/years/2014.md)
- Video: https://www.youtube.com/watch?v=HoiLV_6b_qg
- Transcript: [/transcripts/2014/09-HoiLV_6b_qg.md](/transcripts/2014/09-HoiLV_6b_qg.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Architecture](/wiki/topics/architecture.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Databases](/wiki/topics/databases.md), [Scalability](/wiki/topics/scalability.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker argues that software architecture should focus on real-world constraints such as runtime, data, and build processes rather than static diagrams or theoretical code design. Software is inherently dynamic and operates in a complex environment with distributed systems, unlike traditional physical architecture. The speaker emphasizes that architecture is not solely the job of an architect, but a collaborative process involving the entire team. Ultimately, the role of an architect is to facilitate alignment between business requirements, product definitions, and technical constraints.

## Key points

- [1:00](https://www.youtube.com/watch?v=HoiLV_6b_qg&t=60s) The dictionary definition of architecture comes from physical buildings, involving planning, design, and product.
- [5:00](https://www.youtube.com/watch?v=HoiLV_6b_qg&t=300s) Unlike static buildings designed to last decades, software is dynamic and must constantly adapt to changing requirements and inputs.
- [8:00](https://www.youtube.com/watch?v=HoiLV_6b_qg&t=480s) Software architecture can be broken down into four main areas: runtime, data, build, and network architecture.
- [14:00](https://www.youtube.com/watch?v=HoiLV_6b_qg&t=840s) Runtime architecture deals with operating system processes, resource management, service level requirements, and distributed system realities.
- [15:00](https://www.youtube.com/watch?v=HoiLV_6b_qg&t=900s) The operating system process is the fundamental unit of deployment and the boundary between development and operations.
- [30:00](https://www.youtube.com/watch?v=HoiLV_6b_qg&t=1800s) Service level requirements, organizational structure, and self-healing mechanisms heavily influence how runtime systems are built.
- [35:00](https://www.youtube.com/watch?v=HoiLV_6b_qg&t=2100s) Organizational structure matters in runtime architecture because teams must be able to support and debug the systems they build.
- [47:00](https://www.youtube.com/watch?v=HoiLV_6b_qg&t=2820s) The role of an architect is not to dictate design, but to facilitate collaboration, identify hacks, and connect business goals with technical constraints.

## Takeaways

- Design software with real-world constraints in mind, such as network unreliability and distributed data inconsistency.
- Recognize that architecture is a collaborative team effort, not just the responsibility of a designated architect.
- Identify and address architectural hacks early to prevent costly integration issues between teams.

## Questions this talk answers

- What are the main differences between physical and software architecture?
- How should an architect handle architectural hacks and integration issues between different teams?
- What factors should be considered when designing runtime and data architectures for large-scale applications?

## Technologies

MySQL, Java, Maven, NPM

## Tags

data architecture, distributed systems, scalability, software architecture, system design, team collaboration
