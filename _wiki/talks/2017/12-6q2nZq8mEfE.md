# Cross Region Data Replication - Design Considerations

- Speaker: [Itai Friendinger](/wiki/speakers/itai-friendinger.md)
- Event: [Reversim Summit 2017](/wiki/years/2017.md)
- Video: https://www.youtube.com/watch?v=6q2nZq8mEfE
- Transcript: [/transcripts/2017/12-6q2nZq8mEfE.md](/transcripts/2017/12-6q2nZq8mEfE.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Distributed Systems](/wiki/topics/distributed-systems.md), [Databases](/wiki/topics/databases.md), [Engineering Culture](/wiki/topics/engineering-culture.md), [Soft Skills](/wiki/topics/soft-skills.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the architectural design considerations and challenges involved in cross-region data replication for high-availability systems. The speaker examines various strategies, ranging from doing nothing or using custom scripts, to leveraging built-in database replication features, block storage solutions, and distributed databases. Furthermore, the speaker dives deep into the trade-offs of using popular tools, analyzing conflict resolution, consistency models, and data modeling techniques like CRDTs. The audience learns how to evaluate different replication approaches and avoid common pitfalls when scaling systems globally.

## Key points

- [0:10](https://www.youtube.com/watch?v=6q2nZq8mEfE&t=10s) The speaker introduces the core requirements of cross-region data replication, emphasizing high availability and low latency in the face of disasters.
- [4:42](https://www.youtube.com/watch?v=6q2nZq8mEfE&t=282s) The speaker reviews basic and naive replication strategies, such as relying solely on a single region or using custom cron scripts, which fail to handle real-time demands effectively.
- [5:45](https://www.youtube.com/watch?v=6q2nZq8mEfE&t=345s) Managed database replication features and block device replication services are presented as more practical, out-of-the-box enterprise options.
- [8:57](https://www.youtube.com/watch?v=6q2nZq8mEfE&t=537s) The speaker discusses advanced cloud database solutions that manage cross-region consensus and transactions at the infrastructure level.
- [13:38](https://www.youtube.com/watch?v=6q2nZq8mEfE&t=818s) The mechanics of document-store cross-data-center replication are analyzed, focusing on last-write-wins conflict resolution and synchronization challenges.
- [19:28](https://www.youtube.com/watch?v=6q2nZq8mEfE&t=1168s) The talk compares document stores with wide-column distributed databases, highlighting differences in per-column conflict resolution and consistency guarantees.
- [24:45](https://www.youtube.com/watch?v=6q2nZq8mEfE&t=1485s) An event-driven replication architecture using a log streaming platform is introduced, along with the complexities of handling duplicate events and out-of-order execution.
- [33:49](https://www.youtube.com/watch?v=6q2nZq8mEfE&t=2029s) Conflict-free Replicated Data Types (CRDTs) are presented as a mathematical data modeling solution to achieve consistency across regions without coordination.

## Takeaways

- Understand the trade-offs between eventual consistency and strong consistency when designing cross-region architectures.
- Evaluate whether your database resolves conflicts at the whole-object level or per-property level to prevent data corruption.
- Design data models and use idempotent operations or CRDTs to gracefully handle out-of-order events and network delays.

## Questions this talk answers

- How do different distributed databases handle write conflicts when data is modified simultaneously in multiple regions?
- What are the architectural trade-offs between replicating application state versus streaming raw events across regions?
- How can data modeling techniques like CRDTs simplify cross-region synchronization?

## Technologies

Couchbase, Cassandra, Kafka, S3, Google Cloud Spanner, MySQL, RocksDB

## Tags

conflict resolution, cross region replication, database consistency, distributed systems, event driven architecture, high availability
