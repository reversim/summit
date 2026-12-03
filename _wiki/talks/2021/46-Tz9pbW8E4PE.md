# A Brief History of Data

- Speaker: [Josef Goldstein](/wiki/speakers/josef-goldstein.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=Tz9pbW8E4PE
- Transcript: [/transcripts/2021/46-Tz9pbW8E4PE.md](/transcripts/2021/46-Tz9pbW8E4PE.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Data Engineering](/wiki/topics/data-engineering.md), [Architecture](/wiki/topics/architecture.md), [Databases](/wiki/topics/databases.md), [Microservices](/wiki/topics/microservices.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker presents the evolution of data architecture in growing companies, starting from a simple monolith and progressing through microservices, data lakes, streaming platforms, and data mesh. The main argument is that as companies scale, data infrastructure naturally evolves to meet the growing demands of analytics, machine learning, and business stakeholders. Through this journey, developers often transition from writing basic scripts to building full data platforms and governance models. The audience learns about the common pitfalls, architectural shifts, and scaling challenges associated with data engineering.

## Key points

- [0:00](https://www.youtube.com/watch?v=Tz9pbW8E4PE) Data architecture usually begins simply with a monolith database before developers create custom scripts to feed marketing and analytics needs, accidentally creating a data warehouse.
- [1:04](https://www.youtube.com/watch?v=Tz9pbW8E4PE&t=64s) The introduction of microservices breaks the single-database assumption, requiring developers to pull data from multiple sources and adapt to NoSQL databases.
- [2:10](https://www.youtube.com/watch?v=Tz9pbW8E4PE&t=130s) As data science and machine learning teams emerge, companies build data lakes to ingest raw, unaggregated data at scale.
- [2:10](https://www.youtube.com/watch?v=Tz9pbW8E4PE&t=130s) Rapid company growth and the demand for real-time data drive teams to implement streaming platforms and CDC engines.
- [3:14](https://www.youtube.com/watch?v=Tz9pbW8E4PE&t=194s) To resolve the bottleneck of manually building pipelines, teams adopt infrastructure as code to speed up data delivery.
- [4:22](https://www.youtube.com/watch?v=Tz9pbW8E4PE&t=262s) Ultimately, organizations move toward a data mesh architecture where data becomes a product and everyone acts as a data engineer.

## Takeaways

- Anticipate that data architectures will evolve naturally as a company and its data needs scale.
- Automate data infrastructure using code to avoid becoming an organizational bottleneck.
- Shift toward a platform mindset and data mesh when decentralized teams need to independently produce and consume data.

## Questions this talk answers

- How does a data architecture evolve from a monolith to a modern data mesh?
- When should a growing engineering team transition from simple ETL scripts to a streaming platform?
- How can data teams prevent themselves from becoming organizational bottlenecks as data demands increase?

## Technologies

Python

## Tags

data architecture, data engineering, data mesh, microservices, scalability, streaming
