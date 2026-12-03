# Cooking Up Creativity: Harnessing AI and ChatGPT to Whip Up Delicious Recipes!

- Speaker: [Moran Mizrahi](/wiki/speakers/moran-mizrahi.md)
- Event: [Reversim Summit 2024](/wiki/years/2024.md)
- Video: https://www.youtube.com/watch?v=_pQNJ6LecGI
- Transcript: [/transcripts/2024/21-_pQNJ6LecGI.md](/transcripts/2024/21-_pQNJ6LecGI.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [Generative AI](/wiki/topics/generative-ai.md), [Algorithms](/wiki/topics/algorithms.md), [Data Science](/wiki/topics/data-science.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the concept of computational creativity and demonstrates how to build an automated recipe generator that overcomes the inherent limitations of standard language models. By observing human creativity, the speaker establishes three core principles: combining existing ideas, using the balloon model of generating many ideas and filtering the best ones, and ensuring novelty paired with value. The resulting algorithm translates recipes into tree structures, computes edit distances to combine them meaningfully, and filters results using chemical and food datasets. Ultimately, the audience learns how to apply these design patterns to build creative generators across various domains.

## Key points

- [2:35](https://www.youtube.com/watch?v=_pQNJ6LecGI&t=155s) Standard language models often fail at true creativity because they rely heavily on statistical probabilities and tend to repeat common, cliché outputs.
- [6:33](https://www.youtube.com/watch?v=_pQNJ6LecGI&t=393s) Adjusting temperature parameters in language models only controls randomness rather than true creativity or novelty.
- [10:05](https://www.youtube.com/watch?v=_pQNJ6LecGI&t=605s) The first core principle of creativity is that it fundamentally stems from combining existing ideas and concepts that are distant from each other in memory.
- [13:06](https://www.youtube.com/watch?v=_pQNJ6LecGI&t=786s) The balloon model describes the human creative process in two steps: generating a large quantity and variety of ideas, and then filtering them down to the best ones.
- [15:36](https://www.youtube.com/watch?v=_pQNJ6LecGI&t=936s) The third principle states that a creative output must satisfy two conditions: novelty and value.
- [21:05](https://www.youtube.com/watch?v=_pQNJ6LecGI&t=1265s) The proposed recipe generator uses language models to translate natural language recipes into tree structures representing ingredients and cooking actions.
- [23:14](https://www.youtube.com/watch?v=_pQNJ6LecGI&t=1394s) Tree edit distance algorithms are applied to combine different recipe trees while preserving the analogous roles of ingredients.
- [24:17](https://www.youtube.com/watch?v=_pQNJ6LecGI&t=1457s) The filtering component evaluates novelty by identifying outlier ingredients and assesses value using external chemical flavor databases and food datasets.

## Takeaways

- Break down human creative processes into algorithmic design patterns consisting of broad generation followed by strict filtering.
- Use language models for tasks they excel at, such as translating unstructured text into structured representations rather than relying on them directly for raw creativity.
- Represent complex domains as tree structures to enable meaningful programmatic manipulations like tree edit distance.

## Questions this talk answers

- How can we make large language models produce more creative and less repetitive outputs?
- What is the balloon model in computational creativity and how do we implement its generation and filtering phases?
- How can tree representations and edit distance algorithms be used to combine disparate concepts programmatically?

## Technologies

ChatGPT, OpenAI, Stable Diffusion, DALL-E

## Tags

algorithms, computational creativity, data science, llm limitations, natural language processing, system architecture
