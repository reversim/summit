# Functional programming in Javascript

- Speaker: [Yoav Rubin](/wiki/speakers/yoav-rubin.md)
- Event: [Reversim Summit 2014](/wiki/years/2014.md)
- Video: https://www.youtube.com/watch?v=bU_apDqC5fM
- Transcript: [/transcripts/2014/41-bU_apDqC5fM.md](/transcripts/2014/41-bU_apDqC5fM.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [JavaScript](/wiki/topics/javascript.md), [Functional Programming](/wiki/topics/functional-programming.md), [Algorithms](/wiki/topics/algorithms.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores functional programming concepts applied to JavaScript, focusing on how to leverage closures, higher-order functions, and lazy evaluation techniques. The main argument is that understanding JavaScript's underlying object model and functional programming paradigms helps developers avoid common pitfalls and write more expressive, maintainable code. The audience learns how to implement memoization, trampolining to prevent stack overflows, and custom infinite streams.

## Key points

- [5:16](https://www.youtube.com/watch?v=bU_apDqC5fM&t=316s) Functional programming models software around data and functions rather than classes and mutable object states.
- [9:51](https://www.youtube.com/watch?v=bU_apDqC5fM&t=591s) In JavaScript, objects, arrays, and functions are all fundamentally maps of key-value pairs.
- [29:05](https://www.youtube.com/watch?v=bU_apDqC5fM&t=1745s) Closures allow inner functions to retain access to outer scope variables even after the outer function has finished executing, enabling memoization.
- [36:03](https://www.youtube.com/watch?v=bU_apDqC5fM&t=2163s) Higher-order methods on arrays like map, filter, and reduce provide declarative abstractions that prevent common bugs associated with manual loops.
- [41:20](https://www.youtube.com/watch?v=bU_apDqC5fM&t=2480s) Decompleting execution patterns separates the definition of a computation from the command to execute it.
- [43:26](https://www.youtube.com/watch?v=bU_apDqC5fM&t=2606s) Trampolining allows developers to achieve tail-call optimization in JavaScript and avoid stack overflow errors in recursive functions.
- [53:10](https://www.youtube.com/watch?v=bU_apDqC5fM&t=3190s) Infinite streams can be implemented using objects that hold a current value and a continuation function to compute the next value lazily.

## Takeaways

- Avoid manual for-loops over arrays in JavaScript and use higher-order functions like map, filter, and reduce instead.
- Use closures to encapsulate state and implement memoization for performance optimization.
- Apply trampolining and continuation-passing style to handle deep recursion safely without blowing the call stack.

## Questions this talk answers

- How can I prevent stack overflow errors when using recursion in JavaScript?
- What are the performance and memory trade-offs of using memoization and closures?
- How do higher-order array methods help avoid common loop bugs like off-by-one errors?

## Technologies

JavaScript

## Tags

closures, functional programming, javascript, memoization, recursion, streams
