# 10 Reasons to be excited about Go

- Speaker: [Dvir Volk](/wiki/speakers/dvir-volk.md)
- Event: [Reversim Summit 2014](/wiki/years/2014.md)
- Video: https://www.youtube.com/watch?v=qvbBSpjbf7o
- Transcript: [/transcripts/2014/50-qvbBSpjbf7o.md](/transcripts/2014/50-qvbBSpjbf7o.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Software Engineering](/wiki/topics/software-engineering.md), [Distributed Systems](/wiki/topics/distributed-systems.md), [Microservices](/wiki/topics/microservices.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the speaker's experience introducing the Go programming language into a production stack to handle high-traffic backend servers. The speaker outlines ten key reasons to be excited about Go, highlighting its simplicity, fast compilation, and built-in concurrency model with goroutines and channels. The audience learns about Go's syntax, the trade-offs of its minimalist design, and how it compares to other languages in terms of performance and productivity.

## Key points

- [0:07](https://www.youtube.com/watch?v=qvbBSpjbf7o&t=7s) The speaker introduces their company's high-traffic backend challenges and the decision to adopt Go for server development.
- [5:49](https://www.youtube.com/watch?v=qvbBSpjbf7o&t=349s) Go was created at Google by C++ developers to simplify building complex, concurrent server systems without unnecessary overhead.
- [8:03](https://www.youtube.com/watch?v=qvbBSpjbf7o&t=483s) Reason one is Go's simple syntax and fast learning curve, offering a minimalist approach with very few keywords and strict formatting.
- [31:19](https://www.youtube.com/watch?v=qvbBSpjbf7o&t=1879s) Go handles object composition through struct embedding instead of traditional class inheritance, using uppercase and lowercase letters to enforce public and private visibility.
- [32:19](https://www.youtube.com/watch?v=qvbBSpjbf7o&t=1939s) Reason two and four cover the extremely fast compiler speed and the robust ecosystem supported by dependency management tools like go get.
- [41:18](https://www.youtube.com/watch?v=qvbBSpjbf7o&t=2478s) Reason six focuses on goroutines and channels as the core mechanisms for lightweight concurrency and safe communication between background tasks.
- [43:25](https://www.youtube.com/watch?v=qvbBSpjbf7o&t=2605s) Go features implicit interfaces where types implement interfaces automatically by matching method signatures, enabling flexible polymorphism and dependency injection.
- [45:36](https://www.youtube.com/watch?v=qvbBSpjbf7o&t=2736s) The speaker discusses the downsides of Go, including the lack of generics, primitive IDE debugging tools, and occasional garbage collector pauses under heavy loads.

## Takeaways

- Adopt Go when you need high concurrency and fast API performance under heavy loads without the complexity of traditional multi-threading.
- Rely on Go's strict formatting and minimalist syntax to keep codebases readable and uniform across the team.
- Use struct embedding and implicit interfaces to achieve object composition and polymorphism without classical inheritance.

## Questions this talk answers

- How does Go handle concurrency compared to languages like Python or Node.js?
- What are the main trade-offs of Go's minimalist design, specifically regarding generics and exception handling?
- How do implicit interfaces work in Go, and how do they replace traditional class inheritance?

## Technologies

Go, Python, C++, Java, Ruby, GCC, GDB

## Tags

backend, concurrency, go, microservices, performance, programming languages
