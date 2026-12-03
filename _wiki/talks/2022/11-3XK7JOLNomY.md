# One Platform to Serve Them All - From Service Duplication to Platform Architecture

- Speaker: [Daphna Regev](/wiki/speakers/daphna-regev.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=3XK7JOLNomY
- Transcript: [/transcripts/2022/11-3XK7JOLNomY.md](/transcripts/2022/11-3XK7JOLNomY.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Software Engineering](/wiki/topics/software-engineering.md), [Microservices](/wiki/topics/microservices.md), [Architecture](/wiki/topics/architecture.md), [Data Science](/wiki/topics/data-science.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares the journey of transforming a data science team's isolated code into a scalable platform architecture. After discovering that existing internal solutions were inaccessible, overly specific, and unsupported, the team decided to build a reusable service. They learned key lessons about starting small with an MVP, taking full ownership of production services, actively evangelizing adoption among other teams, and providing robust observability and correctness tools. Ultimately, treating internal code as a product with a service-oriented mindset enables consistency and faster development across the organization.

## Key points

- [0:11](https://www.youtube.com/watch?v=3XK7JOLNomY&t=11s) The speaker introduces the transition from working in isolated silos to developing features that serve multiple parts of the company.
- [3:31](https://www.youtube.com/watch?v=3XK7JOLNomY&t=211s) When tasked with building a shelf history data science service, the team searched for existing solutions within the company but found them unusable.
- [5:55](https://www.youtube.com/watch?v=3XK7JOLNomY&t=355s) Existing solutions suffered from being inaccessible, too specific, and lacking any maintenance or SLA commitments from their creators.
- [10:33](https://www.youtube.com/watch?v=3XK7JOLNomY&t=633s) The first lesson is to start small with an MVP, bringing value quickly while remaining adaptable to changing requirements.
- [11:35](https://www.youtube.com/watch?v=3XK7JOLNomY&t=695s) Transitioning from a local SDK library to a dedicated API required infrastructure support and made the service available to wider company usage.
- [13:38](https://www.youtube.com/watch?v=3XK7JOLNomY&t=818s) The second lesson highlights that the team running the code is responsible for its production health, scaling, and handling incidents.
- [15:43](https://www.youtube.com/watch?v=3XK7JOLNomY&t=943s) The third lesson emphasizes the active effort required to evangelize the solution and convince other teams to migrate from duplicate implementations.
- [16:46](https://www.youtube.com/watch?v=3XK7JOLNomY&t=1006s) The fourth lesson stresses the importance of monitoring, alerting, sandbox environments, and contract testing to prove service correctness.

## Takeaways

- Start internal platform development with a small MVP and iterate based on real feedback.
- Treat internal code and services as real products with a strong service-oriented mindset and clear contracts.
- Invest in early monitoring, debugging tools, and contract testing to prevent reliability friction with other teams.

## Questions this talk answers

- When is the right time for a growing company to transition from isolated feature development to platform architecture?
- How can a development team successfully convince other internal teams to migrate away from duplicate solutions?
- What operational challenges and responsibilities arise when shifting from a library approach to running a shared production API?

## Technologies

API, SDK

## Tags

api design, architecture, code reuse, data science, microservices, platform engineering, product mindset
