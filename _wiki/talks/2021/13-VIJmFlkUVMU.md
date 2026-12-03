# Everything You Always Wanted to Know About Data Mesh* (*But Were Afraid to Ask)

- Speaker: [Erez Lotan](/wiki/speakers/erez-lotan.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=VIJmFlkUVMU
- Transcript: [/transcripts/2021/13-VIJmFlkUVMU.md](/transcripts/2021/13-VIJmFlkUVMU.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Architecture](/wiki/topics/architecture.md), [Databases](/wiki/topics/databases.md), [Data Engineering](/wiki/topics/data-engineering.md), [Data Science](/wiki/topics/data-science.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the concept of data mesh as an architectural and organizational solution to the scalability problems of traditional monolithic data architectures. The talk details the practical implementation of data domains, data as a product, self-serve data infrastructure, and federated governance based on the speaker's experience over the past year. The audience learns about the common challenges of data silos, the importance of aligning data ownership with domain teams, and strategies for overcoming organizational and financial friction during migration.

## Key points

- [1:00](https://www.youtube.com/watch?v=VIJmFlkUVMU&t=60s) Traditional centralized data organizations create monolithic data structures that slow down development and fail to scale like microservices.
- [4:00](https://www.youtube.com/watch?v=VIJmFlkUVMU&t=240s) The data mesh paradigm was introduced to address data ownership and scaling issues by decentralizing data management to domain teams.
- [8:00](https://www.youtube.com/watch?v=VIJmFlkUVMU&t=480s) The four core principles of a data mesh are domain ownership, data as a product, self-serve data infrastructure, and federated computational governance.
- [12:22](https://www.youtube.com/watch?v=VIJmFlkUVMU&t=742s) Unification of storage, query engines, and standards across different domains is necessary to achieve true data interoperability.
- [13:22](https://www.youtube.com/watch?v=VIJmFlkUVMU&t=802s) Implementing input and output validations acts as a circuit breaker to prevent publishing bad data and breaking the mesh.
- [16:29](https://www.youtube.com/watch?v=VIJmFlkUVMU&t=989s) A platform team acts as the government of the mesh, providing self-serve infrastructure and tooling to abstract away complexity for domain teams.
- [24:06](https://www.youtube.com/watch?v=VIJmFlkUVMU&t=1446s) Migrating to a data mesh should be done incrementally by starting small, picking high-value domains, and breaking down the monolith gradually.
- [30:51](https://www.youtube.com/watch?v=VIJmFlkUVMU&t=1851s) Conway's Law applies to data mesh, meaning that organizational structures and team communication patterns must eventually adapt to match the desired architecture.

## Takeaways

- Deconstruct monolithic data pipelines by assigning data ownership directly to the business domain teams closest to the source.
- Treat data outputs as first-class products with defined consumers, quality metrics, and contracts.
- Start your data mesh migration incrementally by targeting a small domain that delivers high business value.
- Establish a platform team to provide self-service tools and guardrails, lowering the barrier of entry for domain teams.

## Questions this talk answers

- How do you transition from a centralized data lake architecture to a decentralized data mesh without disrupting ongoing business operations?
- What is the role of the platform team in a data mesh, and how do you prevent them from becoming a bottleneck?
- How can organizations handle the cost and effort imbalance where domain teams invest in data production while other teams reap the benefits?

## Technologies

Snowflake, Airflow, Jenkins, Hadoop

## Tags

data architecture, data engineering, data governance, data mesh, distributed systems, microservices
