# Expired Truths: Engineering Advice That Stopped Being True

- Speaker: [Nadav Beker](/wiki/speakers/nadav-beker.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=vVeNL73ecCY
- Transcript: [/transcripts/2026/33-vVeNL73ecCY.md](/transcripts/2026/33-vVeNL73ecCY.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Software Engineering](/wiki/topics/software-engineering.md), [Architecture](/wiki/topics/architecture.md), [Technical Debt](/wiki/topics/technical-debt.md), [Databases](/wiki/topics/databases.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker argues that many software engineering best practices are outdated cached answers, originating from specific contexts and times that may no longer apply. By examining four common maxims—premature optimization, SQL scalability, microservices, and self-documenting code—the speaker shows how context shifts, technology evolution, and compression distort original advice. Ultimately, the audience learns to critically evaluate software engineering advice, measure their own constraints, and avoid blindly following dogmas, while leveraging modern tools like AI to question assumptions.

## Key points

- [1:09](https://www.youtube.com/watch?v=vVeNL73ecCY&t=69s) Every best practice is essentially a cached answer to a specific question asked in a particular context and time.
- [3:59](https://www.youtube.com/watch?v=vVeNL73ecCY&t=239s) The famous quote about premature optimization originally allowed for small efficiencies in the critical three percent of the code.
- [7:43](https://www.youtube.com/watch?v=vVeNL73ecCY&t=463s) The belief that SQL lacks scalability is outdated because relational databases now support JSON, partitions, and replication while hardware capacities have expanded dramatically.
- [11:23](https://www.youtube.com/watch?v=vVeNL73ecCY&t=683s) Microservices often solve organizational scaling problems rather than technical ones, and starting with a monolith is frequently a better approach.
- [16:00](https://www.youtube.com/watch?v=vVeNL73ecCY&t=960s) While code can explain what it does, comments are still necessary to explain the 'why' and document constraints that automated tools or future developers might break.
- [19:43](https://www.youtube.com/watch?v=vVeNL73ecCY&t=1183s) Engineering advice degrades over time due to cost asymmetry, aging assumptions, misplaced authority, and over-compression.

## Takeaways

- Always measure performance bottlenecks in your specific context instead of relying on blanket rules against optimization.
- Start new projects with relational databases unless your specific access patterns clearly demand a NoSQL alternative.
- Document the 'why' behind critical code decisions and edge cases rather than just relying on self-documenting code.

## Questions this talk answers

- When should I stop worrying about premature optimization and start performance tuning?
- Is it still safe to start a modern scalable application with a traditional relational database?
- How do I decide whether a new feature belongs in a separate microservice or the existing monolith?

## Technologies

PostgreSQL, MongoDB, SQL, NoSQL, AWS

## Tags

architecture, best practices, code quality, databases, microservices, performance
