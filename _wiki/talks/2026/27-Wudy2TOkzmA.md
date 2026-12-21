# From a Single Skill to a Sea of Skills: Architecting LLM Agents in Production

- Speaker: [Ortal Ashkenazi](/wiki/speakers/ortal-ashkenazi.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=Wudy2TOkzmA
- Transcript: [/transcripts/2026/27-Wudy2TOkzmA.md](/transcripts/2026/27-Wudy2TOkzmA.md)
- Language: Hebrew · Type: talk · Level: advanced
- Topics: [AI and LLMs](/wiki/topics/generative-ai.md), [DevOps](/wiki/topics/devops.md), [Machine Learning](/wiki/topics/machine-learning.md), [Architecture](/wiki/topics/architecture.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores the challenges and best practices of building and managing LLM skills and agents at scale in production environments. The speaker discusses how skills differ from knowledge bases and code, shares insights from benchmark research on skill performance across various domains, and analyzes failure rates in real-world scenarios. Finally, the talk introduces a deterministic approach for gating skill selection based on user account states to prevent unnecessary errors and improve user experience.

## Key points

- [1:11](https://www.youtube.com/watch?v=Wudy2TOkzmA&t=71s) The speaker introduces a real-world example of an AI agent designed to help users manage their business, highlighting the shift from human-assisted customer service to fully automated execution.
- [4:57](https://www.youtube.com/watch?v=Wudy2TOkzmA&t=297s) A skill is defined as a component dedicated to solving complex procedures, distinguishing it from static knowledge bases, simple API tools, or hardcoded logic.
- [7:53](https://www.youtube.com/watch?v=Wudy2TOkzmA&t=473s) Benchmark data shows that while skills generally improve agent success rates, nearly half of the tasks still fail and performance varies greatly across different models and domains.
- [13:35](https://www.youtube.com/watch?v=Wudy2TOkzmA&t=815s) Analysis of production failures reveals that overly complex instructions, overly generic descriptions, and poorly handled tool errors are primary causes of skill failure.
- [16:28](https://www.youtube.com/watch?v=Wudy2TOkzmA&t=988s) The speaker provides three core production recommendations: set strict boundaries, define clear exit points for failure cases, and treat skills like code with a proper lifecycle.
- [21:16](https://www.youtube.com/watch?v=Wudy2TOkzmA&t=1276s) Scaling up to thousands of skills introduces significant overhead in semantic retrieval and often leads to agents attempting actions that are blocked by user account limitations.
- [26:55](https://www.youtube.com/watch?v=Wudy2TOkzmA&t=1615s) The speaker presents a solution called deterministic executability gating, which filters out unavailable skills using backend account data before the LLM evaluates them.
- [30:44](https://www.youtube.com/watch?v=Wudy2TOkzmA&t=1844s) Production metrics demonstrate that filtering skills based on account status drastically reduces failed executions and wasted token consumption.

## Takeaways

- Carefully choose whether to implement functionality as static knowledge, an API tool, custom code, or an LLM skill based on procedural complexity.
- Always define clear exit conditions and fallbacks inside skill instructions to prevent the model from getting stuck in infinite loops when errors occur.
- Implement early deterministic gating using account data to filter out irrelevant or impossible skills before invoking the LLM.

## Questions this talk answers

- When should a developer choose to build an LLM skill instead of writing traditional code or updating a knowledge base?
- How can you mitigate high failure rates and unpredictable behavior when scaling an agent to use hundreds of different skills?
- What is deterministic executability gating and how does it prevent agents from executing doomed workflows?

## Technologies

Python, Claude, GPT, Gemini

## Tags

ai engineering, architecture, automation, llm agents, production, scaling
