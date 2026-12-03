# open source, Batyam - a simple, stronger, collaborative dashboard

- Speaker: [Sella Rafaeli](/wiki/speakers/sella-rafaeli.md)
- Event: [Reversim Summit 2015](/wiki/years/2015.md)
- Video: https://www.youtube.com/watch?v=AzM1U8NmGV0
- Transcript: [/transcripts/2015/11-AzM1U8NmGV0.md](/transcripts/2015/11-AzM1U8NmGV0.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Data Science](/wiki/topics/data-science.md), [Engineering Culture](/wiki/topics/engineering-culture.md), [Databases](/wiki/topics/databases.md), [Developer Experience](/wiki/topics/developer-experience.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker introduces a lightweight internal dashboard application designed to help organizations track and share business metrics scattered across multiple data sources. The tool allows employees to save, browse, search, and modify database queries, democratizing data access for both technical and non-technical users. By sharing these queries, team members gain the same intimate data knowledge as the developers who built the features. The speaker explains the system's interface and capabilities, noting plans to open-source the project for other companies facing similar scaling challenges.

## Key points

- [0:00](https://www.youtube.com/watch?v=AzM1U8NmGV0) The speaker introduces an internal tool called Batyam, built to solve the difficulty of tracking business metrics spread across multiple persistent storage systems.
- [1:04](https://www.youtube.com/watch?v=AzM1U8NmGV0&t=64s) Batyam acts as a collaborative query dashboard where users can input, browse, search, and edit queries written by anyone in the organization.
- [1:04](https://www.youtube.com/watch?v=AzM1U8NmGV0&t=64s) The user interface is inspired by popular text editors like Sublime Text, featuring a folder tree and robust free-text search capabilities.
- [2:52](https://www.youtube.com/watch?v=AzM1U8NmGV0&t=172s) Query results are typically displayed as tables, providing instant visibility into core business data such as top gigs or recent revenue.
- [3:54](https://www.youtube.com/watch?v=AzM1U8NmGV0&t=234s) Users can view the underlying SQL of any report, allowing them to easily modify it to answer specific ad-hoc questions without needing to know the underlying database schema.
- [5:09](https://www.youtube.com/watch?v=AzM1U8NmGV0&t=309s) The system supports multiple data sources including relational databases, NoSQL, and even custom scripts in Ruby to join data across disparate systems.

## Takeaways

- Build internal tools that allow team members to share and reuse database queries to break down data silos.
- Design developer-facing internal UIs with familiar paradigms like code editor search and folder structures to drive adoption.
- Enable non-technical staff to easily modify existing queries so they can answer their own data questions.

## Questions this talk answers

- How can an organization democratize access to business metrics stored across multiple different databases?
- What is a practical way to let non-technical employees run and modify complex database queries?
- How can teams prevent duplicated effort when writing internal business reports and data extractions?

## Technologies

SQL, MySQL, MongoDB, Redis, Impala, Ruby

## Tags

collaboration, dashboards, data accessibility, databases, internal tools, open source
