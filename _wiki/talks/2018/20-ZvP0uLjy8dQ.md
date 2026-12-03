# Open-source: A Love/Hate Relationship

- Speaker: [Uri Shamay](/wiki/speakers/uri-shamay.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=ZvP0uLjy8dQ
- Transcript: [/transcripts/2018/20-ZvP0uLjy8dQ.md](/transcripts/2018/20-ZvP0uLjy8dQ.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Open Source](/wiki/topics/open-source.md), [Software Engineering](/wiki/topics/software-engineering.md), [Technical Debt](/wiki/topics/technical-debt.md), [Security](/wiki/topics/security.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the complex love-hate relationship software developers have with open-source software, noting its immense value alongside hidden operational risks. While open-source dramatically accelerates time-to-market and reduces initial budgets, adopting it without rigorous evaluation can introduce severe legal, security, and maintenance challenges. The speaker shares several real-world failure stories involving licensing pitfalls, unexpected edge cases, security vulnerabilities, and abandoned projects. Ultimately, the audience learns to approach open-source adoption with the same financial and architectural scrutiny applied to expensive commercial software.

## Key points

- [0:12](https://www.youtube.com/watch?v=ZvP0uLjy8dQ&t=12s) The speaker introduces the emotional nature of open-source adoption, highlighting the contrast between the immense value it provides and the hidden risks of lack of support, security flaws, and project abandonment.
- [9:55](https://www.youtube.com/watch?v=ZvP0uLjy8dQ&t=595s) The speaker discusses the dangers of ignoring open-source licenses, explaining the crucial differences between permissive licenses and strong copyleft licenses like GPL.
- [13:17](https://www.youtube.com/watch?v=ZvP0uLjy8dQ&t=797s) Through a case study on a network management system, the speaker demonstrates how failing to test open-source software against extreme edge cases can break production systems.
- [16:22](https://www.youtube.com/watch?v=ZvP0uLjy8dQ&t=982s) Another case study reveals how a popular open-source API gateway with insecure default configurations exposed sensitive cloud credentials.
- [19:32](https://www.youtube.com/watch?v=ZvP0uLjy8dQ&t=1172s) The speaker examines the risk of relying on complex distributed systems where critical bugs receive no response from the maintainers.
- [23:45](https://www.youtube.com/watch?v=ZvP0uLjy8dQ&t=1425s) The speaker highlights the danger of project abandonment when core maintainers leave and stop supporting the codebase.
- [25:53](https://www.youtube.com/watch?v=ZvP0uLjy8dQ&t=1553s) The speaker introduces emerging economic models like Tidelift and Open Collective that aim to support medium-sized open-source projects and ensure their sustainability.

## Takeaways

- Treat open-source adoption with the same rigorous risk assessment and financial scrutiny as commercial software.
- Establish clear onboarding and tracking for open-source licenses to prevent legal violations.
- Thoroughly test open-source tools against edge cases, security flaws, and extreme workloads before putting them in production.
- Deeply understand the architecture and layers of critical open-source dependencies so your team can handle issues if maintainers fail to respond.

## Questions this talk answers

- How can a development team properly evaluate the hidden costs and risks of adopting an open-source project?
- What are the best practices for managing open-source license compliance within a growing engineering organization?
- How should engineers vet the security and maintenance health of a third-party open-source library before integrating it into production?

## Technologies

Linux, Git, GitHub, SQLite, Apache HTTP Server, MySQL, PostgreSQL, NGINX, Tomcat, AWS

## Tags

best practices, licensing, maintenance, open source, risk management, security, software architecture
