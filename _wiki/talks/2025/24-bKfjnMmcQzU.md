# The Illusion of Success: Rethinking Frontend Monitoring

- Speaker: [Boris Litvinsky](/wiki/speakers/boris-litvinsky.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=bKfjnMmcQzU
- Transcript: [/transcripts/2025/24-bKfjnMmcQzU.md](/transcripts/2025/24-bKfjnMmcQzU.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [Software Engineering](/wiki/topics/software-engineering.md), [Frontend](/wiki/topics/frontend.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses the limitations of traditional frontend monitoring tools, which often focus on technical logs and generic performance metrics while failing to capture whether the product actually works for the user. To solve this, the speaker presents a methodology developed to track user success rates and action completion times based on product definitions rather than just technical signals. The audience learns how to implement custom frontend instrumentation using business-driven metrics to detect real user friction and streamline debugging.

## Key points

- [4:08](https://www.youtube.com/watch?v=bKfjnMmcQzU&t=248s) Traditional monitoring can show a successful backend response while the user is still unable to complete their intended task in the frontend.
- [5:43](https://www.youtube.com/watch?v=bKfjnMmcQzU&t=343s) Standard frontend monitoring tools collect logs and events, but they do not automatically tell you if the product is actually working or if the user reached their goal.
- [7:37](https://www.youtube.com/watch?v=bKfjnMmcQzU&t=457s) While Core Web Vitals are important performance metrics, they often miss the big picture and remain disconnected from the actual user intent.
- [15:15](https://www.youtube.com/watch?v=bKfjnMmcQzU&t=915s) Users care about the total time it takes to complete a specific action from start to finish, regardless of individual HTTP request durations.
- [24:19](https://www.youtube.com/watch?v=bKfjnMmcQzU&t=1459s) The speaker defines custom metrics including catastrophic errors and action success rates, where an action spans from a user trigger to a visual feedback element.
- [24:19](https://www.youtube.com/watch?v=bKfjnMmcQzU&t=1459s) Instrumentation is implemented using custom SDKs and error boundaries to report the start and end of user flows based strictly on product definitions.
- [24:19](https://www.youtube.com/watch?v=bKfjnMmcQzU&t=1459s) Tracking these business-driven metrics significantly reduces noise, lowers time-to-detect issues, and uncovers critical user friction that went unreported.

## Takeaways

- Define frontend monitoring metrics based on product intent and user flows rather than just technical errors and standard web vitals.
- Measure action completion rates by explicitly marking the start of a user interaction and the appearance of its visual feedback.
- Integrate frontend action tracking with session recordings to instantly jump to the exact moment a user flow failed during debugging.

## Questions this talk answers

- How can you measure frontend success when standard backend health checks and HTTP 200 responses are not enough?
- How should you define the start and end points of a user action for frontend monitoring?
- What is the best way to reduce noise and alert fatigue when monitoring frontend JavaScript errors?

## Technologies

React, Datadog

## Tags

debugging, error handling, frontend monitoring, observability, performance metrics, user experience
