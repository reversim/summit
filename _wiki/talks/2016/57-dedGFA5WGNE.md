# Anomaly detection in big data sets

- Speaker: [David Gruzman](/wiki/speakers/david-gruzman.md)
- Event: [Reversim Summit 2016](/wiki/years/2016.md)
- Video: https://www.youtube.com/watch?v=dedGFA5WGNE
- Transcript: [/transcripts/2016/57-dedGFA5WGNE.md](/transcripts/2016/57-dedGFA5WGNE.md)
- Language: Hebrew and English · Type: talk · Level: advanced
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Data Science](/wiki/topics/data-science.md), [Debugging](/wiki/topics/debugging.md), [Data Engineering](/wiki/topics/data-engineering.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses approaches for detecting anomalies in large data sets using unsupervised learning. The main argument is that traditional classification and supervised machine learning methods fail in big data scenarios due to the extreme class imbalance and lack of labeled anomaly data. To solve this, the speaker presents a generic, scalable approach that models marginal distributions, computes metric distances between data sources, and builds similarity matrices for analysis. Through this method, the audience learns how to identify both static and dynamic anomalies while leveraging interactive tools and GPUs for performance.

## Key points

- [1:17](https://www.youtube.com/watch?v=dedGFA5WGNE&t=77s) Anomalies are defined as rare or unexpected occurrences, and can be categorized into point anomalies, group anomalies, and context-dependent anomalies.
- [4:27](https://www.youtube.com/watch?v=dedGFA5WGNE&t=267s) Traditional machine learning and binary classification fail for anomaly detection in big data due to extreme class imbalance and the lack of labeled training sets.
- [7:37](https://www.youtube.com/watch?v=dedGFA5WGNE&t=457s) Basic statistical assumptions like normal distribution do not hold in big data, requiring unsupervised learning approaches.
- [13:04](https://www.youtube.com/watch?v=dedGFA5WGNE&t=784s) The speaker's approach focuses on group anomalies and marginal distributions rather than multivariate analysis to preserve statistical significance.
- [18:16](https://www.youtube.com/watch?v=dedGFA5WGNE&t=1096s) Using metric distances and similarity matrices allows the system to compare different data distributions and identify outliers in a metric space.
- [20:28](https://www.youtube.com/watch?v=dedGFA5WGNE&t=1228s) Various distance metrics such as Kolmogorov-Smirnov, Earth Mover's Distance, and entropy differences are used to compare data distributions.
- [25:42](https://www.youtube.com/watch?v=dedGFA5WGNE&t=1542s) Dynamic anomalies can be detected by tracking how the distance between data sources changes over time within the metric space.
- [27:52](https://www.youtube.com/watch?v=dedGFA5WGNE&t=1672s) Interactive analysis powered by GPUs is essential for scaling big data similarity computations and allowing users to adjust parameters.

## Takeaways

- Avoid supervised learning and classification models for anomaly detection when dealing with extreme class imbalance.
- Use unsupervised methods that calculate metric distances between data distributions to effectively find outliers in big data.
- Incorporate interactive visualization and GPU acceleration to make exploring large similarity matrices feasible.

## Questions this talk answers

- Why do traditional supervised classification models fail when applied to anomaly detection in big data?
- How can metric distances between marginal distributions be used to detect group and dynamic anomalies?
- What strategies can be used to handle high dimensionality and performance bottlenecks when computing large similarity matrices?

## Technologies

GPU

## Tags

anomaly detection, big data, data distributions, gpu acceleration, similarity matrix, unsupervised learning
