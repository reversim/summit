# Functional Reactive Programming: What Does It Solve? Does It Solve Things? Let's Fi...

- Speaker: [Netta Bondy](/wiki/speakers/netta-bondy.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=bLv9J0B8ySQ
- Transcript: [/transcripts/2019/39-bLv9J0B8ySQ.md](/transcripts/2019/39-bLv9J0B8ySQ.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Functional Programming](/wiki/topics/functional-programming.md), [Frontend](/wiki/topics/frontend.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores Functional Reactive Programming (FRP) and examines whether it truly solves common software engineering challenges. The speaker discusses the core concepts of reactive programming, such as streams and operators, and applies them to typical frontend problems like consistency, entropy, and responsiveness. Finally, the talk weighs the benefits of FRP against its drawbacks, including a steep learning curve and a lack of standard architectural patterns.

## Key points

- [2:12](https://www.youtube.com/watch?v=bLv9J0B8ySQ&t=132s) A casual conversation with a framework core team member about whether a UI library is reactive sparked the speaker's curiosity about FRP.
- [3:14](https://www.youtube.com/watch?v=bLv9J0B8ySQ&t=194s) Reactive programming is based on types representing data that changes over time, commonly implemented as streams.
- [4:15](https://www.youtube.com/watch?v=bLv9J0B8ySQ&t=255s) FRP enables declarative data representation, minimizes variable mutations, and establishes a clear separation of concerns.
- [6:24](https://www.youtube.com/watch?v=bLv9J0B8ySQ&t=384s) Functional Reactive Programming combines reactive streams with pure operators to manipulate data as first-class members.
- [10:45](https://www.youtube.com/watch?v=bLv9J0B8ySQ&t=645s) To objectively evaluate FRP, the speaker uses a set of universal frontend challenges including consistency, entropy, and responsiveness.
- [14:41](https://www.youtube.com/watch?v=bLv9J0B8ySQ&t=881s) Modeling a like button feature with reactive streams shows how to maintain consistent state across multiple UI views.
- [22:20](https://www.youtube.com/watch?v=bLv9J0B8ySQ&t=1340s) Adopting FRP comes with costs such as a steep learning curve due to a paradigm shift, required architectural commitment, and a lack of industry-standard architecture.
- [24:37](https://www.youtube.com/watch?v=bLv9J0B8ySQ&t=1477s) Despite the costs, the benefits of FRP—like deterministic, readable, and maintainable asynchronous code—outweigh the disadvantages.

## Takeaways

- Use reactive streams to represent data that changes over time declaratively rather than manually mutating variables.
- Leverage operators to manipulate data streams cleanly before they reach consumer components.
- Evaluate the learning curve and architectural commitment required before introducing FRP to a large codebase.

## Questions this talk answers

- What problems does Functional Reactive Programming actually solve in frontend development?
- How do reactive streams and operators help maintain data consistency across multiple UI components?
- What are the main trade-offs and costs of adopting FRP in a large-scale application?

## Technologies

JavaScript, Angular, React

## Tags

asynchronous programming, frontend architecture, functional reactive programming, state management, streams
