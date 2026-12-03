# 5 Mistakes We Made in A/B Testing (We Made Them so You Don’t Have To!)

- Speaker: [Nurit Moscovici](/wiki/speakers/nurit-moscovici.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=Lh4c2Pp5wW8
- Transcript: [/transcripts/2022/22-Lh4c2Pp5wW8.md](/transcripts/2022/22-Lh4c2Pp5wW8.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Product Management](/wiki/topics/product-management.md), [Data Science](/wiki/topics/data-science.md), [Testing](/wiki/topics/testing.md), [Architecture](/wiki/topics/architecture.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the common pitfalls encountered when implementing A/B testing in backend systems, drawing from real experiences at a large-scale recommendation platform. The speaker outlines five major mistakes, ranging from ignoring statistical significance and running tests for insufficient durations to introducing overlaps and side effects between variants. Through these examples, the audience learns how to properly design, monitor, and evaluate backend experiments without corrupting data. Ultimately, the talk demonstrates how proper A/B testing can serve as a powerful tool for safe feature rollouts and data-driven engineering decisions.

## Key points

- [1:14](https://www.youtube.com/watch?v=Lh4c2Pp5wW8&t=74s) Relying on initial positive lifts without checking statistical significance can lead to false conclusions.
- [3:33](https://www.youtube.com/watch?v=Lh4c2Pp5wW8&t=213s) A/B testing is not just for marketing and UI; it is a valuable tool for backend engineering to measure system changes safely.
- [13:00](https://www.youtube.com/watch?v=Lh4c2Pp5wW8&t=780s) Running tests for too short a time fails to account for temporal biases like weekly or hourly user behavior patterns.
- [16:11](https://www.youtube.com/watch?v=Lh4c2Pp5wW8&t=971s) Unintentional overlap between different active tests in the system can cross-contaminate results and skew metrics.
- [20:36](https://www.youtube.com/watch?v=Lh4c2Pp5wW8&t=1236s) Choosing the wrong metrics makes it difficult to understand the true global impact of an experiment.
- [22:53](https://www.youtube.com/watch?v=Lh4c2Pp5wW8&t=1373s) Shared backend components can create hidden side effects between control and variant groups, invalidating the experiment.

## Takeaways

- Always calculate statistical significance and ensure you have gathered enough data before declaring a test successful.
- Run experiments for at least a full week to account for daily and weekly behavioral variations in user traffic.
- Implement clear visibility dashboards and share organizational best practices to prevent overlapping test configurations and shared-state side effects.

## Questions this talk answers

- How can backend engineers integrate A/B testing into their infrastructure safely without hurting performance?
- What are the best practices for avoiding test overlap and side effects when running multiple experiments simultaneously?
- How do you determine the correct sample size and duration for a backend A/B test?

## Tags

ab testing, backend development, data analysis, experimentation, software engineering best practices, statistics
