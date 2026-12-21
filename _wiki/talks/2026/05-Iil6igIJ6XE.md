# Stop Lying to Your Agent! Build a Service Graph It Can Trust

- Speaker: [Alon Nativ](/wiki/speakers/alon-nativ.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=Iil6igIJ6XE
- Transcript: [/transcripts/2026/05-Iil6igIJ6XE.md](/transcripts/2026/05-Iil6igIJ6XE.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Debugging](/wiki/topics/debugging.md), [AI and LLMs](/wiki/topics/generative-ai.md), [Architecture](/wiki/topics/architecture.md), [DevOps](/wiki/topics/devops.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares how their company transitioned to an AI-first engineering culture by leveraging autonomous agents for tasks like debugging, development, and on-call management. They explain that early attempts at using large language models on complex systems failed due to insufficient context and implicit assumptions. To solve this, they built a reliable service graph with structured metadata, flows, and incident histories that agents can trust. Ultimately, this transformed how engineering and other departments operate, dramatically reducing night alerts and increasing development speed.

## Key points

- [0:15](https://www.youtube.com/watch?v=Iil6igIJ6XE&t=15s) The speaker introduces the common pain of midnight production alerts and pitches the idea of letting an AI agent handle on-call duties.
- [1:15](https://www.youtube.com/watch?v=Iil6igIJ6XE&t=75s) The speaker shares background on their weather insights company and traces the evolution of developer workflows from ChatGPT to Cursor and vibe coding.
- [3:18](https://www.youtube.com/watch?v=Iil6igIJ6XE&t=198s) The company decided to become AI-first, shifting primary code generation to LLMs and experiencing a massive surge in delivery speed.
- [6:21](https://www.youtube.com/watch?v=Iil6igIJ6XE&t=381s) While LLMs easily handle small projects, they struggle in large-scale legacy environments with hundreds of microservices because they lack sufficient system context.
- [9:19](https://www.youtube.com/watch?v=Iil6igIJ6XE&t=559s) To bridge the trust gap, the team built a structured service graph containing nodes, edges, business context, and historical incident post-mortems.
- [13:10](https://www.youtube.com/watch?v=Iil6igIJ6XE&t=790s) After iterative improvements, the debugging assistant evolved into a trusted operational agent nicknamed Sanjer that successfully manages production incidents.
- [17:10](https://www.youtube.com/watch?v=Iil6igIJ6XE&t=1030s) The agents were scaled across different R&D teams and integrated directly into Slack to facilitate collaboration while maintaining strict permission boundaries.
- [22:11](https://www.youtube.com/watch?v=Iil6igIJ6XE&t=1331s) The success of the engineering agents inspired other departments like product, design, and support to build their own specialized agents.

## Takeaways

- Build a structured service graph with explicit metadata and historical incident data to give AI agents the context they need to be trustworthy.
- Do not expect out-of-the-box LLMs to understand complex enterprise systems without grounding them in internal architectural knowledge.
- Integrate operational agents into collaboration platforms like Slack while implementing robust permission controls for safe execution.

## Questions this talk answers

- How can we provide enough system context for an AI agent to safely debug large-scale microservice architectures?
- What is the best way to integrate LLM-based agents into daily engineering workflows without compromising security?
- How do you measure and build trust in autonomous agents for production on-call duties?

## Technologies

ChatGPT, Cursor, Slack, gRPC

## Tags

ai agents, architecture graph, automation, developer productivity, microservices, observability, production debugging
