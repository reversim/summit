# The Agent Acts, The Owner Sleeps: Trust and Control For an Always-On AI Agent

- Speaker: [Jenia Barabanov](/wiki/speakers/jenia-barabanov.md)
- Event: [Reversim Summit 2026](/wiki/years/2026.md)
- Video: https://www.youtube.com/watch?v=a9pnOlI9wTI
- Transcript: [/transcripts/2026/51-a9pnOlI9wTI.md](/transcripts/2026/51-a9pnOlI9wTI.md)
- Language: Hebrew and English · Type: talk · Level: advanced
- Topics: [AI and LLMs](/wiki/topics/generative-ai.md), [Security](/wiki/topics/security.md), [Architecture](/wiki/topics/architecture.md), [DevOps](/wiki/topics/devops.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker discusses the architectural challenges of building always-on AI agents that operate autonomously on behalf of users. The main argument is that naive prompt instructions and full LLM autonomy are insufficient for safety, requiring a hybrid approach of deterministic harnesses and LLM-powered composers and interpreters. The audience learns how to implement a secure approval workflow for potentially destructive agent actions while maintaining user trust and control.

## Key points

- [2:07](https://www.youtube.com/watch?v=a9pnOlI9wTI&t=127s) Moving from a reactive CRM with bolted-on AI features to an always-on agent model changes how users interact with the system.
- [4:54](https://www.youtube.com/watch?v=a9pnOlI9wTI&t=294s) The standard agentic loop works in a produce-and-consume cycle where the LLM generates tool calls that are executed by the harness.
- [6:47](https://www.youtube.com/watch?v=a9pnOlI9wTI&t=407s) Relying purely on natural language system instructions to control agent behavior fails because LLM compliance rates drop as instructions accumulate.
- [8:40](https://www.youtube.com/watch?v=a9pnOlI9wTI&t=520s) A deterministic gate placed in the tool runner checks static attributes of each tool call to catch potentially destructive or risky actions.
- [14:24](https://www.youtube.com/watch?v=a9pnOlI9wTI&t=864s) An LLM-based composer translates held tool calls and conversation context into natural, reasoned approval requests for the user.
- [20:17](https://www.youtube.com/watch?v=a9pnOlI9wTI&t=1217s) A smaller decision model or interpreter categorizes user replies to determine if they are approvals, clarifications, or edits.
- [24:25](https://www.youtube.com/watch?v=a9pnOlI9wTI&t=1465s) Systems can learn from repeated user approvals to establish standing consents that reduce friction and unnecessary prompts.
- [27:15](https://www.youtube.com/watch?v=a9pnOlI9wTI&t=1635s) The core architectural lesson is to strictly separate deterministic system harnesses from non-deterministic LLM components.

## Takeaways

- Never rely solely on prompt instructions to prevent an LLM from making unauthorized or destructive actions.
- Implement static safety attributes on all tools to deterministically gate risky operations before execution.
- Use a dedicated LLM composer and an interpreter model to handle the human approval lifecycle cleanly and contextually.

## Questions this talk answers

- How can you prevent an autonomous AI agent from executing dangerous or unwanted tool calls?
- What is the architectural pattern for handling user approvals in an asynchronous agentic loop?
- How do you distinguish between user clarifications and actual approvals when processing conversational responses?

## Tags

ai agents, architecture, automation, human in the loop, llm security, trust and safety
