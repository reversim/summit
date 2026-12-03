# Storing your data in the cloud: doing it right

- Speaker: [Orit Wasserman](/wiki/speakers/orit-wasserman.md)
- Event: [Reversim Summit 2018](/wiki/years/2018.md)
- Video: https://www.youtube.com/watch?v=Lf4WULRsUQI
- Transcript: [/transcripts/2018/39-Lf4WULRsUQI.md](/transcripts/2018/39-Lf4WULRsUQI.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Cloud Computing](/wiki/topics/cloud.md), [Architecture](/wiki/topics/architecture.md), [Security](/wiki/topics/security.md), [Distributed Systems](/wiki/topics/distributed-systems.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker introduces cloud object storage, explaining its core architecture and how it differs from block storage and file systems. The audience learns about the advantages of a flat namespace and immutable objects for scalability and cost efficiency. The speaker also covers advanced features like multipart upload, versioning, lifecycles, and essential security practices such as digital signatures and access control.

## Key points

- [2:22](https://www.youtube.com/watch?v=Lf4WULRsUQI&t=142s) Storage systems are generally divided into block storage, file systems, and object storage.
- [4:36](https://www.youtube.com/watch?v=Lf4WULRsUQI&t=276s) Traditional file systems struggle to scale with massive data growth due to complex hierarchical directories and metadata allocation.
- [5:45](https://www.youtube.com/watch?v=Lf4WULRsUQI&t=345s) Object storage solves scaling issues by using a flat namespace with buckets and immutable objects instead of complex folder hierarchies.
- [8:49](https://www.youtube.com/watch?v=Lf4WULRsUQI&t=529s) Cloud object storage combines object storage with a REST API for easy remote access and massive scalability.
- [13:17](https://www.youtube.com/watch?v=Lf4WULRsUQI&t=797s) Multipart upload allows large files to be split, uploaded in parallel, and resumed after connection drops.
- [18:43](https://www.youtube.com/watch?v=Lf4WULRsUQI&t=1123s) Versioning and lifecycle rules help manage document history while automatically cleaning up old data to save storage costs.
- [21:09](https://www.youtube.com/watch?v=Lf4WULRsUQI&t=1269s) Cloud object storage can double as a web server to host static websites directly from a bucket.
- [25:21](https://www.youtube.com/watch?v=Lf4WULRsUQI&t=1521s) Security is critical in the cloud, requiring strict access permissions, digital signatures, and encryption instead of relying on public buckets.

## Takeaways

- Choose cloud object storage for massive datasets and scalable applications, but be mindful of write performance constraints for frequent small updates.
- Configure multipart upload correctly with proper thresholds to avoid creating orphan parts and to optimize write performance.
- Implement strict access control policies and avoid using public buckets to prevent data leaks.

## Questions this talk answers

- When should I choose cloud object storage over a traditional file system or block storage?
- How does multipart upload work and how can I avoid performance pitfalls when using it?
- What are the best practices for securing data in cloud object storage?

## Technologies

Ceph, Amazon S3, HTTP, HTTPS

## Tags

cloud architecture, cloud storage, data security, distributed systems, object storage, scalability
