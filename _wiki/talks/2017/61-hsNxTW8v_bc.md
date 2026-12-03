# One platform to rule them all

- Speaker: [Moshe Eshel](/wiki/speakers/moshe-eshel.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=hsNxTW8v_bc
- Transcript: [/transcripts/2017/61-hsNxTW8v_bc.md](/transcripts/2017/61-hsNxTW8v_bc.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Developer Experience](/wiki/topics/developer-experience.md), [DevOps](/wiki/topics/devops.md), [Microservices](/wiki/topics/microservices.md), [Infrastructure](/wiki/topics/infrastructure.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the challenges an organization faces when transitioning from a monolithic architecture to microservices and how creating an internal platform can solve them. The speaker shares their journey of encountering steep learning curves and fragmented infrastructure while trying to scale microservices adoption. By developing a unified self-service platform, the organization standardized infrastructure, streamlined deployments, and significantly reduced friction for developers. Ultimately, the audience learns how to design internal tooling that empowers teams to deliver features faster without sacrificing operational quality.

## Key points

- [0:10](https://www.youtube.com/watch?v=hsNxTW8v_bc&t=10s) The speaker introduces the challenge of working with modern buzzwords like DevOps, continuous integration, and microservices in a growing organization.
- [3:28](https://www.youtube.com/watch?v=hsNxTW8v_bc&t=208s) Despite having around 40 microservices, most development work at the company still happened inside large legacy monoliths, leading to integration bottlenecks.
- [7:32](https://www.youtube.com/watch?v=hsNxTW8v_bc&t=452s) An analysis of organizational friction revealed that lack of standardized infrastructure and steep learning curves for developers were hindering microservices adoption.
- [12:41](https://www.youtube.com/watch?v=hsNxTW8v_bc&t=761s) The organization decided to build a centralized internal platform to automate microservices creation and enforce best practices.
- [24:15](https://www.youtube.com/watch?v=hsNxTW8v_bc&t=1455s) The platform was built to provide a self-service command-line tool allowing developers to easily spin up environments and manage services.
- [28:49](https://www.youtube.com/watch?v=hsNxTW8v_bc&t=1729s) Core components of the platform handle cloud provisioning and deployment configurations automatically behind the scenes.
- [35:18](https://www.youtube.com/watch?v=hsNxTW8v_bc&t=2118s) Testing strategies rely heavily on API contracts and isolated components rather than fragile, long-running end-to-end integration tests.

## Takeaways

- Build internal platforms to abstract away complex infrastructure and lower the barrier for adopting new architectural patterns.
- Enforce operational consistency and best practices through automation rather than relying solely on documentation and training.
- Encourage teams to rely on API contracts and proper mocking to make microservices testing faster and more reliable.

## Questions this talk answers

- How can an organization encourage developers to adopt microservices when building infrastructure from scratch takes too much time?
- What is the best way to handle infrastructure provisioning and deployment standardization across dozens of microservices?
- How should teams approach integration and contract testing in a microservices environment without depending heavily on the monolith?

## Technologies

Docker, Jenkins, AWS, GitHub, Amazon ECS

## Tags

developer experience, devops, infrastructure automation, internal developer platform, microservices, monolith to microservices
