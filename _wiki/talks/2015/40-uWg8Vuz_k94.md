# Ignites, Loop into the Javascript Event Loop

- Speaker: [Yonatan Mevorach](/wiki/speakers/yonatan-mevorach.md)
- Event: [Reversim Summit 2015](/wiki/years/2015.md)
- Video: https://www.youtube.com/watch?v=uWg8Vuz_k94
- Transcript: [/transcripts/2015/40-uWg8Vuz_k94.md](/transcripts/2015/40-uWg8Vuz_k94.md)
- Language: Hebrew · Type: ignite · Level: intermediate
- Topics: [Distributed Systems](/wiki/topics/distributed-systems.md), [JavaScript](/wiki/topics/javascript.md), [Performance](/wiki/topics/performance.md), [Frontend](/wiki/topics/frontend.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how concurrency works under the hood in JavaScript, contrasting thread-based models with event-driven architectures. The speaker explains the single-threaded nature of JavaScript, the execution stack, the heap, the event queue, and the event loop. Finally, the audience learns how to prevent UI blocking when executing heavy computations by leveraging web workers or breaking tasks into asynchronous chunks using timeouts.

## Key points

- [0:07](https://www.youtube.com/watch?v=uWg8Vuz_k94&t=7s) JavaScript is an event-driven language rather than a thread-based one, which prevents bottlenecks when handling multiple operations.
- [1:08](https://www.youtube.com/watch?v=uWg8Vuz_k94&t=68s) JavaScript is single-threaded, meaning code runs to completion without race conditions, but long-running tasks will completely block the browser.
- [1:08](https://www.youtube.com/watch?v=uWg8Vuz_k94&t=68s) Asynchronous operations like network requests or timers are offloaded to the browser environment rather than executed directly by JavaScript.
- [2:18](https://www.youtube.com/watch?v=uWg8Vuz_k94&t=138s) Completed asynchronous tasks place their callbacks into the event queue, waiting for the execution stack to empty.
- [3:18](https://www.youtube.com/watch?v=uWg8Vuz_k94&t=198s) The event loop continuously checks if there are events in the queue to process and pushes them to the stack when the stack is clear.
- [3:18](https://www.youtube.com/watch?v=uWg8Vuz_k94&t=198s) Heavy native JavaScript computations that do not use asynchronous APIs can block the main thread and freeze the user interface.
- [3:18](https://www.youtube.com/watch?v=uWg8Vuz_k94&t=198s) Solutions for heavy computations include using web workers, iframes, or splitting tasks into smaller chunks using set timeout.
- [4:33](https://www.youtube.com/watch?v=uWg8Vuz_k94&t=273s) Node.js was created to utilize an event-driven and event-loop server architecture rather than just enabling front-end developers to write backend code.

## Takeaways

- Avoid writing long-running synchronous code in JavaScript to prevent freezing the browser interface.
- Use asynchronous patterns like callbacks, web workers, or timed chunking to keep applications responsive.
- Understand the event loop and event queue mechanism to effectively debug asynchronous code execution order.

## Questions this talk answers

- How does the JavaScript event loop handle asynchronous callbacks?
- Why does a long-running script freeze the browser UI in a single-threaded environment?
- What are the best practices for preventing UI blocking during heavy computations in JavaScript?

## Technologies

JavaScript, Node.js

## Tags

asynchronous, concurrency, event loop, javascript, performance, single threaded, web workers
