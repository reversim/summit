# What does Vision and Language processing have to do with financial data?

- Speaker: [Hadar Rosenwald](/wiki/speakers/hadar-rosenwald.md)
- Event: [Reversim Summit 2022](/wiki/years/2022.md)
- Video: https://www.youtube.com/watch?v=Q4zC7TqBS_w
- Transcript: [/transcripts/2022/45-Q4zC7TqBS_w.md](/transcripts/2022/45-Q4zC7TqBS_w.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Data Science](/wiki/topics/data-science.md), [Product Management](/wiki/topics/product-management.md), [Startups](/wiki/topics/startups.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how computer vision and natural language processing techniques can be applied to financial data to improve credit risk assessment. The speaker explains the challenges of working with sparse and imbalanced tabular financial data and demonstrates how transforming this data into matrix representations enables the use of convolutional neural networks. Furthermore, the talk highlights the importance of model explainability to meet strict financial regulations, showing how visualization tools help justify credit decisions. Ultimately, the audience learns how cross-domain applications of machine learning can unlock better performance and fairness in the fintech industry.

## Key points

- [1:35](https://www.youtube.com/watch?v=Q4zC7TqBS_w&t=95s) The speaker introduces the financial challenges faced by many consumers in the United States and the rise of fintech solutions like buy-now-pay-later services.
- [2:54](https://www.youtube.com/watch?v=Q4zC7TqBS_w&t=174s) Traditional credit scoring models often rely on conservative data, which can unfairly penalize immigrants or individuals with limited credit history.
- [7:34](https://www.youtube.com/watch?v=Q4zC7TqBS_w&t=454s) Financial credit history data is typically tabular, highly sparse, extremely imbalanced, and contains mixed data types.
- [10:56](https://www.youtube.com/watch?v=Q4zC7TqBS_w&t=656s) To leverage computer vision techniques, tabular financial data can be structured and transformed into a matrix representing correlations, similar to an image.
- [16:15](https://www.youtube.com/watch?v=Q4zC7TqBS_w&t=975s) Strict financial regulations require machine learning models in fintech to be explainable and auditable regarding their decision-making processes.
- [17:29](https://www.youtube.com/watch?v=Q4zC7TqBS_w&t=1049s) Techniques like Grad-CAM can be applied to financial matrices to generate heatmaps, providing the necessary explainability for regulatory compliance.
- [21:55](https://www.youtube.com/watch?v=Q4zC7TqBS_w&t=1315s) Natural language processing concepts like self-supervised learning and masking can also be adapted to understand sequences of financial trades and history.

## Takeaways

- Consider applying successful machine learning architectures from one domain, such as computer vision, to completely different domains like tabular financial data.
- Ensure robust model explainability and documentation when building machine learning systems for heavily regulated industries.
- Do not shy away from bold experimental research projects if you have sufficient data, computational resources, and management backing.

## Questions this talk answers

- How can you apply computer vision convolutional networks to non-image tabular data?
- What methods can be used to ensure regulatory compliance and explainability in deep learning financial models?
- How do you handle severe class imbalance and sparsity in financial credit datasets?

## Technologies

Python

## Tags

computer vision, credit scoring, fintech, machine learning, model explainability, nlp, tabular data
