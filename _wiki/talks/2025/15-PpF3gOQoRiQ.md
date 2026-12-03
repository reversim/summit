# Not Broken Yet: Observability Beyond the Obvious

- Speaker: [Oren Efraim](/wiki/speakers/oren-efraim.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=PpF3gOQoRiQ
- Transcript: [/transcripts/2025/15-PpF3gOQoRiQ.md](/transcripts/2025/15-PpF3gOQoRiQ.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [Data Science](/wiki/topics/data-science.md), [Product Management](/wiki/topics/product-management.md), [Scalability](/wiki/topics/scalability.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares a personal story about building a real-time voting system for a pilot reality show that failed unexpectedly despite having green dashboards and normal error rates. The main argument is that relying on basic metrics and averages is not enough to understand system health because most system degradation happens in the grey area before total failure. The audience learns to look beyond simple metrics by utilizing behavioral signals, statistical percentiles, and environmental context to predict issues proactively.

## Key points

- [1:14](https://www.youtube.com/watch?v=PpF3gOQoRiQ&t=74s) The speaker shares how a newly built real-time voting application experienced unexpected user complaints, lag, and failures despite initial positive expectations.
- [2:23](https://www.youtube.com/watch?v=PpF3gOQoRiQ&t=143s) Standard dashboards showed green status, acceptable response times, and normal error rates, which masked the fact that users were actually unsatisfied.
- [5:32](https://www.youtube.com/watch?v=PpF3gOQoRiQ&t=332s) Systems spend most of their time in a grey area between fully healthy and totally broken, where subtle warning signs appear before a catastrophe.
- [7:37](https://www.youtube.com/watch?v=PpF3gOQoRiQ&t=457s) Behavioral signals such as frequent reconnections and silent or redundant retries indicate underlying system instability even if the backend appears functional.
- [11:43](https://www.youtube.com/watch?v=PpF3gOQoRiQ&t=703s) Relying on averages is misleading, and teams must monitor percentiles like P50 and P95 to catch edge cases where users suffer from severe latency.
- [16:00](https://www.youtube.com/watch?v=PpF3gOQoRiQ&t=960s) Environmental context such as geographic locations, device types, and time of day heavily influences performance data and must be factored into analysis.
- [19:08](https://www.youtube.com/watch?v=PpF3gOQoRiQ&t=1148s) Large tech companies like Netflix, Google, and LinkedIn successfully use telemetry and predictive scoring models to foresee issues and user churn.
- [24:35](https://www.youtube.com/watch?v=PpF3gOQoRiQ&t=1475s) Developers can build predictive forecasting systems using existing data and open-source machine learning tools because they best understand their own infrastructure.

## Takeaways

- Do not trust green dashboards alone; look for subtle behavioral signals and early signs of degradation.
- Avoid relying solely on averages and instead monitor percentiles like P95 to detect edge cases where users experience severe issues.
- Adopt a proactive approach to observability by using existing telemetry data to predict and prevent failures rather than just putting out fires.

## Questions this talk answers

- How can we detect system degradation before users start complaining on social media?
- Why are average response times misleading when measuring application performance?
- How can developers implement predictive anomaly detection without expensive commercial tools?

## Technologies

Node.js, Kibana, Elasticsearch

## Tags

metrics, monitoring, observability, reliability, system architecture, telemetry
