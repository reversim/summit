# Prepare for the Fragmented Web Revolution

- Speaker: [Liad Yosef](/wiki/speakers/liad-yosef.md), [Ido Salomon](/wiki/speakers/ido-salomon.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=hkd0NBNJsDY
- Transcript: [/transcripts/2025/52-hkd0NBNJsDY.md](/transcripts/2025/52-hkd0NBNJsDY.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Generative AI](/wiki/topics/generative-ai.md), [Frontend](/wiki/topics/frontend.md), [Machine Learning](/wiki/topics/machine-learning.md), [Networking](/wiki/topics/networking.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The talk explores the transition from traditional web applications to the "fragmented web," where personal AI assistants mediate interactions through protocols like MCP (Model Context Protocol). The speakers introduce MCPUI, an open standard that lets applications send interactive UI components directly into chat interfaces instead of raw text. Attendees learn how this architecture preserves company identity and user experience while allowing AI agents to seamlessly orchestrate complex workflows across multiple services. Ultimately, the talk demonstrates how developers can break down monolithic web apps into atomic, agent-friendly components.

## Key points

- [2:16](https://www.youtube.com/watch?v=hkd0NBNJsDY&t=136s) The Model Context Protocol (MCP) emerged as a universal connector, allowing AI models to interact with various applications through a single standardized protocol.
- [3:22](https://www.youtube.com/watch?v=hkd0NBNJsDY&t=202s) While exposing backend data as text via MCP is powerful, raw text responses degrade user experience and strip applications of their brand identity.
- [5:27](https://www.youtube.com/watch?v=hkd0NBNJsDY&t=327s) The speakers introduce MCPUI, an open-source extension to MCP that enables applications to send interactive UI components and widgets into chat interfaces.
- [7:38](https://www.youtube.com/watch?v=hkd0NBNJsDY&t=458s) MCPUI operates by passing UI resources from the MCP server to the client agent, using event handlers and post-messages to manage user interactions.
- [14:03](https://www.youtube.com/watch?v=hkd0NBNJsDY&t=843s) The concept of the "fragmented web" suggests that traditional multi-tab browsing will be replaced by personal AI assistants coordinating atomic UI snippets from different services.
- [19:27](https://www.youtube.com/watch?v=hkd0NBNJsDY&t=1167s) Architectural concerns such as application state management, security via sandboxed iframes, and UI styling consistency are addressed natively within the MCPUI protocol.
- [25:41](https://www.youtube.com/watch?v=hkd0NBNJsDY&t=1541s) Future developments for MCPUI include robust authentication mechanisms and multi-platform support for mobile clients beyond the web.

## Takeaways

- Deconstruct monolithic web applications into atomic, reusable UI components that can be embedded directly inside AI chat assistants.
- Adopt the MCPUI open standard to send interactive widgets, maintaining brand identity and user experience within third-party AI hosts.
- Design asynchronous event-driven communication flows where user intents trigger actions and tool executions across disparate connected services.

## Questions this talk answers

- How can my application maintain its brand identity and user experience when exposed through an AI chat assistant?
- What is the architectural difference between standard MCP text resources and MCPUI interactive components?
- How does MCPUI handle security and state management when rendering third-party UI inside an AI host?

## Technologies

Python, TypeScript, Ruby, React, HTML, CSS, ChatGPT, Claude, Shopify, Hugging Face, Postman, 11Labs

## Tags

ai agents, frontend architecture, generative ai, mcp, protocol design, ui/ux
