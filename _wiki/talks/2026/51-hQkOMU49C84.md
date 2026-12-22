# Edut 710's Living Archive of the Present

- Speaker: [Renana Keydar](/wiki/speakers/renana-keydar.md), [Yael Netzer](/wiki/speakers/yael-netzer.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=hQkOMU49C84
- Transcript: [/transcripts/2026/51-hQkOMU49C84.md](/transcripts/2026/51-hQkOMU49C84.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [AI and LLMs](/wiki/topics/generative-ai.md), [Databases](/wiki/topics/databases.md), [Machine Learning](/wiki/topics/machine-learning.md), [Data Science](/wiki/topics/data-science.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The talk describes the creation and technical implementation of a massive digital archive preserving survivor testimonies from the October 7 events. The speakers discuss how they built a semantic knowledge graph and digital humanities stack to manage thousands of video interviews in real-time under crisis conditions. They also explain how they integrated a RAG-based AI system to allow users to query the archive while always grounding answers back in the original testimonies. Ultimately, the talk demonstrates how thoughtful data modeling serves not just as a technical foundation, but as an ethical commitment to the witnesses.

## Key points

- [0:14](https://www.youtube.com/watch?v=hQkOMU49C84&t=14s) Volunteers started documenting survivor testimonies in hotels in the south just days after October 7, growing into the largest digital archive for these events.
- [3:06](https://www.youtube.com/watch?v=hQkOMU49C84&t=186s) The archive's backbone relies on digital humanities concepts and rigorous metadata collection from the initial interview to public release.
- [4:09](https://www.youtube.com/watch?v=hQkOMU49C84&t=249s) Building an archive while history is actively unfolding creates unique challenges regarding incomplete context, changing locations, and decentralized volunteer work.
- [7:53](https://www.youtube.com/watch?v=hQkOMU49C84&t=473s) The knowledge model places the testimony event at the center, linking people, places, and organizations into a semantic graph rather than just storing flat files.
- [11:46](https://www.youtube.com/watch?v=hQkOMU49C84&t=706s) Distant listening techniques allow researchers to analyze large-scale linguistic patterns across thousands of transcripts, such as the recurring use of the word 'door'.
- [14:57](https://www.youtube.com/watch?v=hQkOMU49C84&t=897s) A RAG-based smart archiving system was launched to let users converse with the testimonies using LLMs while strictly citing timestamped video sources.
- [19:53](https://www.youtube.com/watch?v=hQkOMU49C84&t=1193s) Future technical challenges include improving automated transcription correction, enhancing named entity recognition, and eventually analyzing raw audio and video.

## Takeaways

- Treating data modeling as an ethical framework helps maintain data integrity and honor the subjects in sensitive, human-centric projects.
- Combining semantic knowledge graphs with modern RAG architectures enables users to explore large unstructured video archives while preserving context.
- Applying distant listening techniques to text corpora helps uncover hidden thematic patterns across thousands of individual testimonies.

## Questions this talk answers

- How do you design a data model for an archive when historical context is still actively evolving?
- How can you implement a RAG system over video transcripts while ensuring every generated answer directly links back to the original source?
- What is the architectural stack required to scale a volunteer-driven digital humanities project from dozens to thousands of rich media records?

## Technologies

Omeka S, OHMS, Python, LLM

## Tags

ai applications, archives, data modeling, digital humanities, knowledge graphs, rag, semantic web
