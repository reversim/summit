# How to Cheat at Hebrew Codenames (Without an LLM)

- Speaker: [Shmulik Cohen](/wiki/speakers/shmulik-cohen.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=JjzsHq-b1t0
- Transcript: [/transcripts/2026/42-JjzsHq-b1t0.md](/transcripts/2026/42-JjzsHq-b1t0.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Algorithms](/wiki/topics/algorithms.md), [Game Development](/wiki/topics/game-development.md), [AI and LLMs](/wiki/topics/generative-ai.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares the journey of building a free, non-LLM Hebrew co-pilot for the game Codenames. Using FastText word embeddings and custom algorithms, the tool helps players find better clues while avoiding forbidden words and board hazards. The talk highlights the unique NLP challenges of the Hebrew language, such as root extraction and spelling variants. Ultimately, the project demonstrates how deterministic embedding models can outperform large language models for specific game-based tasks.

## Key points

- [0:14](https://www.youtube.com/watch?v=JjzsHq-b1t0&t=14s) The speaker set out to build a Hebrew Codenames co-pilot without using an LLM after a casual challenge during a birthday party.
- [1:10](https://www.youtube.com/watch?v=JjzsHq-b1t0&t=70s) FastText embeddings were chosen because they map words to a vector space where semantic proximity indicates good clues.
- [2:07](https://www.youtube.com/watch?v=JjzsHq-b1t0&t=127s) A major Hebrew-specific challenge was preventing the model from suggesting words that share roots or linguistic forms with words already on the board.
- [3:07](https://www.youtube.com/watch?v=JjzsHq-b1t0&t=187s) Filtering a dictionary of 30,000 words down to a clean vocabulary of about 4,200 words removed unhelpful grammatical particles and conversational filler.
- [4:04](https://www.youtube.com/watch?v=JjzsHq-b1t0&t=244s) The final scoring system calculates a safety margin distance to balance between safe, conservative clues and risky, high-reward ones.

## Takeaways

- Word embeddings like FastText provide a lightweight, deterministic alternative to LLMs for semantic matching tasks.
- Processing morphologically rich languages like Hebrew requires handling root extraction and spelling variants explicitly.
- Curating a clean vocabulary domain-specifically prevents models from suggesting common conversational words that make poor game clues.

## Questions this talk answers

- How do you implement semantic word matching without relying on a large language model?
- What are the main NLP challenges when processing Hebrew word roots and spelling variations?
- How can you balance risk and reward algorithmically when generating game clues?

## Technologies

FastText, OpenAI

## Tags

algorithms, gamedev, hebrew, nlp, word embeddings
