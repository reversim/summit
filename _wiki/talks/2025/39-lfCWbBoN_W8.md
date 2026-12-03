# 🔥 Generative UI: The Future of Frontend (And Why You Should Care)

- Speaker: [Daniel Ostrovsky](/wiki/speakers/daniel-ostrovsky.md)
- Event: [Reversim Summit 2025](/wiki/years/2025.md)
- Video: https://www.youtube.com/watch?v=lfCWbBoN_W8
- Transcript: [/transcripts/2025/39-lfCWbBoN_W8.md](/transcripts/2025/39-lfCWbBoN_W8.md)
- Language: Hebrew and English · Type: talk · Level: intermediate
- Topics: [Generative AI](/wiki/topics/generative-ai.md), [Frontend](/wiki/topics/frontend.md), [Microservices](/wiki/topics/microservices.md), [JavaScript](/wiki/topics/javascript.md)

> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it.

## Summary

The speaker explores the concept of Generative UI as a way for frontend developers to lead the AI revolution instead of fearing replacement. The talk demonstrates how natural language and AI intents can simplify complex enterprise applications with deep menus by routing users directly to specific micro-frontend widgets. By combining structured JSON schemas, Zod validation, and AI agents, developers can build hybrid interfaces that understand user intent and render appropriate UI components dynamically. The audience learns architectural patterns and practical techniques to integrate large language models directly into modern frontend systems.

## Key points

- [2:14](https://www.youtube.com/watch?v=lfCWbBoN_W8&t=134s) The speaker introduces the main topic of how frontend developers can lead the AI revolution rather than letting AI replace them.
- [7:41](https://www.youtube.com/watch?v=lfCWbBoN_W8&t=461s) The speaker contrasts simple e-commerce interactions with complex enterprise software and fintech applications that suffer from deep menus and heavy navigation.
- [11:01](https://www.youtube.com/watch?v=lfCWbBoN_W8&t=661s) Preparation steps for Generative UI include gathering user data, understanding user intent, and designing intent-oriented micro frontends and widgets.
- [15:20](https://www.youtube.com/watch?v=lfCWbBoN_W8&t=920s) The speaker explains declarative definitions, JSON schemas, and response formats as the contract for LLMs to safely return structured data.
- [19:48](https://www.youtube.com/watch?v=lfCWbBoN_W8&t=1188s) A live demonstration shows a hybrid chat and UI interface where natural language commands render specific functional components like balances and transactions.
- [23:10](https://www.youtube.com/watch?v=lfCWbBoN_W8&t=1390s) The speaker reviews the backend router and schema definitions using Zod to map user intents to specific component entry points.
- [27:36](https://www.youtube.com/watch?v=lfCWbBoN_W8&t=1656s) A second demonstration illustrates integrating micro frontends with external AI chat platforms using Model Context Protocol servers and UI resources.

## Takeaways

- Design your frontend architecture around user intents rather than deep hierarchical menus.
- Use JSON schemas and validation libraries like Zod to enforce reliable structured output from LLMs.
- Implement hybrid interfaces that combine natural language chat with traditional mouse and table interactions.

## Questions this talk answers

- How can I structure my frontend application to render UI components dynamically based on LLM outputs?
- How do I ensure that an LLM returns a predictable data structure that matches my component props?
- What is the best way to combine natural language chat interfaces with traditional mouse-driven UI controls?

## Technologies

OpenAI, Gemini, Zod, TypeScript, JavaScript, AWS

## Tags

ai agents, frontend architecture, generative ui, json schema, mcp, micro frontends, zod
