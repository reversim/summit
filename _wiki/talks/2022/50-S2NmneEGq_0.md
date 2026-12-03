# Handling the (Ground) Truth in the Fraud Detection domain

- Speaker: [Amir Dolev](/wiki/speakers/amir-dolev.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=S2NmneEGq_0
- Transcript: [/transcripts/2022/50-S2NmneEGq_0.md](/transcripts/2022/50-S2NmneEGq_0.md)
- Language: Hebrew and English · Type: talk · Level: advanced
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Data Science](/wiki/topics/data-science.md), [Cloud Computing](/wiki/topics/cloud.md), [Product Management](/wiki/topics/product-management.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the fundamental challenge of measuring performance in fraud detection models when ground truth is missing for declined transactions. The speaker explains the limitations of relying solely on random control groups due to financial costs and customer friction, as well as the biases inherent in using domain experts alone. To solve this, the speaker introduces a hybrid approach that combines expert labeling with a targeted, non-random control group near the decision threshold. The audience learns how to mathematically weight expert labels and optimize control group sizing to accurately evaluate precision and recall while drastically reducing costs.

## Key points

- [0:11](https://www.youtube.com/watch?v=S2NmneEGq_0&t=11s) The biggest challenge in fraud detection is measuring model performance when ground truth is missing for declined transactions.
- [8:48](https://www.youtube.com/watch?v=S2NmneEGq_0&t=528s) Declined transactions lack a feedback loop, making it impossible to directly calculate precision and recall.
- [10:46](https://www.youtube.com/watch?v=S2NmneEGq_0&t=646s) Random control groups provide accurate performance metrics but are prohibitively expensive and create customer friction.
- [13:14](https://www.youtube.com/watch?v=S2NmneEGq_0&t=794s) Using domain experts to manually label transactions is cheaper than a control group, but introduces unquantified human bias.
- [17:35](https://www.youtube.com/watch?v=S2NmneEGq_0&t=1055s) A hybrid approach combines expert labeling with a targeted control group to model and correct expert bias affordably.
- [23:14](https://www.youtube.com/watch?v=S2NmneEGq_0&t=1394s) By selecting transactions near the decision threshold for the control group, the system can model expert accuracy without major financial loss.
- [33:44](https://www.youtube.com/watch?v=S2NmneEGq_0&t=2024s) Grid-based bootstrapping or Bayesian approaches help determine optimal control group sizes and labeling quantities.
- [40:35](https://www.youtube.com/watch?v=S2NmneEGq_0&t=2435s) Practical implementation must account for behavioral changes, expert variance, and confounding variables like transaction amounts.

## Takeaways

- Combine human expert labeling with a targeted control group near the decision threshold to evaluate model performance cost-effectively.
- Model human labeling bias by assigning weights based on feedback loops from controlled approvals.
- Use Bayesian or bootstrapping methods to optimize the size of control groups and minimize business exposure.

## Questions this talk answers

- How can you measure precision and recall for machine learning models when you lack ground truth for rejected outputs?
- What are the financial and operational trade-offs between random control groups and domain expert labeling in fraud detection?
- How do you mathematically model and correct for human bias in manual transaction labeling?

## Tags

cost optimization, data science, domain experts, fraud detection, machine learning, model evaluation, precision and recall
