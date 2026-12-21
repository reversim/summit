# Beyond LLM-as-a-Judge: Math-Based Response Evaluation

- Speaker: [Elad Laor](/wiki/speakers/elad-laor.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=hDRLj5Zg8Jk
- Transcript: [/transcripts/2026/18-hDRLj5Zg8Jk.md](/transcripts/2026/18-hDRLj5Zg8Jk.md)
- Language: Hebrew · Type: talk · Level: advanced
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [AI and LLMs](/wiki/topics/generative-ai.md), [Open Source](/wiki/topics/open-source.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses the limitations of using a large language model as a judge to evaluate hallucinations in responses, pointing out issues with latency, cost, and the judge model's own fallibility. To solve this, the speaker introduces a math-based approach using semantic entropy and probing the hidden states of open-weight models to predict uncertainty before generation occurs. By capturing the model's 'poker face' at a specific point during inference, developers can train a lightweight classifier with near-zero latency. The audience learns how to implement this efficient evaluation method to detect unreliable outputs without relying on expensive external judges.

## Key points

- [0:15](https://www.youtube.com/watch?v=hDRLj5Zg8Jk&t=15s) Using a large language model as a judge for hallucination detection creates high latency, excessive costs, and risks its own hallucinations.
- [1:12](https://www.youtube.com/watch?v=hDRLj5Zg8Jk&t=72s) Entropy serves as a mathematical measure of uncertainty determined by the number of possibilities and the distribution of probabilities.
- [2:09](https://www.youtube.com/watch?v=hDRLj5Zg8Jk&t=129s) Semantic entropy measures uncertainty by sampling multiple responses and evaluating semantic equivalence between them rather than relying on self-reported confidence.
- [3:05](https://www.youtube.com/watch?v=hDRLj5Zg8Jk&t=185s) Instead of asking a large judge model, a small trained model from Hugging Face can determine semantic similarity and consistency.
- [4:03](https://www.youtube.com/watch?v=hDRLj5Zg8Jk&t=243s) By extracting hidden states from open-weight models during inference, developers can train a classifier to predict semantic entropy with zero additional generation latency.

## Takeaways

- Avoid using large language models as judges for every response due to performance and financial costs.
- Use semantic entropy and response consistency across multiple samples to reliably detect model uncertainty.
- Leverage internal hidden states from open-weight models to predict hallucinations before generating full text.

## Questions this talk answers

- How can I detect LLM hallucinations without doubling my inference costs using another model?
- What is semantic entropy and how does it correlate with model accuracy?
- How do I use hidden states from open-weight models to predict response uncertainty?

## Technologies

Hugging Face

## Tags

entropy, hallucinations, llm, machine learning, nlp, open source
