# Entity and Word Embbeding: Evaluation and Out-Of-Box Thinking

- Speaker: [Dor Amir](/wiki/speakers/dor-amir.md)
- Event: [Reversim Summit 2019](/wiki/years/2019.md)
- Video: https://www.youtube.com/watch?v=L6PnNAmT-4Q
- Transcript: [/transcripts/2019/70-L6PnNAmT-4Q.md](/transcripts/2019/70-L6PnNAmT-4Q.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Data Science](/wiki/topics/data-science.md), [Generative AI](/wiki/topics/generative-ai.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses how Word2Vec algorithms can be adapted beyond natural language processing to create entity embeddings for e-commerce platforms. The talk explains how to construct item and entity vectors from user behavior streams, such as click sequences leading to purchases. Furthermore, the speaker explores evaluation methods like hit rate, NDCG, and manual dimensional reduction to validate the embedding space. Finally, the audience learns how these embeddings can generate business insights and be tuned using hyperparameter optimization.

## Key points

- [1:15](https://www.youtube.com/watch?v=L6PnNAmT-4Q&t=75s) Word embedding algorithms like Word2Vec map words to a continuous vector space while preserving linguistic relationships.
- [2:23](https://www.youtube.com/watch?v=L6PnNAmT-4Q&t=143s) Entity embeddings apply Word2Vec concepts to non-NLP domains by treating system entities as words and behavioral contexts as sentences.
- [4:25](https://www.youtube.com/watch?v=L6PnNAmT-4Q&t=265s) User click streams ending in a purchase are used as input sentences to train product embeddings with a specific window size.
- [6:44](https://www.youtube.com/watch?v=L6PnNAmT-4Q&t=404s) Evaluating embeddings is crucial using recommendation metrics like Hit Rate at K and NDCG to ensure logical groupings.
- [8:46](https://www.youtube.com/watch?v=L6PnNAmT-4Q&t=526s) Dimensionality reduction techniques such as PCA and t-SNE allow for manual visual inspection of the embedding space and edge cases.
- [14:08](https://www.youtube.com/watch?v=L6PnNAmT-4Q&t=848s) Behavioral embeddings can also be applied to categorical entities like countries, revealing unexpected cultural and regional similarities without using explicit features.
- [17:17](https://www.youtube.com/watch?v=L6PnNAmT-4Q&t=1037s) Addressing the out-of-vocabulary problem requires temporary fallback strategies until sufficient behavioral data accumulates for new items.

## Takeaways

- Adapt NLP embedding algorithms like Word2Vec for non-text entities by treating user behavioral sequences as sentences.
- Always validate and evaluate embedding spaces using a combination of automated metrics like Hit Rate and manual inspections.
- Use behavioral data instead of explicit feature engineering to capture true entity relationships and similarities.

## Questions this talk answers

- How can Word2Vec be applied to non-textual entities like products or countries?
- What are effective evaluation methods for validating custom embedding spaces?
- How do you handle the out-of-vocabulary problem for new items in embedding models?

## Technologies

Word2Vec

## Tags

data science, embeddings, machine learning, nlp, personalization, recommendation systems
