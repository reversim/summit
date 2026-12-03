# Future of Serverless

- Speaker: [Yoav Abrahami](/wiki/speakers/yoav-abrahami.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=GWQbnpFpSJc
- Transcript: [/transcripts/2017/09-GWQbnpFpSJc.md](/transcripts/2017/09-GWQbnpFpSJc.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Cloud Computing](/wiki/topics/cloud.md), [Architecture](/wiki/topics/architecture.md), [Software Engineering](/wiki/topics/software-engineering.md), [Frontend](/wiki/topics/frontend.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the evolution and future of serverless computing, drawing parallels from past technological trends. The speaker explains the fundamental trade-off of serverless architectures—sacrificing freedom and control for fully managed, effortless scalability and pay-per-use billing. Key challenges such as cold starts and frontend rendering limitations are analyzed in detail alongside potential solutions. Ultimately, the audience learns how specialized, domain-specific serverless platforms are emerging to shape the next generation of web development.

## Key points

- [0:10](https://www.youtube.com/watch?v=GWQbnpFpSJc&t=10s) By analyzing past trends and recognizing that technological revolutions are rare, it is possible to accurately forecast the future of technology.
- [2:12](https://www.youtube.com/watch?v=GWQbnpFpSJc&t=132s) Serverless is defined as an application developer-written, stateless, and event-triggered backend managed entirely by a third party.
- [3:13](https://www.youtube.com/watch?v=GWQbnpFpSJc&t=193s) The core trade-off of serverless computing is giving up freedom—such as choosing frameworks, protocols, and languages—in exchange for a fully managed, magical infrastructure.
- [6:20](https://www.youtube.com/watch?v=GWQbnpFpSJc&t=380s) Future trivial improvements in serverless will include better protocol support like WebSockets, streaming capabilities, and response memoization.
- [9:25](https://www.youtube.com/watch?v=GWQbnpFpSJc&t=565s) Overcoming cold start latency to spin up instances under 100 milliseconds will cause a massive economic disruption in cloud pricing.
- [11:42](https://www.youtube.com/watch?v=GWQbnpFpSJc&t=702s) Standard functions are currently useless for serving static HTML or web applications due to cold start delays that harm user experience and SEO rankings.
- [15:09](https://www.youtube.com/watch?v=GWQbnpFpSJc&t=909s) Tailored serverless solutions are emerging to solve specific domain problems, such as edge proxies for CDNs and backend logic tailored directly for frontend websites.
- [17:18](https://www.youtube.com/watch?v=GWQbnpFpSJc&t=1038s) Server-side rendering remains a major architectural challenge when trying to combine frontend development with serverless execution models.

## Takeaways

- Evaluate the trade-off between the freedom of managing your own infrastructure and the velocity gained by using managed serverless solutions.
- Understand that traditional serverless functions are well-suited for asynchronous events and APIs, but struggle with low-latency website rendering due to cold starts.
- Look out for domain-specific serverless platforms that optimize for edge computing, CDNs, and frontend-backend integration.

## Questions this talk answers

- What are the main architectural trade-offs when moving from containers to serverless functions?
- How do cold starts impact the performance of server-rendered web applications?
- What is tailored serverless and how does it differ from generic cloud functions?

## Technologies

JavaScript, Python, Java, PHP, Node.js, React, Angular, Docker, MySQL

## Tags

architecture, backend, cloud computing, frontend, scalability, serverless
