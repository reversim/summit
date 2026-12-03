# When Tables Start Talking: The Next Big AI Revolution

- Speaker: [Alan Arazi](/wiki/speakers/alan-arazi.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=uJy4Z7LAQmo
- Transcript: [/transcripts/2025/43-uJy4Z7LAQmo.md](/transcripts/2025/43-uJy4Z7LAQmo.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Generative AI](/wiki/topics/generative-ai.md), [Data Science](/wiki/topics/data-science.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the next major AI revolution: foundation models for tabular data. Despite the dominance of Large Language Models in text and image domains, tabular data largely relies on traditional decision trees like XGBoost. The speaker introduces a novel hybrid architecture that combines language models with tabular transformers to create target-aware representations. This approach outperforms traditional decision trees, especially on datasets containing significant textual features. The audience learns about the limitations of current models and the potential of tabular foundation models.

## Key points

- [0:00](https://www.youtube.com/watch?v=uJy4Z7LAQmo) Tabular data is fundamental in machine learning, yet the dominant models remain traditional decision trees.
- [1:11](https://www.youtube.com/watch?v=uJy4Z7LAQmo&t=71s) The speaker introduces the research behind a new tabular foundation model designed to handle datasets with significant textual features.
- [4:28](https://www.youtube.com/watch?v=uJy4Z7LAQmo&t=268s) While deep learning historically struggled to beat decision trees on single datasets due to lack of pre-training, decision trees also have inherent weaknesses.
- [9:38](https://www.youtube.com/watch?v=uJy4Z7LAQmo&t=578s) Although Large Language Models can process tabular data, they face fundamental limitations with numbers and directional context.
- [13:52](https://www.youtube.com/watch?v=uJy4Z7LAQmo&t=832s) The speaker presents the architecture of a new model, featuring target-aware representations and a hybrid structure combining language models and tabular transformers.
- [20:08](https://www.youtube.com/watch?v=uJy4Z7LAQmo&t=1208s) Evaluation results show that this new hybrid model successfully outperforms traditional tree-based models on benchmark datasets.
- [22:10](https://www.youtube.com/watch?v=uJy4Z7LAQmo&t=1330s) Future iterations aim to incorporate multi-modal data such as images and temporal effects into tabular foundation models.

## Takeaways

- Traditional decision trees like XGBoost still dominate tabular data, but they struggle with pre-training and rich textual features.
- Using static, pre-computed embedding vectors for text in tabular tasks is suboptimal compared to end-to-end target-aware training.
- Hybrid architectures combining language models and transformers can significantly improve predictive performance on structured data.

## Questions this talk answers

- Why do traditional decision trees still outperform many deep learning approaches on standard tabular datasets?
- How can we effectively incorporate textual and numeric features into a unified deep learning architecture for tables?
- What are the main architectural limitations of using off-the-shelf Large Language Models for tabular prediction tasks?

## Technologies

XGBoost, PyTorch, Python, GPT, E5

## Tags

deep learning, embeddings, foundation models, machine learning, nlp, tabular data, transformers
