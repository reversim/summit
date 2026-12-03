# Performance Limitations of React Native and How to Overcome Them

- Speaker: [Tal Kol](/wiki/speakers/tal-kol.md)
- Event: [Reversim Summit 2016](/wiki/years/2016.md)
- Video: https://www.youtube.com/watch?v=VOBHQCQ9Xs4
- Transcript: [/transcripts/2016/05-VOBHQCQ9Xs4.md](/transcripts/2016/05-VOBHQCQ9Xs4.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Mobile Development](/wiki/topics/mobile-development.md), [Architecture](/wiki/topics/architecture.md), [JavaScript](/wiki/topics/javascript.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the performance limitations of React Native and demonstrates how to overcome them by minimizing cross-bridge traffic. The speaker shares insights from rebuilding a massive production mobile application using React Native, highlighting the balance between cross-platform productivity and native performance. The audience learns architectural strategies, such as utilizing declarative animation drivers and keeping business logic in JavaScript while selectively applying native modules. Ultimately, the talk shows that React Native does not replace native development entirely, but rather integrates it where performance is critical.

## Key points

- [0:00](https://www.youtube.com/watch?v=VOBHQCQ9Xs4) The speaker introduces the topic of React Native performance and sets out to analyze whether the cross-platform technology measures up to native apps.
- [8:21](https://www.youtube.com/watch?v=VOBHQCQ9Xs4&t=501s) The speaker clarifies that the user interface rendered by React Native is entirely native, while JavaScript runs behind the scenes to manage behavior.
- [14:12](https://www.youtube.com/watch?v=VOBHQCQ9Xs4&t=852s) Performance bottlenecks in React Native stem primarily from the bridge that passes serialized data back and forth between the JavaScript and native threads.
- [18:26](https://www.youtube.com/watch?v=VOBHQCQ9Xs4&t=1106s) React and React Native mitigate bridge overhead by using a virtual DOM and asynchronous batch updates instead of synchronous frame-by-frame communication.
- [21:33](https://www.youtube.com/watch?v=VOBHQCQ9Xs4&t=1293s) Naive implementations of high-frequency interactions like swipe gestures result in excessive bridge traffic that ruins animation performance.
- [22:33](https://www.youtube.com/watch?v=VOBHQCQ9Xs4&t=1353s) Developers can overcome performance limits by either implementing critical performance paths in native code or using declarative JavaScript animation drivers.

## Takeaways

- Keep the number of data passes across the bridge to an absolute minimum to ensure smooth 60 frames-per-second performance.
- Use declarative animation libraries like Animated to process frames efficiently without triggering synchronous bridge traffic.
- Retain native development skills and engineers within the organization to handle low-level performance bottlenecks when necessary.

## Questions this talk answers

- Why does bridge communication cause performance bottlenecks in React Native applications?
- How do virtual DOM and asynchronous updates prevent UI lag?
- When should a developer drop down to native code instead of relying purely on JavaScript?

## Technologies

React Native, React, JavaScript, iOS, Android, Objective-C, Swift, Java

## Tags

architecture, cross platform, javascript, mobile performance, react native
