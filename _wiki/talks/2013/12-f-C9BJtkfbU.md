# Android App to the challenge

- Speaker: [Udi Cohen](/wiki/speakers/udi-cohen.md)
- Event: [Reversim Summit 2013](/wiki/years/2013.md)
- Video: https://www.youtube.com/watch?v=f-C9BJtkfbU
- Transcript: [/transcripts/2013/12-f-C9BJtkfbU.md](/transcripts/2013/12-f-C9BJtkfbU.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Performance](/wiki/topics/performance.md), [Mobile Development](/wiki/topics/mobile-development.md), [Frontend](/wiki/topics/frontend.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores various techniques and built-in tools for analyzing and optimizing the performance of Android applications. The speaker emphasizes the importance of profiling graphics, handling memory efficiently, and utilizing development tools to ensure smooth user interfaces and responsive apps. Attendees learn how to identify bottlenecks related to rendering, garbage collection, and resource usage across different devices.

## Key points

- [4:21](https://www.youtube.com/watch?v=f-C9BJtkfbU&t=261s) Overdraw occurs when pixels are drawn multiple times per frame, which can degrade GPU performance and cause UI stutter.
- [9:44](https://www.youtube.com/watch?v=f-C9BJtkfbU&t=584s) The OpenGL tracing tool allows developers to step through UI rendering commands to identify redundant layout elements.
- [12:55](https://www.youtube.com/watch?v=f-C9BJtkfbU&t=775s) The GFX info tool measures the time taken to draw each frame, helping to detect performance drops and target a smooth 60 frames per second.
- [17:04](https://www.youtube.com/watch?v=f-C9BJtkfbU&t=1024s) Hierarchy Viewer helps analyze layout depth and width, allowing developers to simplify layouts and improve rendering speed.
- [22:29](https://www.youtube.com/watch?v=f-C9BJtkfbU&t=1349s) Traceview helps profile method execution times to pinpoint CPU bottlenecks within the application code.
- [26:55](https://www.youtube.com/watch?v=f-C9BJtkfbU&t=1615s) Memory profiling tools like Allocation Tracker and Eclipse MAT assist in tracking down memory leaks and excessive object allocations.
- [36:35](https://www.youtube.com/watch?v=f-C9BJtkfbU&t=2195s) Strict Mode helps catch bad practices in real-time, such as performing network or disk operations on the main UI thread.
- [41:58](https://www.youtube.com/watch?v=f-C9BJtkfbU&t=2518s) Hardware layers can significantly improve animation performance by caching UI components as textures on the GPU.

## Takeaways

- Aim for an overdraw level of 2x or less by removing unnecessary default backgrounds and using transparent 9-patches.
- Keep layout hierarchies shallow to reduce the time the framework spends measuring and drawing views.
- Always measure performance using profiling tools rather than relying solely on visual inspection.
- Access data members directly within a class instead of using getters and setters to significantly speed up internal access.

## Questions this talk answers

- How can I identify and fix overdraw issues in my Android layouts?
- What tools are available to measure frame rendering times and detect UI lag?
- How can I track down memory leaks and reduce garbage collection frequency in an Android app?

## Technologies

Android, Java, C++, OpenGL, Eclipse

## Tags

android, memory management, optimization, performance, profiling, ui rendering
