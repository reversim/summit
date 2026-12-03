# A Brand new Immune System for a Brand New Google Product

- Speaker: [Itay Maman](/wiki/speakers/itay-maman.md)
- Event: [Reversim Summit 2016](/wiki/years/2016.md)
- Video: https://www.youtube.com/watch?v=R9CfZlbkd2g
- Transcript: [/transcripts/2016/19-R9CfZlbkd2g.md](/transcripts/2016/19-R9CfZlbkd2g.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Testing](/wiki/topics/testing.md), [Microservices](/wiki/topics/microservices.md), [Debugging](/wiki/topics/debugging.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares insights on building an automated immune system to maintain stability for a modern cloud-based web application. The talk focuses on deployment environments, continuous delivery pipelines, and running automated end-to-end tests against real data universes. The speaker argues that focusing on detection rather than prevention is more practical for complex microservices architectures. Ultimately, the audience learns how to balance automated testing, metric correlation, and deployment frequency to reduce the impact of bugs on users.

## Key points

- [4:28](https://www.youtube.com/watch?v=R9CfZlbkd2g&t=268s) The primary goal of an immune system is to reduce the impact of bugs on users and shorten the time users experience service degradation.
- [6:40](https://www.youtube.com/watch?v=R9CfZlbkd2g&t=400s) Detection is prioritized over prevention because in multi-stage pipelines, identifying issues in the preceding stage prevents them from reaching the next.
- [9:55](https://www.youtube.com/watch?v=R9CfZlbkd2g&t=595s) Data universes are dedicated environments such as test, staging, and production that maintain realistic schemas and data for safe migration testing.
- [11:16](https://www.youtube.com/watch?v=R9CfZlbkd2g&t=676s) Deployments are managed across two orthogonal dimensions: code generation revisions and target data universes.
- [18:27](https://www.youtube.com/watch?v=R9CfZlbkd2g&t=1107s) Probers are automated end-to-end tests running continuously against live environments, decoupled from the application release cycle.
- [19:36](https://www.youtube.com/watch?v=R9CfZlbkd2g&t=1176s) Metrics are correlated by joining version deployment timelines with prober error rates to identify faulty software builds.
- [24:04](https://www.youtube.com/watch?v=R9CfZlbkd2g&t=1444s) Social engineering and code review rules prevent developers from breaking prober tests when introducing application changes.
- [31:50](https://www.youtube.com/watch?v=R9CfZlbkd2g&t=1910s) Splitting the build and deploy phases in the automated push pipeline drastically reduces the time it takes for new commits to reach production.

## Takeaways

- Prioritize robust detection mechanisms over striving for impossible 100% prevention.
- Decouple test probers from application deployment cycles to maintain continuous health monitoring.
- Use strict code review guardrails and automated checks to prevent test code and application code mismatches.
- Correlate deployment timestamps directly with monitoring error rates to quickly identify and halt faulty releases.

## Questions this talk answers

- How do you test complex microservices architectures locally when your dependencies and databases are too large to run on a developer machine?
- How can you handle flakiness in automated end-to-end browser tests running against live environments?
- How do you safely test database schema migrations across multiple isolated data environments without impacting real users?

## Technologies

WebDriver

## Tags

automated testing, continuous deployment, devops, microservices, monitoring, reliability
