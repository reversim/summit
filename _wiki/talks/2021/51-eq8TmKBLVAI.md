# How to Personalize Free Benefits Without Spending Money?

- Speaker: [Dima Goldenberg](/wiki/speakers/dima-goldenberg.md)
- Event: [Reversim Summit 2021](/wiki/years/2021.md)
- Video: https://www.youtube.com/watch?v=eq8TmKBLVAI
- Transcript: [/transcripts/2021/51-eq8TmKBLVAI.md](/transcripts/2021/51-eq8TmKBLVAI.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Data Science](/wiki/topics/data-science.md), [Product Management](/wiki/topics/product-management.md), [Startups](/wiki/topics/startups.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how to use machine learning and causal inference to personalize free benefits and discounts without blowing the marketing budget. The speaker explains how traditional A/B testing falls short when trying to identify which users actually need an incentive to convert versus those who would buy anyway. By applying uplift modeling and resource allocation techniques similar to the knapsack problem, the system optimizes who receives which discount. Ultimately, the audience learns how to design self-funded personalization systems that drive business metrics efficiently.

## Key points

- [2:23](https://www.youtube.com/watch?v=eq8TmKBLVAI&t=143s) Offering discounts is a standard way to boost e-commerce and travel sales, but an unconstrained budget will deplete quickly.
- [4:38](https://www.youtube.com/watch?v=eq8TmKBLVAI&t=278s) Standard A/B tests measure overall impact but fail to capture how different user segments react heterogeneously to a treatment.
- [7:46](https://www.youtube.com/watch?v=eq8TmKBLVAI&t=466s) Conditional Average Treatment Effect (CATE) helps model the causal effect of an intervention based on user features.
- [11:03](https://www.youtube.com/watch?v=eq8TmKBLVAI&t=663s) Uplift modeling is introduced as a machine learning approach to find the exact causal impact of a treatment on individual users.
- [18:56](https://www.youtube.com/watch?v=eq8TmKBLVAI&t=1136s) The allocation problem under a limited budget can be framed and solved similarly to the classic knapsack problem.
- [21:06](https://www.youtube.com/watch?v=eq8TmKBLVAI&t=1266s) A greedy approximation algorithm by sorting users based on value-to-cost ratio provides an online-friendly solution for budget constraints.
- [23:16](https://www.youtube.com/watch?v=eq8TmKBLVAI&t=1396s) Extending the model to multiple competing discount types transforms the problem into a multi-dimensional knapsack challenge.

## Takeaways

- Move beyond correlation and use causal machine learning and uplift modeling to measure the true impact of interventions.
- Frame resource allocation and discount targeting as a knapsack problem to optimize business value under budget constraints.
- Utilize greedy approximation algorithms with sorted value-to-cost metrics to handle online budget allocation dynamically.

## Questions this talk answers

- How can I measure the causal effect of a marketing campaign rather than just relying on correlation?
- What machine learning techniques are best suited for uplift modeling?
- How can I solve budget constraint problems in real-time user targeting systems?

## Tags

causal inference, e-commerce, machine learning, optimization, personalization, uplift modeling
