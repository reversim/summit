# Agentic AI in DevOps

- Speaker: [Bella Markovich](/wiki/speakers/bella-markovich.md), [Haggai Philip Zagury](/wiki/speakers/haggai-philip-zagury.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=tS7oXioM1CM
- Transcript: [/transcripts/2025/40-tS7oXioM1CM.md](/transcripts/2025/40-tS7oXioM1CM.md)
- Language: Hebrew · Type: talk · Level: intermediate
- Topics: [Generative AI](/wiki/topics/generative-ai.md), [DevOps](/wiki/topics/devops.md), [Machine Learning](/wiki/topics/machine-learning.md), [Productivity](/wiki/topics/productivity.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

This talk explores how to effectively integrate agentic AI and large language models into daily DevOps workflows. The speaker shares a practical research journey on automating continuous deployment troubleshooting and service provisioning using various AI models and tools. The audience learns about the importance of initial prompt engineering, managing token consumption, and shifting from basic tools to advanced protocols. Ultimately, the speakers argue that strategic context engineering and standardized AI gateways can significantly boost engineering productivity.

## Key points

- [0:00](https://www.youtube.com/watch?v=tS7oXioM1CM) The speaker introduces the rapid evolution of AI tools in software development and the motivation to research their practical application in DevOps.
- [4:31](https://www.youtube.com/watch?v=tS7oXioM1CM&t=271s) A specific DevOps use case is presented involving frequent failures in a GitHub Actions and Argo CD deployment pipeline.
- [7:08](https://www.youtube.com/watch?v=tS7oXioM1CM&t=428s) An automation workflow using low-code tools and AI is attempted to automatically detect and rerun failed deployments.
- [9:13](https://www.youtube.com/watch?v=tS7oXioM1CM&t=553s) The speaker encounters major token limit errors and realizes that inefficient prompting and excessive context quickly break the models.
- [11:24](https://www.youtube.com/watch?v=tS7oXioM1CM&t=684s) The approach is upgraded from basic tools to the Model Context Protocol to standardize tool integration with AI models.
- [14:53](https://www.youtube.com/watch?v=tS7oXioM1CM&t=893s) After hitting roadblocks with different model providers, the speaker learns the critical value of refining the initial prompt and focusing the goal.
- [19:11](https://www.youtube.com/watch?v=tS7oXioM1CM&t=1151s) The speaker proposes continuous contents engineering as a natural evolution alongside continuous integration in modern engineering.
- [21:30](https://www.youtube.com/watch?v=tS7oXioM1CM&t=1290s) The second speaker presents an organizational strategy utilizing LLM gateways, agents, and reusable skills to scale AI productivity across teams.

## Takeaways

- Carefully design and refine your initial prompts to keep context focused and avoid token limit bottlenecks.
- Utilize standardized protocols like MCP instead of ad-hoc tool configurations to let AI agents interact reliably with infrastructure.
- Evaluate AI solutions not just on technical capability, but also on token costs and operational efficiency.
- Implement centralized LLM gateways and reusable agent skills to scale AI adoption safely across engineering organizations.

## Questions this talk answers

- How can I use AI agents to automate troubleshooting in CI/CD pipelines without blowing up my token budget?
- What is the best way to connect large language models to infrastructure tools like GitHub and Argo CD securely?
- How do we transition from individual AI experimentation to a standardized organizational AI strategy in DevOps?

## Technologies

GitHub Actions, Argo CD, GCP, Slack, Cursor, OpenAI, Anthropic

## Tags

agentic ai, automation, devops, llm, platform engineering, productivity, prompt engineering
