# Ensuring 100% uptime in the cloud of failing GPUs

- Speaker: [Jonatan Bien](/wiki/speakers/jonatan-bien.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=ap5QD9yeqss
- Transcript: [/transcripts/2019/50-ap5QD9yeqss.md](/transcripts/2019/50-ap5QD9yeqss.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Cloud Computing](/wiki/topics/cloud.md), [Architecture](/wiki/topics/architecture.md), [Infrastructure](/wiki/topics/infrastructure.md), [Performance](/wiki/topics/performance.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares a critical production incident where cloud-based GPUs failed during a holiday weekend, impacting a medical software system that helps treat stroke patients. The talk details the challenges of running heavy machine learning pipelines in the cloud while maintaining high availability and medical security compliance. The speaker explains the mitigation steps taken during the outage and introduces the architectural safeguards implemented to prevent future failures. Ultimately, the audience learns practical strategies for handling hardware unreliability and designing resilient distributed cloud systems.

## Key points

- [3:30](https://www.youtube.com/watch?v=ap5QD9yeqss&t=210s) The company processes large medical CT scans using machine learning on cloud GPUs while complying with strict healthcare security frameworks.
- [4:32](https://www.youtube.com/watch?v=ap5QD9yeqss&t=272s) Running TensorFlow pipelines locks GPU instances for minutes at a time, making resource management complex due to spiky traffic.
- [5:34](https://www.youtube.com/watch?v=ap5QD9yeqss&t=334s) Cloud GPU instances are expensive and take several minutes to warm up, forcing frequent scaling that exposes the system to underlying hardware failures.
- [7:39](https://www.youtube.com/watch?v=ap5QD9yeqss&t=459s) During a holiday weekend, an internal incident occurred when GPU hardware errors caused failures within the machine learning framework.
- [8:40](https://www.youtube.com/watch?v=ap5QD9yeqss&t=520s) Although the microservices and message queue architecture prevented total outage, about five percent of traffic experienced processing delays.
- [9:40](https://www.youtube.com/watch?v=ap5QD9yeqss&t=580s) The engineering response involved isolating the faulty machines, over-provisioning new instances to handle congestion, and debugging the hardware.
- [10:41](https://www.youtube.com/watch?v=ap5QD9yeqss&t=641s) To prevent recurrence, the team implemented a positive health check that executes a dummy workload to verify GPU functionality before adding new instances to the cluster.

## Takeaways

- Implement in-app communication banners to inform B2B users of outages when systems fail.
- Use microservices and message queues like Kafka to gracefully handle retries when backend components crash.
- Run positive health checks on specialized or rigid cloud hardware to verify it actually works before routing traffic to it.

## Questions this talk answers

- How can you ensure high availability when relying on expensive and sometimes unreliable cloud GPU instances?
- What architectural patterns help mitigate failures when machine learning pipelines crash due to hardware issues?
- How do you implement effective health checks for specialized hardware like GPUs before routing production traffic?

## Technologies

AWS, TensorFlow, Kafka, Docker, Datadog, PagerDuty, CloudWatch

## Tags

cloud architecture, gpu management, healthcare technology, high availability, incident response, machine learning ops, microservices
