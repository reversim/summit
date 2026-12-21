# Autoscaling: Cost Optimization Turned Reliability Nightmare

- Speaker: [Avishai Ish-Shalom](/wiki/speakers/avishai-ish-shalom.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=cFqSZ1vr5gM
- Transcript: [/transcripts/2026/49-cFqSZ1vr5gM.md](/transcripts/2026/49-cFqSZ1vr5gM.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Scalability](/wiki/topics/scalability.md), [Cloud Computing](/wiki/topics/cloud.md), [Architecture](/wiki/topics/architecture.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker argues that autoscaling is often misunderstood as a solution for high load when it is actually a cost optimization mechanism with complex feedback loops. Through real-world examples, the speaker explains how autoscalers can frequently exacerbate outages, introduce cascading failures, and increase infrastructure costs. The audience learns why autoscaling should be treated as a control theory problem requiring careful tuning, strict preconditions like load shedding, and why a static architecture is often safer and cheaper.

## Key points

- [1:11](https://www.youtube.com/watch?v=cFqSZ1vr5gM&t=71s) Autoscaling is not a solution for high traffic load, but rather a mechanism for cost optimization that scales down from a maximum planned capacity.
- [3:06](https://www.youtube.com/watch?v=cFqSZ1vr5gM&t=186s) Using symptomatic metrics like latency or CPU utilization to trigger scaling often leads to incorrect decisions because they measure the system's reaction rather than incoming demand.
- [6:51](https://www.youtube.com/watch?v=cFqSZ1vr5gM&t=411s) Autoscalers create dynamic feedback loops governed by control theory principles, involving dead time, gain, and visibility trade-offs.
- [8:42](https://www.youtube.com/watch?v=cFqSZ1vr5gM&t=522s) Due to inherent dead times and response delays, autoscaling cannot handle traffic spikes that occur within seconds.
- [15:10](https://www.youtube.com/watch?v=cFqSZ1vr5gM&t=910s) Autoscalers can worsen outages, such as when an overwhelmed database causes high latency, prompting the scaler to add more servers and increase the load.
- [17:08](https://www.youtube.com/watch?v=cFqSZ1vr5gM&t=1028s) Scaling units must be able to protect themselves and implement proper load shedding before they can safely participate in autoscaling.
- [20:00](https://www.youtube.com/watch?v=cFqSZ1vr5gM&t=1200s) Unrestricted autoscaling turns your infrastructure into an attack surface where a sudden spike or malicious traffic can drive costs infinitely high.
- [22:50](https://www.youtube.com/watch?v=cFqSZ1vr5gM&t=1370s) Static architectures often cost significantly less and avoid the hidden complexities and oscillations introduced by dynamic autoscalers.

## Takeaways

- Design and test your system for maximum load upfront instead of relying on autoscaling to handle unexpected traffic peaks.
- Ensure your servers implement proper load shedding before enabling any autoscaling policies.
- Avoid using default configurations for autoscalers and carefully tune parameters like gain and cooldown periods.

## Questions this talk answers

- Why does autoscaling fail to solve high load problems effectively?
- How do control theory concepts like dead time and gain affect autoscaling behavior?
- What are the prerequisites for safely implementing autoscaling in microservices?

## Technologies

Kubernetes, AWS, Azure, GCP, Node.js

## Tags

autoscaling, cloud architecture, control theory, cost optimization, load shedding, reliability
