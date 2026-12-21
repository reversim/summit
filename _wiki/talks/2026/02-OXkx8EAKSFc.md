# Building On-Device AI Agents for Web Apps

- Speaker: [Gil Fink](/wiki/speakers/gil-fink.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=OXkx8EAKSFc
- Transcript: [/transcripts/2026/02-OXkx8EAKSFc.md](/transcripts/2026/02-OXkx8EAKSFc.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [AI and LLMs](/wiki/topics/generative-ai.md), [Frontend](/wiki/topics/frontend.md), [Machine Learning](/wiki/topics/machine-learning.md), [Networking](/wiki/topics/networking.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the paradigm shift of moving artificial intelligence execution from remote cloud servers directly into the user's browser using on-device small language models like Gemini Nano. The talk highlights the benefits of local AI, such as reduced token costs, enhanced data privacy, and offline availability, while demonstrating web APIs like the prompt API and summarizer API. The speaker also introduces a custom open-source framework called Prompt Chain to handle complex workflows and reasoning loops for browser-based agents. Ultimately, the audience learns how to build hybrid web applications that leverage local AI first with cloud fallbacks.

## Key points

- [0:15](https://www.youtube.com/watch?v=OXkx8EAKSFc&t=15s) Cloud-based AI has become easy to integrate via APIs and scales well, but relies entirely on remote servers and network connectivity.
- [1:17](https://www.youtube.com/watch?v=OXkx8EAKSFc&t=77s) Using cloud AI in web applications introduces challenges regarding token costs, privacy concerns, and failures during offline scenarios.
- [5:09](https://www.youtube.com/watch?v=OXkx8EAKSFc&t=309s) The browser can become the AI engine by utilizing on-device small language models like Gemini Nano running on the user's hardware.
- [6:14](https://www.youtube.com/watch?v=OXkx8EAKSFc&t=374s) Built-in web APIs such as the summarizer, translator, and prompt API allow developers to perform AI tasks directly inside the browser.
- [8:13](https://www.youtube.com/watch?v=OXkx8EAKSFc&t=493s) The speaker demonstrates how to check model availability and execute live-streaming prompts using the browser's languageModel API.
- [11:06](https://www.youtube.com/watch?v=OXkx8EAKSFc&t=666s) On-device AI is already used in production by services like CKEditor, Yahoo, and Trip.com for tasks like moderation and generating summaries.
- [15:54](https://www.youtube.com/watch?v=OXkx8EAKSFc&t=954s) The speaker introduces Prompt Chain, an open-source library designed to add reasoning loops, tools, monitoring, and human approval to browser AI agents.
- [17:54](https://www.youtube.com/watch?v=OXkx8EAKSFc&t=1074s) Developers must consider browser support, polyfills, and hardware requirements like available VRAM when deploying on-device AI applications.

## Takeaways

- Use on-device AI models to build privacy-first and offline-capable web applications without incurring cloud token costs.
- Leverage built-in browser web APIs like Gemini Nano for text summarization, translation, and general prompting.
- Implement fallback mechanisms to cloud AI when the user's browser lacks the required model support or hardware resources.

## Questions this talk answers

- How can I run AI models directly inside a web browser without relying on remote cloud servers?
- What built-in JavaScript web APIs are available for interacting with on-device language models?
- How do I handle hardware requirements, browser compatibility, and cloud fallbacks when building local-first AI applications?

## Technologies

JavaScript, Chrome, Gemini Nano, Ollama, LangChain, React, HTML

## Tags

agents, artificial intelligence, browser, edge computing, privacy, web development
