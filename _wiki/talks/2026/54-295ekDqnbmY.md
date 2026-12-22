# Six Months Living with a Personal Agent: What Works, What Broke, What I Learned

- Speaker: [Dvir Arad](/wiki/speakers/dvir-arad.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=295ekDqnbmY
- Transcript: [/transcripts/2026/54-295ekDqnbmY.md](/transcripts/2026/54-295ekDqnbmY.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [AI and LLMs](/wiki/topics/generative-ai.md), [Architecture](/wiki/topics/architecture.md), [DevOps](/wiki/topics/devops.md), [Security](/wiki/topics/security.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker shares their six-month journey of building and living with a personal AI agent running on a virtual private server and connected via WhatsApp. They discuss automating daily tasks like school group chats, negotiating bills, and even making phone calls to local service providers. Through trial and error, the speaker highlights the architectural challenges, such as handling API authentications, token usage, and strict boundary controls. Ultimately, the talk emphasizes the importance of data privacy, maintaining deterministic system-level guardrails, and taking full ownership of a customized AI workflow.

## Key points

- [1:12](https://www.youtube.com/watch?v=295ekDqnbmY&t=72s) The speaker built a personal agent running inside a container on a VPS, accessible via WhatsApp to manage daily life.
- [3:14](https://www.youtube.com/watch?v=295ekDqnbmY&t=194s) The agent architecture uses an open-source tool connected to WhatsApp Web, a SQLite database for memory, and Claude Code running in Docker.
- [5:08](https://www.youtube.com/watch?v=295ekDqnbmY&t=308s) Initial issues with token exhaustion and timezone mismatches were resolved by running scheduled batch tasks instead of real-time processing and enforcing local time settings.
- [8:02](https://www.youtube.com/watch?v=295ekDqnbmY&t=482s) Moving from custom Google OAuth scripts to a managed MCP server solved recurring authentication expiration issues for Gmail integrations.
- [9:57](https://www.youtube.com/watch?v=295ekDqnbmY&t=597s) The agent successfully negotiated home insurance rates down by over a thousand shekels through automated email communication while the speaker was abroad.
- [11:50](https://www.youtube.com/watch?v=295ekDqnbmY&t=710s) Relying purely on memory prompts to prevent the agent from sending emails without permission failed, proving that critical safety rules must reside in code or configuration.
- [14:41](https://www.youtube.com/watch?v=295ekDqnbmY&t=881s) Voice calls were integrated using a voice agent platform and telephony API, though real-time Hebrew speech-to-text latency remains a challenge.
- [20:23](https://www.youtube.com/watch?v=295ekDqnbmY&t=1223s) Building a custom agent ensures complete privacy for sensitive personal data while offering full control over rules and extensions.

## Takeaways

- Enforce critical safety boundaries and permissions through system configuration rather than relying solely on memory prompts.
- Use scheduled batch jobs instead of real-time event listening for heavy notification streams to drastically reduce token consumption.
- Isolate different use cases into separate agent containers with dedicated contexts and restricted access rights.

## Questions this talk answers

- How can I build a personal AI assistant that integrates with messaging apps like WhatsApp?
- What are the best architectural practices for managing agent memory, tool execution, and data privacy?
- How do you handle reliable authentication and state management for third-party service integrations in AI agents?

## Technologies

Claude, Docker, SQLite, AWS, Gmail, OpenAI, Twilio

## Tags

ai agents, architecture, automation, llm applications, privacy, whatsapp integration
