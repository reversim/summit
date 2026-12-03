# Early Detection of Cancer: Using NLP Classifiers to Analyze Medical Research Papers

- Speaker: [Limor Lahiani](/wiki/speakers/limor-lahiani.md)
- Event: [Reversim Summit 2016](/wiki/years/2016.md)
- Video: https://www.youtube.com/watch?v=H0hiqWJYw8c
- Transcript: [/transcripts/2016/13-H0hiqWJYw8c.md](/transcripts/2016/13-H0hiqWJYw8c.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Data Science](/wiki/topics/data-science.md), [Python](/wiki/topics/python.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker presents a collaborative project aimed at extracting biomedical relations from massive corpuses of research papers to assist in early cancer detection. By analyzing text containing microRNAs and genes, the speaker built a pipeline to translate unstructured text into an interactive graph of biomedical entities. The talk covers the machine learning approach used for relation extraction, comparing simple text features against complex models. Ultimately, the audience learns how to apply natural language processing techniques to bridge unstructured data and structured knowledge graphs.

## Key points

- [2:24](https://www.youtube.com/watch?v=H0hiqWJYw8c&t=144s) The speaker collaborated with a startup developing a simple blood test device to detect cancer using microRNA biomarkers.
- [6:46](https://www.youtube.com/watch?v=H0hiqWJYw8c&t=406s) Biomedical knowledge is scattered across millions of unstructured documents in repositories like NCBI, requiring visualization tools.
- [9:00](https://www.youtube.com/watch?v=H0hiqWJYw8c&t=540s) The core engineering challenge is relation extraction, defined as translating an unstructured text corpus into a graph of connected entities.
- [20:03](https://www.youtube.com/watch?v=H0hiqWJYw8c&t=1203s) Distant supervision is used to generate training datasets by aligning unlabeled text with manually curated databases.
- [23:16](https://www.youtube.com/watch?v=H0hiqWJYw8c&t=1396s) Entity replacement and text trimming help focus the classifier on the relationship descriptors rather than specific gene names.
- [25:30](https://www.youtube.com/watch?v=H0hiqWJYw8c&t=1530s) Feature extraction experiments tested bag-of-words, n-grams, part-of-speech tagging, and word embeddings.
- [28:40](https://www.youtube.com/watch?v=H0hiqWJYw8c&t=1720s) Simpler models and bag-of-words approaches outperformed complex language models because biomedical relationship phrasing is limited.
- [34:30](https://www.youtube.com/watch?v=H0hiqWJYw8c&t=2070s) Future iterations of the system will incorporate researcher feedback loops and metadata weighting to improve accuracy.

## Takeaways

- Start with simple machine learning models and text representations before adopting complex neural networks.
- Use distant supervision when working with unlabelled text by leveraging existing curated databases as weak labels.
- Apply entity replacement and sentence trimming to isolate relationship verbs and adjectives from specific entity names.

## Questions this talk answers

- How can you train a relation extraction classifier when you lack manually labelled text data?
- Why might simple bag-of-words features outperform complex deep learning models for specific text classification tasks?
- How do you process and clean biomedical text corpora to build a searchable knowledge graph?

## Technologies

Python, NLTK, GitHub, Jupyter

## Tags

bioinformatics, machine learning, nlp, python, relation extraction, text classification
