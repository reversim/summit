# Towards Explainable Machine Learning

- Speaker: [Einat Naaman](/wiki/speakers/einat-naaman.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=TVmfVE3Xc_U
- Transcript: [/transcripts/2019/68-TVmfVE3Xc_U.md](/transcripts/2019/68-TVmfVE3Xc_U.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Data Science](/wiki/topics/data-science.md), [Generative AI](/wiki/topics/generative-ai.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the importance of explainable machine learning and how to interpret complex models. The speaker explains why understanding model decisions is crucial for high-risk applications, regulatory compliance, bias detection, and debugging. Furthermore, the speaker presents various global and local interpretation techniques, such as sensitivity analysis and partial dependence plots, to open up machine learning black boxes. The audience learns how to apply these methods to extract business insights and trust their predictive models.

## Key points

- [1:14](https://www.youtube.com/watch?v=TVmfVE3Xc_U&t=74s) Model interpretability is essential for users to understand and trust predictions, especially when dealing with automated machine learning systems.
- [2:28](https://www.youtube.com/watch?v=TVmfVE3Xc_U&t=148s) Interpretability addresses critical needs such as high-risk applications, regulatory compliance, and detecting bias or discrimination in predictions.
- [3:30](https://www.youtube.com/watch?v=TVmfVE3Xc_U&t=210s) Understanding models also helps identify data leakage, debug errors, and build user trust.
- [4:44](https://www.youtube.com/watch?v=TVmfVE3Xc_U&t=284s) Model interpretation methods are divided into global approaches, which explain overall behavior, and local approaches, which explain specific predictions.
- [7:57](https://www.youtube.com/watch?v=TVmfVE3Xc_U&t=477s) Advanced pipelines involving preprocessing, feature engineering, ensembles, and neural networks create black box models that are difficult to interpret.
- [11:12](https://www.youtube.com/watch?v=TVmfVE3Xc_U&t=672s) Sensitivity analysis is a global method that measures feature importance by observing how prediction outputs change when specific feature values are transformed.
- [16:36](https://www.youtube.com/watch?v=TVmfVE3Xc_U&t=996s) Partial dependence plots illustrate how a specific feature globally affects the model's predictions across the dataset.
- [23:29](https://www.youtube.com/watch?v=TVmfVE3Xc_U&t=1409s) Local interpretation techniques like LIME approximate complex models around a specific instance to explain individual predictions.

## Takeaways

- Use sensitivity analysis to determine which features globally drive your machine learning model's predictions.
- Combine partial dependence plots with statistical measures like standard deviation to understand the reliability of feature impacts.
- Apply local explanation methods like LIME to interpret individual predictions and understand why a specific decision was made.

## Questions this talk answers

- How can I explain black box machine learning models like neural networks and gradient boosting?
- What is the difference between global and local model interpretability?
- How do I identify feature importance and data leakage in complex prediction pipelines?

## Technologies

XGBoost, Random Forest, Neural Network, LIME

## Tags

data science, explainable ai, feature importance, machine learning, model interpretability
