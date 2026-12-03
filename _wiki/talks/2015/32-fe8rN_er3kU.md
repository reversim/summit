# Experimenting on Humans - Advanced A-B Testing

- Speaker: [Talya Gendler](/wiki/speakers/talya-gendler.md)
- Event: [Reversim Summit 2015](/wiki/years/2015.md)
- Video: https://www.youtube.com/watch?v=fe8rN_er3kU
- Transcript: [/transcripts/2015/32-fe8rN_er3kU.md](/transcripts/2015/32-fe8rN_er3kU.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Product Management](/wiki/topics/product-management.md), [Agile](/wiki/topics/agile.md), [DevOps](/wiki/topics/devops.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses how the company uses A-B testing as a core software development philosophy for nearly every change introduced in production. The talk details the internal third-generation experimentation platform, highlighting how product managers can independently control experiment rollouts, monitor conversions, and handle failures gracefully. The speaker shares real-world case studies of failed experiments, best practices for maintaining user experience consistency, and how the organization deals with the complexity of running hundreds of simultaneous experiments. Ultimately, the audience learns how to embed experimentation into the development lifecycle while avoiding common pitfalls.

## Key points

- [1:10](https://www.youtube.com/watch?v=fe8rN_er3kU&t=70s) The company uses A-B testing as a fundamental development philosophy, running a massive number of production changes and experiments.
- [3:22](https://www.youtube.com/watch?v=fe8rN_er3kU&t=202s) Every A-B test must conclude with clear data and metrics to determine whether a feature succeeded or failed based on user conversion.
- [5:37](https://www.youtube.com/watch?v=fe8rN_er3kU&t=337s) An internal experimentation platform allows product managers to independently manage experiment percentages, start dates, and rollouts after initial code deployment.
- [8:00](https://www.youtube.com/watch?v=fe8rN_er3kU&t=480s) A real-world case study demonstrates that even well-intentioned changes can fail drastically if they disrupt the natural user flow.
- [16:28](https://www.youtube.com/watch?v=fe8rN_er3kU&t=988s) The pause feature allows halting new users from entering a failing experiment while ensuring existing users maintain their current experience.
- [20:52](https://www.youtube.com/watch?v=fe8rN_er3kU&t=1252s) Consistent user experiences are maintained across sessions by using persistent identifiers for logged-in users while acknowledging the limitations of anonymous users.
- [24:22](https://www.youtube.com/watch?v=fe8rN_er3kU&t=1462s) Running hundreds of concurrent experiments introduces organizational and debugging complexity, requiring specialized override and tracking tools.
- [30:43](https://www.youtube.com/watch?v=fe8rN_er3kU&t=1843s) Feature flags and experiments greatly facilitate safe deployments, internal testing with employees, and dynamic configuration.

## Takeaways

- Treat A-B testing as a development philosophy rather than a mere UI check to validate every new feature before full release.
- Implement a mechanism to pause experiments safely so that struggling features can be halted without disrupting active users.
- Rely on persistent user identifiers to ensure consistent experiment buckets across multiple devices and sessions.

## Questions this talk answers

- How can a development team build an internal A-B testing and feature flagging platform that empowers product managers?
- What strategies can be used to maintain a consistent user experience when a user accesses an application from multiple devices during an active experiment?
- How do you handle the architectural and debugging complexities of running hundreds of simultaneous experiments in production?

## Technologies

GitHub

## Tags

a/b testing, data-driven development, experiment-driven development, feature flags, product management, production deployments
