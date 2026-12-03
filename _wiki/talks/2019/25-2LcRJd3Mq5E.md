# Public Cloud vs Private Data Center deployments

- Speaker: [Benny Schnaider](/wiki/speakers/benny-schnaider.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=2LcRJd3Mq5E
- Transcript: [/transcripts/2019/25-2LcRJd3Mq5E.md](/transcripts/2019/25-2LcRJd3Mq5E.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Infrastructure](/wiki/topics/infrastructure.md), [Cloud Computing](/wiki/topics/cloud.md), [Networking](/wiki/topics/networking.md), [Scalability](/wiki/topics/scalability.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the ongoing dichotomy between public cloud infrastructure and private data center deployments. The speaker evaluates common industry assumptions about costs, hardware lifecycles, and scalability that often lead companies to incorrectly favor private setups. By analyzing macro-trends like Moore's law, bandwidth limits, and edge computing, the speaker provides a framework for making long-term architectural decisions. Ultimately, the audience learns how to weigh total cost of ownership against developer velocity and modern infrastructure management.

## Key points

- [3:28](https://www.youtube.com/watch?v=2LcRJd3Mq5E&t=208s) Many companies mistakenly claim that running workloads on the public cloud is twice as expensive as a private data center.
- [4:28](https://www.youtube.com/watch?v=2LcRJd3Mq5E&t=268s) Engineers evaluating costs often fail to account for indirect operational expenses like staffing, negotiations, and long-term hardware amortization.
- [5:34](https://www.youtube.com/watch?v=2LcRJd3Mq5E&t=334s) Deployment decisions must be viewed through the lens of long-term industry trends rather than short-term local constraints.
- [8:48](https://www.youtube.com/watch?v=2LcRJd3Mq5E&t=528s) Computing history moves in a pendulum between centralized mainframe-like models and distributed computing.
- [11:05](https://www.youtube.com/watch?v=2LcRJd3Mq5E&t=665s) Moore's law and exponential storage evolution create a fast-paced ecosystem where rigid private infrastructure quickly becomes outdated.
- [20:34](https://www.youtube.com/watch?v=2LcRJd3Mq5E&t=1234s) Applications heavily constrained by latency or massive data generation at the edge must rely on distributed or on-premise components.
- [27:50](https://www.youtube.com/watch?v=2LcRJd3Mq5E&t=1670s) Massive scale exceptions like Dropbox prove that extreme storage volumes can sometimes justify moving away from the public cloud.
- [30:10](https://www.youtube.com/watch?v=2LcRJd3Mq5E&t=1810s) Autonomous driving represents an extreme edge case where local, on-vehicle compute is mandatory due to latency and bandwidth limits.

## Takeaways

- Look beyond immediate line-item hardware costs when calculating the total cost of ownership for private data centers.
- Leverage advanced public cloud pricing models such as spot instances and reserved instances to optimize infrastructure spend.
- Factor latency and bandwidth limits into your architecture to decide whether a workload truly belongs in the cloud or at the edge.

## Questions this talk answers

- How can I accurately calculate the hidden operational costs of maintaining a private data center versus public cloud pricing?
- When does it economically or technically make sense for a company to migrate out of the public cloud?
- How do latency and bandwidth constraints dictate the choice between centralized cloud and edge architectures?

## Technologies

KVM, Cassandra, FPGA, SSD

## Tags

edge computing, hardware lifecycle, infrastructure economics, private data center, public cloud, scalability
