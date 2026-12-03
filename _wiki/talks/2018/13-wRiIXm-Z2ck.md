# Micro Frontends Architecture & in practice

- Speaker: [Idan Levin](/wiki/speakers/idan-levin.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=wRiIXm-Z2ck
- Transcript: [/transcripts/2018/13-wRiIXm-Z2ck.md](/transcripts/2018/13-wRiIXm-Z2ck.md)
- Language: Hebrew · Type: talk · Level: advanced
- Topics: [Microservices](/wiki/topics/microservices.md), [Architecture](/wiki/topics/architecture.md), [DevOps](/wiki/topics/devops.md), [JavaScript](/wiki/topics/javascript.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the practical implementation of micro frontends and the architectural challenges of scaling frontend applications alongside backend systems. The speaker details how treating frontends as modular services rather than UI reflections allows teams to work autonomously and achieve continuous delivery. By adopting reactive microservice patterns and leveraging open-source tooling, organizations can establish clear API contracts and robust communication between independent modules. The audience learns how to design scalable frontend architectures that mirror backend microservice principles.

## Key points

- [1:28](https://www.youtube.com/watch?v=wRiIXm-Z2ck&t=88s) The organization decided to build a frontend development platform for micro frontends instead of rewriting their monolithic application from scratch.
- [2:35](https://www.youtube.com/watch?v=wRiIXm-Z2ck&t=155s) Transitioning to vertical feature teams requires changing how systems are planned, moving away from designing based solely on the UI.
- [5:41](https://www.youtube.com/watch?v=wRiIXm-Z2ck&t=341s) Micro frontends should be structured as independent modules containing internal logic and web components used strictly to interface with the DOM.
- [7:45](https://www.youtube.com/watch?v=wRiIXm-Z2ck&t=465s) Relying on direct asynchronous function calls or event buses for inter-module communication creates tight coupling and messy code.
- [11:11](https://www.youtube.com/watch?v=wRiIXm-Z2ck&t=671s) The team adopted an open-source reactive microservices framework to abstract communication and enable continuous delivery in the frontend.
- [14:19](https://www.youtube.com/watch?v=wRiIXm-Z2ck&t=859s) Proxies allow micro frontends to communicate directly through clean JavaScript APIs without routing everything through the backend.
- [24:51](https://www.youtube.com/watch?v=wRiIXm-Z2ck&t=1491s) A dedicated sandbox and tooling environment is essential for developers to interact with APIs and visualize UI components in isolation.

## Takeaways

- Design micro frontends around business domains and APIs rather than UI layouts to ensure loose coupling.
- Establish clear service contracts and proxies to handle inter-module communication cleanly without shared state.
- Leverage reactive microservice paradigms to achieve true autonomy and continuous delivery across frontend teams.

## Questions this talk answers

- How can independent frontend teams communicate without creating tight coupling between modules?
- What are the architectural benefits of treating frontend modules like backend microservices?
- How do you manage continuous delivery and testing in a micro frontend ecosystem?

## Technologies

JavaScript, TypeScript, Node.js, React, Angular, Vue.js, Docker, Kubernetes

## Tags

architecture, continuous delivery, javascript, micro frontends, microservices, scalability
