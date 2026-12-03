# Building Network and Battery Efficient Apps

- Speaker: [Ran Nachmani](/wiki/speakers/ran-nachmani.md)
- Event: [Reversim Summit 2013](/wiki/years/2013.md)
- Video: https://www.youtube.com/watch?v=EHgtBq2zz4Q
- Transcript: [/transcripts/2013/16-EHgtBq2zz4Q.md](/transcripts/2013/16-EHgtBq2zz4Q.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Mobile Development](/wiki/topics/mobile-development.md), [Performance](/wiki/topics/performance.md), [Networking](/wiki/topics/networking.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explains how mobile network radios operate and how poorly written apps can severely drain device batteries. The main argument is that cellular radios consume a massive amount of power when active and remain powered on in high-energy states long after data transfer stops. By understanding these radio states and avoiding common pitfalls like burst traffic and unmanaged sockets, developers can significantly improve battery efficiency. The audience learns practical techniques and tools to optimize network usage in mobile apps.

## Key points

- [2:17](https://www.youtube.com/watch?v=EHgtBq2zz4Q&t=137s) Cellular communication relies on radio hardware, which is a limited and expensive physical resource managed dynamically by cell towers.
- [5:27](https://www.youtube.com/watch?v=EHgtBq2zz4Q&t=327s) The mobile radio operates in distinct power states, transitioning between Idle, Dedicated Channel (DCH), and intermediate states like Forward Access Channel (FACH).
- [6:28](https://www.youtube.com/watch?v=EHgtBq2zz4Q&t=388s) The DCH state provides maximum bandwidth but consumes up to 400 times more power than the Idle state, making it the biggest battery drainer on the device.
- [9:31](https://www.youtube.com/watch?v=EHgtBq2zz4Q&t=571s) After data transmission ceases, the radio remains in high-power tail states for several seconds before returning to Idle, wasting energy.
- [14:53](https://www.youtube.com/watch?v=EHgtBq2zz4Q&t=893s) Periodic data transfers, such as frequent analytics uploads, repeatedly wake up the radio and keep it in high-power states, destroying battery life.
- [22:11](https://www.youtube.com/watch?v=EHgtBq2zz4Q&t=1331s) Poor connection management, such as leaving sockets open or frequently opening and closing TCP connections, triggers unnecessary radio activity.
- [37:28](https://www.youtube.com/watch?v=EHgtBq2zz4Q&t=2248s) Developers should optimize network calls by batching data together, utilizing caching, and switching to Wi-Fi when available.
- [40:34](https://www.youtube.com/watch?v=EHgtBq2zz4Q&t=2434s) The Application Resource Optimizer (ARO) tool helps developers monitor and analyze network traffic and energy consumption in mobile apps.

## Takeaways

- Batch network requests together to avoid constant radio state transitions and reduce battery drain.
- Avoid frequent periodic background transfers and keep-alive pings that unnecessarily keep the radio active.
- Implement proper HTTP caching to prevent downloading duplicate and unchanged content repeatedly.

## Questions this talk answers

- Why do small periodic network requests consume so much battery on mobile devices?
- How does the cellular radio state machine impact app energy efficiency?
- What are the best practices for managing TCP connections and caching in mobile applications?

## Technologies

Android, iOS, TCP, HTTP

## Tags

android, battery life, ios, mobile performance, networking, optimization, tcp
