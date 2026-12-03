# A real life continuous integration war story

- Speaker: [Gil Hoffer](/wiki/speakers/gil-hoffer.md)
- Event: [Reversim Summit 2014](/wiki/years/2014.md)
- Video: https://www.youtube.com/watch?v=ABxbam-C99c
- Transcript: [/transcripts/2014/49-ABxbam-C99c.md](/transcripts/2014/49-ABxbam-C99c.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Infrastructure](/wiki/topics/infrastructure.md), [Testing](/wiki/topics/testing.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the continuous integration and testing journey of a growing startup developing a complex infrastructure product. The speaker details how the team scaled automated testing for a custom hypervisor, a distributed server-side application, and client software across multiple cloud environments. The main argument is that achieving high test coverage and rapid feedback requires a strict culture of ownership, careful management of the trade-offs between feedback time and coverage, and the total elimination of false negatives. Ultimately, the audience learns how to build a robust testing pipeline and balance automation costs with release velocity without sacrificing product quality.

## Key points

- [3:25](https://www.youtube.com/watch?v=ABxbam-C99c&t=205s) Continuous integration involves a trade-off between feedback speed, test coverage, and test cycle costs.
- [6:46](https://www.youtube.com/watch?v=ABxbam-C99c&t=406s) The company integrated test automation infrastructure early in the startup's lifecycle rather than relying on a traditional manual QA team.
- [16:55](https://www.youtube.com/watch?v=ABxbam-C99c&t=1015s) The team uses a combination of their own product, configuration management tools, and continuous integration servers to easily spin up exact copies of production environments.
- [39:57](https://www.youtube.com/watch?v=ABxbam-C99c&t=2397s) Feature toggles were implemented across all components to manage rapid development without disruptive branching.
- [1:07:57](https://www.youtube.com/watch?v=ABxbam-C99c&t=4077s) The continuous integration system must use the exact same deployment and configuration management mechanisms as production.
- [1:44:57](https://www.youtube.com/watch?v=ABxbam-C99c&t=6297s) False negatives are deadly because they train developers to ignore broken builds and degrade trust in the feedback system.

## Takeaways

- Treat false negatives as critical bugs and immediately disable or fix flaky tests to preserve team trust in the feedback loop.
- Ensure that your test deployment pipeline uses the exact same mechanisms as your production deployment to prevent environment drift.
- Implement feature toggles across the entire stack to safely test code paths and decouple deployment from feature release.

## Questions this talk answers

- How can a development team maintain fast feedback loops while running heavy system and integration tests?
- What strategies can be used to eliminate false negatives in automated test suites?
- How do you effectively test data and upgrade compatibility in a continuous integration environment?

## Technologies

Java, Spring, Hibernate, PostgreSQL, Cassandra, Hazelcast, Python, Selenium, Chef, Jenkins, Artifactory, Linux, Windows, OS X, AWS, KVM

## Tags

continuous integration, feature flags, hypervisor, infrastructure, qa strategy, test automation
