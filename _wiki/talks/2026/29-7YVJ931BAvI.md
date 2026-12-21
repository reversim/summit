# The Curious Case of Training a Small but Mighty Agent

- Speaker: [Moran Mizrahi](/wiki/speakers/moran-mizrahi.md), [Avinoam Bitton](/wiki/speakers/avinoam-bitton.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=7YVJ931BAvI
- Transcript: [/transcripts/2026/29-7YVJ931BAvI.md](/transcripts/2026/29-7YVJ931BAvI.md)
- Language: Hebrew · Type: talk · Level: advanced
- Topics: [Machine Learning](/wiki/topics/machine-learning.md), [AI and LLMs](/wiki/topics/generative-ai.md), [Cloud Computing](/wiki/topics/cloud.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The talk explores the journey of training a small, specialized AI agent instead of relying on expensive frontier models. The speakers detail the distillation process using a larger teacher model to generate trajectories for a smaller student model. They discuss training methodologies like SFT, STaR, DPO, and reinforcement learning, alongside evaluating common pitfalls in small agents. Finally, they demonstrate how optimizing the agent's harness with context management, error recovery, and domain knowledge injection bridges the performance gap.

## Key points

- [2:06](https://www.youtube.com/watch?v=7YVJ931BAvI&t=126s) An AI agent combines a model acting as the brain with a harness framework that manages the execution loop and tools.
- [5:00](https://www.youtube.com/watch?v=7YVJ931BAvI&t=300s) Using frontier models for IT log investigations leads to high costs, latency issues, and privacy concerns regarding sensitive data.
- [6:58](https://www.youtube.com/watch?v=7YVJ931BAvI&t=418s) Agent distillation involves recording trajectories from a powerful teacher model to train a smaller student model to mimic its execution steps.
- [12:42](https://www.youtube.com/watch?v=7YVJ931BAvI&t=762s) Training approaches range from Supervised Fine-Tuning on successful paths to STaR, DPO, and Reinforcement Learning.
- [19:27](https://www.youtube.com/watch?v=7YVJ931BAvI&t=1167s) Evaluating small agents reveals failure modes like context flooding, hallucinations, goal forgetting, and a lack of domain knowledge.
- [23:17](https://www.youtube.com/watch?v=7YVJ931BAvI&t=1397s) Modifying the harness framework with smart context pruning, error recovery, and domain dictionaries drastically improves small agent performance.

## Takeaways

- Distill expensive frontier models into smaller open-source models using collected teacher trajectories to reduce cost and latency.
- Address small model limitations by offloading complexity into the harness framework rather than expecting the model to handle everything.
- Implement context management and automatic error recovery in the harness to prevent cascading failures during agent execution.

## Questions this talk answers

- How can I distill a large frontier model into a smaller, cost-effective agent?
- What are the best training methods for agentic workflows beyond standard SFT?
- How can harness engineering compensate for the limitations of small language models?

## Technologies

Python, Pandas, Qwen, Llama

## Tags

ai agents, cost optimization, llm fine-tuning, model distillation, prompt engineering, reinforcement learning
