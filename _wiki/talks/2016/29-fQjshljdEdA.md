# Cloud Patterns

- Speaker: [Tamir Dresher](/wiki/speakers/tamir-dresher.md)
- Event: [Reversim Summit 2016](/wiki/years/2016.md)
- Video: https://www.youtube.com/watch?v=fQjshljdEdA
- Transcript: [/transcripts/2016/29-fQjshljdEdA.md](/transcripts/2016/29-fQjshljdEdA.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Distributed Systems](/wiki/topics/distributed-systems.md), [Cloud Computing](/wiki/topics/cloud.md), [Scalability](/wiki/topics/scalability.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores architectural patterns and best practices for building efficient cloud applications. The speaker discusses how to optimize storage, computing, and error handling to reduce costs and improve scalability in the cloud. Listeners learn practical strategies such as utilizing content delivery networks, asynchronous messaging queues, and fault-tolerance mechanisms.

## Key points

- [5:48](https://www.youtube.com/watch?v=fQjshljdEdA&t=348s) Serving static files directly from the main web server increases compute load and wastes expensive resources.
- [8:04](https://www.youtube.com/watch?v=fQjshljdEdA&t=484s) Moving static content to cloud storage accounts improves availability and reduces compute server bottlenecks.
- [12:55](https://www.youtube.com/watch?v=fQjshljdEdA&t=775s) Content delivery networks help distribute global traffic and lower latency for static assets.
- [28:55](https://www.youtube.com/watch?v=fQjshljdEdA&t=1735s) Traditional synchronous architectures in distributed computing lead to bottlenecks and poor scalability under heavy load.
- [30:36](https://www.youtube.com/watch?v=fQjshljdEdA&t=1836s) Transitioning to a message-centric architecture using queues decouples front-end requests from backend processing.
- [40:41](https://www.youtube.com/watch?v=fQjshljdEdA&t=2441s) Handling poison messages and dead letters prevents systems from getting stuck in infinite processing loops.
- [40:41](https://www.youtube.com/watch?v=fQjshljdEdA&t=2441s) Implementing retry mechanisms with exponential backoff helps gracefully recover from transient network failures.
- [40:41](https://www.youtube.com/watch?v=fQjshljdEdA&t=2441s) Circuit breaker patterns prevent applications from repeatedly hammering failing services.

## Takeaways

- Offload static files from web servers to cloud storage and use a CDN to handle high traffic spikes.
- Adopt asynchronous message queues to decouple services and smooth out workload spikes.
- Implement robust error-handling patterns like retries with backoff and circuit breakers.
- Externalize application configuration to storage accounts to update settings without redeploying.

## Questions this talk answers

- How can I prevent my web servers from becoming overloaded when serving static files in the cloud?
- What is the best way to handle failing messages in a queue without crashing the entire processing pipeline?
- How do I implement resilient error handling for transient failures when communicating with external services?

## Technologies

Azure, AWS, S3, IIS, Polly, .NET

## Tags

asynchronous processing, cloud architecture, cost optimization, fault tolerance, scalability, storage
