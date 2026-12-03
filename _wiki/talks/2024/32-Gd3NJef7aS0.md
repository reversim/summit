# RAM is your friend - implement FIFO wisely

- Speaker: [Ron Klein](/wiki/speakers/ron-klein.md)
- Event: [Reversim Summit 2024](/wiki/years/2024.md)
- Video: https://www.youtube.com/watch?v=Gd3NJef7aS0
- Transcript: [/transcripts/2024/32-Gd3NJef7aS0.md](/transcripts/2024/32-Gd3NJef7aS0.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Performance](/wiki/topics/performance.md), [Algorithms](/wiki/topics/algorithms.md), [JavaScript](/wiki/topics/javascript.md), [Open Source](/wiki/topics/open-source.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares a practical journey of optimizing memory usage in a complex browser application running on limited hardware. Faced with the challenge of efficiently handling thousands of log and metric messages, the speaker evaluated existing queue implementations in the package ecosystem and found them suboptimal. By combining a singly linked list with ring buffers, the speaker designed a custom, memory-efficient, and dynamic chunk queue. The talk demonstrates how a strong grasp of fundamental data structures can lead to significant performance and memory improvements.

## Key points

- [0:00](https://www.youtube.com/watch?v=Gd3NJef7aS0) The speaker introduces an optimization challenge involving a resource-intensive browser application running on legacy hardware with strict memory constraints.
- [1:11](https://www.youtube.com/watch?v=Gd3NJef7aS0&t=71s) Analyzing common JavaScript queue implementations reveals that arrays have poor shift performance and standard linked lists often use unnecessary pointers.
- [2:12](https://www.youtube.com/watch?v=Gd3NJef7aS0&t=132s) The speaker explains the concept of a ring buffer, which uses a fixed-size array with circular indices managed via the modulo operator.
- [3:27](https://www.youtube.com/watch?v=Gd3NJef7aS0&t=207s) To overcome the fixed-size limitation of ring buffers, the speaker introduces a hybrid chunk queue that chains ring buffers together using a singly linked list.
- [4:27](https://www.youtube.com/watch?v=Gd3NJef7aS0&t=267s) Benchmarks show that the custom chunk queue is faster and significantly leaner, saving megabytes of memory in the application's log shipping mechanism.

## Takeaways

- Inspect third-party package source code to identify hidden inefficiencies or unnecessary memory overhead.
- Do not hesitate to implement custom data structures when standard library options do not fit performance or resource constraints.
- Combine different fundamental data structures, like linked lists and ring buffers, to solve complex performance bottlenecks.

## Questions this talk answers

- Why are native JavaScript arrays inefficient when used as FIFO queues with shift operations?
- How does a ring buffer improve memory locality and performance compared to traditional queues?
- When should a developer choose a hybrid chunk queue over a standard linked list or ring buffer?

## Technologies

JavaScript, npm

## Tags

data structures, javascript, memory management, open source, performance optimization
