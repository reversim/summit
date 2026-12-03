# Health KPIs of AI/ML models in production

- Speaker: [Ofer Razon](/wiki/speakers/ofer-razon.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=kMI5TXJ-AwQ
- Transcript: [/transcripts/2019/61-kMI5TXJ-AwQ.md](/transcripts/2019/61-kMI5TXJ-AwQ.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [MLOps](/wiki/topics/mlops.md), [Machine Learning](/wiki/topics/machine-learning.md), [Debugging](/wiki/topics/debugging.md), [Data Science](/wiki/topics/data-science.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker compares the deployment of artificial intelligence and machine learning models to lean manufacturing, emphasizing that models often behave unpredictably once they reach production. The main argument is that because models are black boxes heavily dependent on data, they degrade over time and require proactive monitoring rather than just waiting for delayed business feedback. The audience learns about production failure examples, the concept of data drift, and practical key performance indicators needed to maintain healthy machine learning systems.

## Key points

- [0:10](https://www.youtube.com/watch?v=kMI5TXJ-AwQ&t=10s) Building and planning machine learning models resembles lean manufacturing because everything looks fine until deployment, but production introduces unexpected surprises.
- [1:14](https://www.youtube.com/watch?v=kMI5TXJ-AwQ&t=74s) AI models act as black boxes that depend heavily on production data, meaning they naturally start to degrade over time, as seen in historical pricing and chatbot failures.
- [2:15](https://www.youtube.com/watch?v=kMI5TXJ-AwQ&t=135s) Teams must establish feedback loops that include acting on edge cases and recommendations where the model's decision was overridden.
- [3:15](https://www.youtube.com/watch?v=kMI5TXJ-AwQ&t=195s) Monitoring input data is crucial to prevent garbage in, garbage out scenarios caused by concept drift where production data changes shape.
- [4:17](https://www.youtube.com/watch?v=kMI5TXJ-AwQ&t=257s) Tracking decision distributions and paying close attention to the model's uncertain gray areas helps detect unexpected behavioral shifts.

## Takeaways

- Implement feedback loops that actively test model rejections and edge cases instead of only measuring obvious successes.
- Monitor input data continuously for concept drift to catch data quality issues before they cause business damage.
- Track output decision distributions to spot anomalies and monitor changes in the model's gray areas.

## Questions this talk answers

- How can you detect model degradation in production before receiving delayed business feedback?
- What is concept drift and how does it affect machine learning models?
- What key performance indicators should be tracked to ensure AI models remain healthy in production?

## Technologies

Twitter

## Tags

ai monitoring, data drift, machine learning in production, mlops, model performance
