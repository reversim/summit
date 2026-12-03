# How Scala promotes TDD

- Speaker: [Shai Yalin](/wiki/speakers/shai-yalin.md)
- Event: [Reversim Summit 2013](/wiki/years/2013.md)
- Video: https://www.youtube.com/watch?v=CiJCZpuG6WE
- Transcript: [/transcripts/2013/13-CiJCZpuG6WE.md](/transcripts/2013/13-CiJCZpuG6WE.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Functional Programming](/wiki/topics/functional-programming.md), [Testing](/wiki/topics/testing.md), [Java](/wiki/topics/java.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker argues that Scala is the ideal programming language for practicing Test-Driven Development due to its built-in features. The talk examines how immutability, type safety, pattern matching, and functional constructs eliminate entire classes of bugs and simplify test creation. The speaker also reviews common testing frameworks and mocking libraries available in the Scala ecosystem.

## Key points

- [1:29](https://www.youtube.com/watch?v=CiJCZpuG6WE&t=89s) The speaker outlines the essential programming language features required for strict TDD, including referential transparency and strict type enforcement.
- [2:29](https://www.youtube.com/watch?v=CiJCZpuG6WE&t=149s) An introduction to Scala highlights its multi-paradigm nature, running on the JVM and treating functions as first-class citizens.
- [5:35](https://www.youtube.com/watch?v=CiJCZpuG6WE&t=335s) Case classes in Scala serve as value objects that are immutable by default, ensuring referential transparency and safe domain models.
- [10:57](https://www.youtube.com/watch?v=CiJCZpuG6WE&t=657s) The speaker explains how Scala's type safety, strict generics, and lack of null references through Option monads reduce the number of required test cases.
- [17:21](https://www.youtube.com/watch?v=CiJCZpuG6WE&t=1041s) Traits provide a way to achieve component composition and handle cross-cutting concerns similar to AOP without losing testability.
- [24:59](https://www.youtube.com/watch?v=CiJCZpuG6WE&t=1499s) Futures and promises allow developers to write asynchronous logic cleanly as monadic pipelines, making asynchronous testing deterministic.
- [34:08](https://www.youtube.com/watch?v=CiJCZpuG6WE&t=2048s) The speaker reviews testing and mocking frameworks like Specs2, ScalaTest, JUnit, and ScalaMock, discussing their trade-offs.

## Takeaways

- Leverage immutability by default to make code predictable and eliminate defensive state mutations in tests.
- Use Option and Try monads instead of null checks and checked exceptions to simplify business logic and reduce branching paths.
- Adopt traits for clean code composition and easier unit testing of isolated components.
- Consider starting Scala adoption in an existing Java project by writing tests in Scala.

## Questions this talk answers

- How does Scala's immutability help reduce the number of test cases needed for a component?
- How can you test asynchronous code using Futures deterministically in Scala?
- What are the trade-offs between Specs2 and ScalaTest when writing unit tests?

## Technologies

Scala, Java, Akka, JUnit, Mockito

## Tags

functional programming, immutability, jvm, scala, tdd, unit testing
