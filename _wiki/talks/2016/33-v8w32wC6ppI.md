# Open Source / HebMorph - Hebrew made searchable

- Speaker: [Itamar Syn-Hershko](/wiki/speakers/itamar-syn-hershko.md)
- Event: [Reversim Summit 2016](/wiki/years/2016.md)
- Video: https://www.youtube.com/watch?v=v8w32wC6ppI
- Transcript: [/transcripts/2016/33-v8w32wC6ppI.md](/transcripts/2016/33-v8w32wC6ppI.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Databases](/wiki/topics/databases.md), [Machine Learning](/wiki/topics/machine-learning.md), [Open Source](/wiki/topics/open-source.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses the challenges of implementing search and text analysis in Hebrew due to its complex morphology, lack of vowels, and ambiguous prefixes and suffixes. To solve this, the speaker developed an open-source morphology analyzer that reduces words to their base forms (lemmas) before indexing. This solution integrates with popular search engines and helps bridge the gap between human understanding and computer limitations. The audience learns how natural language processing techniques can be applied to make Hebrew text searchable and retrievable.

## Key points

- [0:09](https://www.youtube.com/watch?v=v8w32wC6ppI&t=9s) The speaker introduces an open-source project dealing with Hebrew text analysis and demonstrates how context is crucial for human readers to understand unvocalized Hebrew text.
- [1:11](https://www.youtube.com/watch?v=v8w32wC6ppI&t=71s) Hebrew is easy for humans because of contextual learning, but computers lack this intuition and struggle with unvocalized text and grammar variations.
- [2:34](https://www.youtube.com/watch?v=v8w32wC6ppI&t=154s) The speaker introduces their background in search engines and presents a custom plugin developed for search platforms to handle complex text processing.
- [3:34](https://www.youtube.com/watch?v=v8w32wC6ppI&t=214s) An explanation of standard inverted index creation is provided, showing how text is tokenized and mapped to document IDs for efficient retrieval.
- [4:42](https://www.youtube.com/watch?v=v8w32wC6ppI&t=282s) Hebrew introduces severe complexities to search engines because of prefixes, suffixes, root variations, and ambiguity without vowel pointing.
- [5:52](https://www.youtube.com/watch?v=v8w32wC6ppI&t=352s) The proposed solution relies on lemmatization rather than simple stemming, mapping different word forms to a standardized base dictionary form.
- [7:00](https://www.youtube.com/watch?v=v8w32wC6ppI&t=420s) The open-source tool, available for both .NET and Java environments, integrates directly with major search engines to solve Hebrew search challenges.
- [8:05](https://www.youtube.com/watch?v=v8w32wC6ppI&t=485s) The project is licensed under AGPL3 to support commercial sustainability while keeping non-commercial and open-source usage free.

## Takeaways

- Use lemmatization instead of basic stemming when building search solutions for morphologically rich languages like Hebrew.
- Account for prefixes, suffixes, and spelling variations by standardizing terms to a dictionary base form during indexing.
- Leverage open-source natural language processing tools to enhance search relevance and recall in non-English applications.

## Questions this talk answers

- How does lemmatization improve Hebrew search relevance compared to standard stemming?
- How can I integrate Hebrew morphological analysis into an existing search engine like Elasticsearch?
- What are the licensing implications of using copyleft open-source software in commercial applications?

## Technologies

Elasticsearch, Solr, Lucene, Java, .NET

## Tags

hebrew, indexing, morphology, natural language processing, open source, search engines
