# Simple, Battle Proven, Microservices Strategy

- Speaker: [Erez Lotan](/wiki/speakers/erez-lotan.md)
- Event: [Reversim Summit 2016](/wiki/years/2016.md)
- Video: https://www.youtube.com/watch?v=Rc1K1CXjb7s
- Transcript: [/transcripts/2016/21-Rc1K1CXjb7s.md](/transcripts/2016/21-Rc1K1CXjb7s.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Architecture](/wiki/topics/architecture.md), [Microservices](/wiki/topics/microservices.md), [Testing](/wiki/topics/testing.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores practical architectural and cultural strategies for building and maintaining microservices effectively. The speaker argues that while technology choices matter, the success of a microservices architecture fundamentally relies on human factors, strict boundary isolation, and robust automation. The audience learns how to design clean APIs, structure comprehensive test pyramids, implement automated continuous delivery pipelines, and manage backward compatibility.

## Key points

- [4:58](https://www.youtube.com/watch?v=Rc1K1CXjb7s&t=298s) The primary value of microservices is reducing scope, which allows developers to focus on smaller problems and fit the context within human cognitive limits.
- [7:23](https://www.youtube.com/watch?v=Rc1K1CXjb7s&t=443s) Services require strict boundaries and isolation to maintain independence and minimize unexpected side effects from external components.
- [10:46](https://www.youtube.com/watch?v=Rc1K1CXjb7s&t=646s) Client libraries are discouraged because they tightly couple services and undermine the core goal of isolation.
- [17:38](https://www.youtube.com/watch?v=Rc1K1CXjb7s&t=1058s) Development speed is a direct function of the level of test automation and deployment pipeline maturity.
- [23:04](https://www.youtube.com/watch?v=Rc1K1CXjb7s&t=1384s) A robust test strategy should include unit tests, component tests at service boundaries, integration tests, and production smoke tests.
- [38:07](https://www.youtube.com/watch?v=Rc1K1CXjb7s&t=2287s) Continuous delivery requires immutable infrastructure and automated deployment pipelines that execute successfully on every commit.
- [39:16](https://www.youtube.com/watch?v=Rc1K1CXjb7s&t=2356s) Backward compatibility of APIs, data structures, and internal logic must be carefully managed to prevent breaking changes.

## Takeaways

- Build strict boundaries around each microservice to isolate it from external dependencies and failures.
- Avoid sharing client libraries between services to prevent tight coupling and hidden dependencies.
- Automate testing and deployment pipelines so that software can be deployed safely and frequently without human intervention.

## Questions this talk answers

- How can we avoid tight coupling when multiple microservices need to communicate with each other?
- What is the best way to structure automated tests for microservices without slowing down the development cycle?
- How do we handle backward compatibility when evolving data schemas and service APIs in production?

## Technologies

Git, Jenkins, Docker

## Tags

architecture, automation, continuous delivery, devops, microservices, testing
