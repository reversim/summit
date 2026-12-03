# Continuous Deployment at scale

- Speaker: [Itai Hochman](/wiki/speakers/itai-hochman.md)
- Event: [Reversim Summit 2013](/wiki/years/2013.md)
- Video: https://www.youtube.com/watch?v=phFcnLfB2fY
- Transcript: [/transcripts/2013/15-phFcnLfB2fY.md](/transcripts/2013/15-phFcnLfB2fY.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [DevOps](/wiki/topics/devops.md), [Agile](/wiki/topics/agile.md), [Microservices](/wiki/topics/microservices.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares how the engineering team implements continuous deployment to release software to production multiple times a day. The talk emphasizes that successful continuous deployment relies on a strong culture of trust, microservices architecture, and robust automated testing rather than rigid release gates. The audience learns how to shorten development cycles, handle rollouts safely with feature flags, and foster rapid learning from failures.

## Key points

- [2:23](https://www.youtube.com/watch?v=phFcnLfB2fY&t=143s) Continuous deployment is a work culture that relies on releasing software versions to production multiple times a day.
- [4:30](https://www.youtube.com/watch?v=phFcnLfB2fY&t=270s) The practice draws inspiration from Agile, cloud services, and Lean manufacturing principles focused on eliminating waste.
- [10:24](https://www.youtube.com/watch?v=phFcnLfB2fY&t=624s) Instead of focusing purely on Mean Time Between Failures, cloud systems should optimize for Mean Time To Repair.
- [14:24](https://www.youtube.com/watch?v=phFcnLfB2fY&t=864s) Developers are fully trusted owners of their tasks, making architecture, design, and deployment decisions independently.
- [27:43](https://www.youtube.com/watch?v=phFcnLfB2fY&t=1663s) Development happens directly on the trunk without branches, supported by thousands of automated unit tests.
- [29:46](https://www.youtube.com/watch?v=phFcnLfB2fY&t=1786s) Feature flags are used inside the code to safely test and roll out new functionality without exposing unfinished work.
- [33:57](https://www.youtube.com/watch?v=phFcnLfB2fY&t=2037s) Team retrospectives analyze failures deeply using the five whys methodology to continuously improve the immune system.
- [48:47](https://www.youtube.com/watch?v=phFcnLfB2fY&t=2927s) The system is split into over fifty small, dedicated microservices that can be deployed independently within fifteen minutes.

## Takeaways

- Commit code frequently in small, atomic chunks directly to the main trunk to detect integration issues early.
- Optimize for fast recovery times by investing in a reliable automated testing immune system rather than trying to prevent all failures.
- Use feature flags to decouple code deployment from feature release, enabling safe production rollouts.
- Treat developers as owners who are fully responsible for testing, monitoring, and validating the business value of their features.

## Questions this talk answers

- How can a development team transition from lengthy release cycles to continuous deployment multiple times a day?
- What strategies and automated testing layers are necessary to maintain stability when deploying directly to production?
- How do you handle code integration and prevent broken builds when working without feature branches on a shared trunk?

## Technologies

SVN, TeamCity, Selenium, JUnit, Tomcat

## Tags

agile, automation, continuous deployment, devops, feature flags, lean, microservices
