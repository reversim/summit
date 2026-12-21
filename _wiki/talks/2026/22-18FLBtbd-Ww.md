# Optimization in 3D: Cost Aware AI Development

- Speaker: [Mica Rubinson](/wiki/speakers/mica-rubinson.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=18FLBtbd-Ww
- Transcript: [/transcripts/2026/22-18FLBtbd-Ww.md](/transcripts/2026/22-18FLBtbd-Ww.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Cloud Computing](/wiki/topics/cloud.md), [AI and LLMs](/wiki/topics/generative-ai.md), [Machine Learning](/wiki/topics/machine-learning.md), [Scalability](/wiki/topics/scalability.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares a cautionary tale about releasing a first LLM-based product to production, resulting in an unexpected and massive monthly bill. By implementing a series of strategic fixes, including caching, prompt optimization, distilling a smaller model, and filtering unnecessary data, the team managed to slash costs by a factor of 400. To prevent future financial surprises, the speaker outlines a new development playbook that incorporates cost monitoring directly tied to product margins and multipliers. Ultimately, developers are encouraged to treat AI cost awareness as a core dimension of system design alongside latency and accuracy.

## Key points

- [0:15](https://www.youtube.com/watch?v=18FLBtbd-Ww&t=15s) The speaker introduces a medical data processing pipeline that uses LLMs to extract findings from patient documents and assign medical codes.
- [1:12](https://www.youtube.com/watch?v=18FLBtbd-Ww&t=72s) The initial production release resulted in a shocking 40,000 dollar monthly bill driven by a seemingly cheap LLM running in high multipliers.
- [2:08](https://www.youtube.com/watch?v=18FLBtbd-Ww&t=128s) Through caching repetitive findings, eliminating wasted tokens like null fields, training a smaller custom model, and filtering documents, costs dropped by a factor of 400.
- [3:08](https://www.youtube.com/watch?v=18FLBtbd-Ww&t=188s) Standard performance metrics like accuracy and latency are no longer sufficient, requiring teams to treat LLM cost as a brand new optimization dimension.
- [4:05](https://www.youtube.com/watch?v=18FLBtbd-Ww&t=245s) Cost metrics must be tied to the specific product pricing model and business profit margins rather than just looking at raw per-document prices.
- [5:00](https://www.youtube.com/watch?v=18FLBtbd-Ww&t=300s) The speaker concludes with a new playbook for cost-aware AI development, advising teams to monitor expenses from day one and anticipate volume multipliers.

## Takeaways

- Implement caching mechanisms early to handle repetitive LLM queries and significantly lower operational costs.
- Carefully inspect LLM outputs for wasted tokens, such as redundant null statements, and prompt the model to omit them.
- Tie AI cost metrics directly to product profit margins and business pricing models to evaluate true economic feasibility.
- Anticipate volume multipliers by forecasting how peak usage days will impact total absolute cloud expenses.

## Questions this talk answers

- How can we effectively control and reduce unexpected LLM token generation costs in production?
- What is the best way to tie AI inference expenses to product business margins and pricing models?
- When should a team consider training a smaller custom language model instead of relying on expensive third-party LLMs?

## Technologies

LLM, JSON

## Tags

ai cost optimization, caching, finops, llm in production, model distillation, prompt engineering
