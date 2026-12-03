# Big data in the cloud

- Speaker: [Nati Shalom](/wiki/speakers/nati-shalom.md)
- Event: [Reversim Summit 2013](/wiki/years/2013.md)
- Video: https://www.youtube.com/watch?v=JyyBuDN6Qn0
- Transcript: [/transcripts/2013/10-JyyBuDN6Qn0.md](/transcripts/2013/10-JyyBuDN6Qn0.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Cloud Computing](/wiki/topics/cloud.md), [Infrastructure](/wiki/topics/infrastructure.md), [Data Engineering](/wiki/topics/data-engineering.md), [Data Science](/wiki/topics/data-science.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the challenges and architectural strategies of running big data workloads in cloud environments. The speaker discusses how the exploding volume and total cost of data make cloud adoption an economic necessity rather than a choice. The audience learns about utilizing automation, recipes, and consistent management to achieve infrastructure portability without vendor lock-in.

## Key points

- [3:23](https://www.youtube.com/watch?v=JyyBuDN6Qn0&t=203s) The majority of organizations do not run big data in the cloud due to perceived risks and the critical value of their data.
- [4:25](https://www.youtube.com/watch?v=JyyBuDN6Qn0&t=265s) Rapid data growth and rising total cost of ownership make managing large datasets in an on-premise data center economically unviable.
- [6:33](https://www.youtube.com/watch?v=JyyBuDN6Qn0&t=393s) A case study of an enterprise company shows the need for big data to handle multi-source data streams and deep customer profiling.
- [20:46](https://www.youtube.com/watch?v=JyyBuDN6Qn0&t=1246s) Running big data infrastructure successfully at scale is impossible without full automation using APIs for servers and networks.
- [28:50](https://www.youtube.com/watch?v=JyyBuDN6Qn0&t=1730s) The three core pillars for solving cloud big data challenges are consistent management, workload portability, and automation.
- [33:07](https://www.youtube.com/watch?v=JyyBuDN6Qn0&t=1987s) Achieving infrastructure portability is simplified by standardizing on an operating system layer and connecting via SSH rather than building a lowest-common-denominator cloud API.
- [43:40](https://www.youtube.com/watch?v=JyyBuDN6Qn0&t=2620s) Cloud providers offer native services for specific big data tools, but using them can create deep dependencies on a single cloud vendor.

## Takeaways

- Treat big data infrastructure and its management layer as separate concerns from your application code.
- Leverage automation and recipes to define consistent installation and scaling behaviors across different environments.
- Achieve multi-cloud portability by relying on standard operating systems and SSH access rather than complex virtual machine abstractions.

## Questions this talk answers

- How can we run big data architectures in the cloud without becoming locked into a single proprietary cloud provider?
- What are the best practices for automating the deployment and scaling of complex distributed systems like Hadoop and Cassandra?
- How can organizations justify the cost and complexity of moving large-scale data systems to the cloud?

## Technologies

Hadoop, Cassandra, MongoDB, Storm, Zookeeper, Tomcat, OpenStack, Amazon Web Services

## Tags

big data, cloud computing, cost optimization, distributed systems, infrastructure automation, portability, scalability
