# Escaping the "Double-Token Tax": Scalable LLM Analytics for Conversational Agents

- Speaker: [Haim Cohen](/wiki/speakers/haim-cohen.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=Tgy_gIi0oRA
- Transcript: [/transcripts/2026/55-Tgy_gIi0oRA.md](/transcripts/2026/55-Tgy_gIi0oRA.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [AI and LLMs](/wiki/topics/generative-ai.md), [Data Science](/wiki/topics/data-science.md), [Cloud Computing](/wiki/topics/cloud.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker addresses the high cost of using large language models to analyze conversational data from voice agents, a problem termed the double-token tax. To solve this at scale without overspending, the speaker proposes hybrid approaches combining classic machine learning techniques like embeddings and clustering with targeted LLM usage. By generating vector embeddings and categorizing data before applying models, teams can efficiently surface insights and answer ad-hoc questions. Ultimately, listeners learn how to maintain high accuracy and consistency while dramatically reducing API and token costs.

## Key points

- [1:10](https://www.youtube.com/watch?v=Tgy_gIi0oRA&t=70s) The speaker introduces the double-token tax, which occurs when you spend massive amounts of tokens interacting with users via a conversational agent and then spend just as many tokens analyzing those conversations with an LLM.
- [6:53](https://www.youtube.com/watch?v=Tgy_gIi0oRA&t=413s) The first step in analyzing unstructured conversation data without wasting tokens is converting text from each conversation into vector embeddings.
- [7:51](https://www.youtube.com/watch?v=Tgy_gIi0oRA&t=471s) By applying clustering algorithms to the vector embeddings, the system groups millions of conversations into manageable thematic clusters.
- [11:46](https://www.youtube.com/watch?v=Tgy_gIi0oRA&t=706s) To handle cluster drift and ensure historical consistency week over week, a similarity matrix and the Hungarian algorithm are used to map new centroids to previous ones.
- [15:39](https://www.youtube.com/watch?v=Tgy_gIi0oRA&t=939s) Language bias is neutralized by computing and subtracting the average embedding vector per language, unifying all conversations into a shared geometric space.
- [21:33](https://www.youtube.com/watch?v=Tgy_gIi0oRA&t=1293s) For ad-hoc analytics queries, a teacher-student machine learning pipeline utilizes a powerful LLM to label a small sample, which then trains a lightweight proxy model to classify millions of records cheaply.

## Takeaways

- Combine classic machine learning methods like clustering and linear models with generative AI to avoid excessive token costs.
- Use vector embeddings and language-specific centroid subtraction to normalize multi-lingual conversational datasets.
- Implement teacher-student classification pipelines to scale predictions across millions of items efficiently.

## Questions this talk answers

- How can you analyze millions of conversational agent logs using LLMs without incurring massive token costs?
- How do you handle cluster drift and maintain data labeling consistency over time when reprocessing logs?
- What is the best way to prevent language bias from skewing unsupervised clustering results in a multi-lingual system?

## Technologies

BigQuery

## Tags

clustering, conversational agents, cost optimization, embeddings, llm analytics, machine learning
