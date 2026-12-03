# 10 Things I hate about you BE developers (with love, FE)

- Speaker: [Noam Antebi](/wiki/speakers/noam-antebi.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=AgExa5dpjLg
- Transcript: [/transcripts/2017/07-AgExa5dpjLg.md](/transcripts/2017/07-AgExa5dpjLg.md)
- Language: Hebrew and English · Type: talk · Level: general
- Topics: [Software Engineering](/wiki/topics/software-engineering.md), [Microservices](/wiki/topics/microservices.md), [Engineering Culture](/wiki/topics/engineering-culture.md), [Developer Experience](/wiki/topics/developer-experience.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the frustrations and friction in the working relationship between frontend and backend developers through a creative musical parody. The talk highlights common API design issues, such as poor error handling, lack of asynchronous feedback, missing batch operations, and breaking changes. Ultimately, the speaker emphasizes the importance of empathy, collaboration, and considering client needs early in the backend development process to improve user experience.

## Key points

- [0:10](https://www.youtube.com/watch?v=AgExa5dpjLg&t=10s) The speaker introduces common pain points in the frontend-backend relationship using a parody song about things she dislikes.
- [1:36](https://www.youtube.com/watch?v=AgExa5dpjLg&t=96s) Long waiting times and synchronous operations negatively impact user experience and can be mitigated with asynchronous patterns.
- [1:36](https://www.youtube.com/watch?v=AgExa5dpjLg&t=96s) Background execution processes need to provide clear progress status updates to the client rather than leaving users in the dark.
- [1:36](https://www.youtube.com/watch?v=AgExa5dpjLg&t=96s) APIs should support partial updates using methods like PATCH instead of requiring full object replacements for minor changes.
- [2:52](https://www.youtube.com/watch?v=AgExa5dpjLg&t=172s) APIs should support batch operations to handle multiple items simultaneously instead of forcing single-item interactions.
- [2:52](https://www.youtube.com/watch?v=AgExa5dpjLg&t=172s) Breaking API changes without prior warning or communication frustrate frontend developers and break environments.
- [2:52](https://www.youtube.com/watch?v=AgExa5dpjLg&t=172s) Undersending data leads to N+1 query problems where the client has to make multiple round-trips to gather related information.
- [4:00](https://www.youtube.com/watch?v=AgExa5dpjLg&t=240s) Involving frontend developers during the API planning stage ensures that client needs are not ignored.

## Takeaways

- Design APIs with client needs in mind, providing sufficient related data to avoid excessive round-trips.
- Communicate breaking changes and API modifications clearly to prevent breaking downstream applications.
- Implement asynchronous operations and batch endpoints to improve performance and user experience.

## Questions this talk answers

- How can backend developers design APIs that better serve frontend requirements?
- What are the best practices for handling long-running backend processes and communicating their status to the client?
- How can teams prevent breaking changes and improve communication between backend and frontend developers?

## Technologies

HTTP

## Tags

api design, backend, best practices, collaboration, developer experience, frontend
