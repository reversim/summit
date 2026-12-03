# One of Us Is an Agent!

- Speaker: [Niv Eckhaus](/wiki/speakers/niv-eckhaus.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=JBXFg0QAQuc
- Transcript: [/transcripts/2025/49-JBXFg0QAQuc.md](/transcripts/2025/49-JBXFg0QAQuc.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Generative AI](/wiki/topics/generative-ai.md), [Machine Learning](/wiki/topics/machine-learning.md), [Data Science](/wiki/topics/data-science.md), [UX Design](/wiki/topics/ux-design.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores how large language models can participate naturally in group conversations by playing the game of Mafia. While standard language models are synchronous and respond immediately to every input, the speaker introduces an asynchronous agent architecture comprising a scheduler and a generator. This design enables the AI to decide when to speak and when to listen, mimicking human conversational timing. The speaker shares insights from a published dataset and experiment where human players interacted with these agents.

## Key points

- [3:31](https://www.youtube.com/watch?v=JBXFg0QAQuc&t=211s) Previous research showed that language models can be trained to detect mafia members from chat logs.
- [8:56](https://www.youtube.com/watch?v=JBXFg0QAQuc&t=536s) Standard language models are synchronous, responding instantly to every message, which feels unnatural in group chats.
- [9:56](https://www.youtube.com/watch?v=JBXFg0QAQuc&t=596s) The speaker proposes an asynchronous agent that internally decides when it is appropriate to speak or remain silent.
- [11:02](https://www.youtube.com/watch?v=JBXFg0QAQuc&t=662s) The agent architecture consists of two models: a scheduler that decides timing and a generator that produces the message.
- [16:18](https://www.youtube.com/watch?v=JBXFg0QAQuc&t=978s) A typing simulation delay is added before sending messages to prevent the agent from instantly flooding the chat.
- [19:31](https://www.youtube.com/watch?v=JBXFg0QAQuc&t=1171s) The speaker collected a dataset named LLMfia containing 33 games of humans playing alongside AI agents.
- [23:32](https://www.youtube.com/watch?v=JBXFg0QAQuc&t=1412s) Experimental results showed that 85 percent of players failed to identify the stronger 70-billion parameter model agent.

## Takeaways

- Design conversational AI agents to be asynchronous so they can choose when to contribute to group chats instead of responding to every trigger.
- Incorporate simulated typing delays to make bot communication timing feel more human-like and prevent message flooding.
- Use complex interactive games like Mafia as an effective evaluation benchmark for measuring how naturally an AI integrates into human discussions.

## Questions this talk answers

- How can you prevent a language model from responding to every single message in a group chat?
- What is the difference between synchronous and asynchronous agent architectures in conversational systems?
- How can game environments be used to evaluate the natural conversational abilities of AI agents?

## Technologies

Python, T5, LLaMA, Gemini, Claude, GPT

## Tags

ai agents, conversational ai, dataset, human computer interaction, llm, nlp
